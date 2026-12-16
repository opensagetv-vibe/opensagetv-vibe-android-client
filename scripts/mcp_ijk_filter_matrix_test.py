"""Owned Non-Pro/stock232 IJK software selectors; no encoder/clock injection."""
import json,os,re,sys,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'mcp/src'))
from sagetv_dev_mcp import server as m
from sagetv_dev_mcp.config import load_test_environment
from sagetv_dev_mcp.core_mcp_api import CoreMcpApiClient
import android_test_keep_awake as awake

environment=load_test_environment();a=m.adb
SERVER=environment.server_address('vibe')
assert environment.server_address()==SERVER and environment.device()['alias']=='firetv-non-pro'
assert a.serial==environment.device_serial('non_pro')
out=(ROOT.parent.parent / 'workspace/opensagetv-vibe-android-client/tmp/active/TRANSPORT-032');out.mkdir(parents=True,exist_ok=True)
stamp=time.strftime('%Y%m%dT%H%M%SZ',time.gmtime());path=out/(stamp+'-ijk-filter-matrix.json')
report={'passed':False,'task':'TRANSPORT-032','server':SERVER,'rows':[]}
checkpoint=False;power=None;owns=False;core=None;context=None;original_cc=None
selected={int(v) for v in os.environ.get('IJK_CASES','1,2,3,4,5,6').split(',')}
assert selected and selected.issubset(set(range(1,7))),'Only reviewed IJK choices'
try:
    a.connect();assert a.device_info()['ro.product.model']=='AFTMM'
    assert not a.player_state_snapshot().get('connected'),'Preserve existing playback'
    core=CoreMcpApiClient.discover(environment.server_address())
    deadline=time.monotonic()+45
    while core._request('server.activity').get('safeToRestart') is not True:
        assert time.monotonic()<deadline,'Other server activity';time.sleep(.5)
    package=a.package_info();report['versionCode']=int(re.search(r'versionCode=(\d+)',package).group(1))
    report['checkpoint']=a.checkpoint_settings();checkpoint=True
    power=awake.state_path(a.serial);report['awake']=awake.begin(a.serial,power,'automated')
    for case_index,(decoding,mode,filter_name,expected) in enumerate([
            ('software','auto','auto','Client'),('software','client','fast','Client'),
            ('software','client','yadif','Client'),('software','off','yadif','Off / Progressive'),
            ('hardware','auto','auto','Client'),('hardware','client_gpu','fast','Unavailable')],1):
        if case_index not in selected:continue
        row={'caseIndex':case_index,'decoding':decoding,'mode':mode,'filter':filter_name,'expected':expected,'passed':False};report['rows'].append(row)
        try:
            assert m.dev_prepare_clean_start(wake=True,graceful_timeout_s=2).get('readyToLaunch')
            a.set_player_config(player='ijkplayer',streaming='pull',decoding=decoding,mim_direct_mode='off',
                video_deinterlace_mode=mode,ijk_deinterlace_filter=filter_name,ijk_software_deinterlace='auto')
            owns=True;m.dev_connect_server(address=environment.server_address(),save=False)
            ready=m.dev_wait_for_ui(connected=True,menu_present=True,automation_ready=True,timeout_s=30,stable_ms=500)
            assert ready.get('passed'),ready
            state=a.player_state_snapshot();context=core.resolve_context(state['clientId'])
            row['captionBefore']=core.closed_caption_state(context)
            row['scope']=m.dev_server_control_identity();assert row['scope'].get('scopeVerified')
            row['play']=m.dev_play_server_path(server_path='/var/media/OpenSageTV_Vibe_Tests/VibeFields-480i-TFF-MPEG2-AC3.ts',
                timeout_s=45,verify_ms=1500,restart_from_beginning=True)
            assert row['play'].get('passed'),'Actual IJK A/V start failed'
            row['before']={k:v for k,v in a.player_state_snapshot().items() if k!='raw'}
            assert row['before'].get('videoDeinterlaceState')==expected,row['before'].get('videoDeinterlaceState')
            assert row['before'].get('ijkSoftwareDeinterlaceActive') is (expected=='Client')
            if decoding=='hardware':
                assert row['before'].get('health_videoDecoderKind')=='software','AFTMM IJK MPEG2 hardware safety boundary changed'
                row['hardwareBoundary']='Legacy IJK MPEG2 hardware is disabled/blocked on AFTMM/mantis; actual software decoder verified. Not hardware qualification.'
            if os.environ.get('IJK_CAPTURE')=='1':
                marker=out/(stamp+'-ijk-'+str(case_index)+'.ready.json')
                marker.write_text(json.dumps(dict(scopeVerified=True,scope=row['scope'],
                    expiresAtMs=int((time.time()+12)*1000),state=expected,
                    fixture='/var/media/OpenSageTV_Vibe_Tests/VibeFields-480i-TFF-MPEG2-AC3.ts'))+'\n')
                print('HDMI_READY '+str(marker),flush=True)
                time.sleep(12)
            row['seek']=m.dev_server_seek_time(target_ms=25000,tolerance_ms=4000,timeout_s=30)
            assert row['seek'].get('passed'),'Actual IJK seek failed'
            time.sleep(5);row['after']={k:v for k,v in a.player_state_snapshot().items() if k!='raw'}
            assert row['after'].get('videoDeinterlaceState')==expected
            assert int(row['after'].get('mediaTimeMs',0))>=int(row['before'].get('mediaTimeMs',0))+10000
            row['captionAfter']=core.closed_caption_state(context)
            row['passed']=True;print('PASS IJK '+decoding+' '+mode+' '+filter_name+' '+expected,flush=True)
        except Exception as error:row['failure']=str(error)[:800];print('FAIL IJK '+str(error)[:300],flush=True)
        finally:
            if owns:
                m.dev_prepare_clean_start(wake=False,graceful_timeout_s=2);owns=False
            path.write_text(json.dumps(report,indent=2)+'\n')
    report['passed']=all(row['passed'] for row in report['rows'])
finally:
    if owns:m.dev_prepare_clean_start(wake=False,graceful_timeout_s=2)
    report['captionControlUntouched']=True
    if checkpoint:report['restore']=a.restore_settings();report['passed']=report['passed'] and report['restore'].get('restored') is True
    if power:report['powerRestore']=awake.end(a.serial,power,'automated');report['passed']=report['passed'] and report['powerRestore'].get('restored') is True
    a.close();path.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'passed':report['passed'],'report':str(path)}),flush=True)
raise SystemExit(0 if report['passed'] else 1)
