"""TRANSPORT-026: stock Pull decode of exact externally generated GPU epochs.

Not a persistent-session route or a seek-latency claim. Existing public MCP
controls own one Non-Pro UI; file staging is limited to new generated fixtures.
"""
import argparse,hashlib,importlib.util,json,os,re,shlex,signal,subprocess,sys,time
import xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'mcp/src'))
from sagetv_dev_mcp.config import load_test_environment
from sagetv_dev_mcp.core_mcp_api import CoreMcpApiClient
import sagetv_dev_mcp.server as m
import android_test_keep_awake as awake
SERVER=load_test_environment().server_address('vibe')

class ServerFiles:
    """Keep SSH dependencies in their commissioned Web venv, ADB in Android's."""
    def __enter__(self):return self
    def __exit__(self,*args):pass
    def request(self,operation,**values):
        code="""import importlib.util,json,sys
spec=importlib.util.spec_from_file_location('commission','/workspace/web-client-plugin/scripts/commission-mobile.py');c=importlib.util.module_from_spec(spec);spec.loader.exec_module(c);cfg=c.configuration()
request=json.load(sys.stdin)
assert cfg['address']==request['expectedServer']
with c.ssh(cfg) as ssh:
 if request['operation']=='remote':output=c.remote(ssh,request['command'])
 elif request['operation']=='put':
  with ssh.open_sftp() as files:files.put(request['local'],request['remote'])
  output='uploaded'
 else:raise ValueError('Unknown fixture operation')
print(json.dumps({'output':output}))
"""
        reply=subprocess.run(['/opt/opensagetv-vibe/web-python/bin/python','-c',code],input=json.dumps(dict(operation=operation,expectedServer=SERVER,**values)),capture_output=True,text=True,check=True,timeout=45)
        return json.loads(reply.stdout)['output']
    def remote(self,command):return self.request('remote',command=command)
    def put(self,local,remote):return self.request('put',local=local,remote=remote)

def main():
    def cancel(signum,frame):raise KeyboardInterrupt('Restore owned GPU-output consumer gate')
    signal.signal(signal.SIGTERM,cancel)
    parser=argparse.ArgumentParser();parser.add_argument('--fixtures',type=Path,required=True);parser.add_argument('--output',type=Path,required=True);args=parser.parse_args()
    assert not args.output.exists() and args.output.resolve().is_relative_to((ROOT.parent.parent / 'workspace/opensagetv-vibe-android-client/tmp/active/TRANSPORT-026'))
    assert args.fixtures.resolve().is_relative_to(Path('/workspace/opensagetv-vibe-ffmpeg-mim/tmp/active/MIM-SEEK-004'))
    evidence=json.loads((args.fixtures/'REPORT.json').read_text());assert evidence['passed'] and evidence['gpuRequested']
    args.output.mkdir(parents=True);report={'passed':False,'productionIntegrated':False,'scope':'Hardware consumer compatibility of independent GPU epoch files over ordinary stock Pull; not persistent transport or transition latency','rows':[]}
    e=load_test_environment();a=m.adb;assert e.device()['alias']=='firetv-non-pro' and e.server_address()==SERVER
    assert a.serial==e.device_serial('non_pro')
    spec=importlib.util.spec_from_file_location('commission','/workspace/web-client-plugin/scripts/commission-mobile.py');c=importlib.util.module_from_spec(spec);spec.loader.exec_module(c);cfg=c.configuration()
    core=CoreMcpApiClient.discover(SERVER);checkpoint=False;lease=False;context=None;cc=None;owned=False;staged=[];host=None
    def preferences():
        tree=ET.fromstring(a.shell('run-as opensagetv.vibe.miniclient.debug cat shared_prefs/opensagetv.vibe.miniclient.debug_preferences.xml'))
        return {v.attrib['name']:(v.tag,v.attrib.get('value',v.text or ''),tuple(sorted(ch.text or '' for ch in v))) for v in tree if v.attrib['name']!='client_diagnostics_web/status'}
    def wait(predicate,seconds=35):
        end=time.monotonic()+seconds
        while True:
            state=a.player_state_snapshot()
            if predicate(state):return state
            if time.monotonic()>end:report['failedState']=state;raise RuntimeError('Bounded GPU-output consumer wait')
            time.sleep(.3)
    def restore(name,action):
        try:report[name]=action()
        except Exception as error:report['passed']=False;report.setdefault('restorationErrors',{})[name]=repr(error)
    try:
        a.connect();assert a.device_info()['ro.product.model']=='AFTMM' and not a.player_state_snapshot().get('connected')
        report['clientBuild']=a.package_info();report['activityBefore']=core._request('server.activity');assert report['activityBefore']['safeToRestart']
        original=preferences();report['preferenceSignatureBefore']=hashlib.sha256(json.dumps(original,sort_keys=True).encode()).hexdigest()
        a.checkpoint_settings();checkpoint=True;awake.begin(e.device_serial(),awake.state_path(e.device_serial()),scope='TRANSPORT-026');lease=True
        print('PHASE exact Non-Pro/stock232 guards and checkpoint',flush=True)
        with ServerFiles() as ssh:
            container=cfg['unraid_container_name'];q=shlex.quote
            protect=shlex.join(['docker','exec','-w','/opt/sagetv/server',container,'sha256sum','-c','/usr/local/share/sagetv-stock/protected.sha256'])
            report['stockBefore']=ssh.remote(protect).count(': OK');assert report['stockBefore']==20
            host=ssh.remote('mktemp -d /tmp/vibe-gpu-consumer-XXXXXX').strip();assert re.fullmatch('/tmp/vibe-gpu-consumer-[a-zA-Z0-9]+',host)
            for selection,target,epoch in ((1,12,1),(2,24,2)):
                local=args.fixtures/f'audio-{selection}-epoch-{epoch}.ts';assert local.is_file()
                path=f'/var/media/OpenSageTV_Vibe_Tests/VibePersistentGpu-MIM-SEEK-004-audio{selection}-target{target}.ts'
                # Refuse existing paths; never overwrite a user's recording/fixture.
                ssh.remote(shlex.join(['docker','exec',container,'test','!','-e',path]))
                digest=hashlib.sha256(local.read_bytes()).hexdigest()
                ssh.put(str(local),host+'/fixture.ts')
                ssh.remote(shlex.join(['docker','cp',host+'/fixture.ts',container+':'+path]));staged.append((path,digest))
                assert ssh.remote(shlex.join(['docker','exec',container,'sha256sum',path])).split()[0]==digest
            core.refresh_media_index(wait_until_done=True)
            print('PHASE exact test-only files staged and stock library scan complete',flush=True)
            resolved=[core.resolve_exact_path(path) for path,_ in staged]
            for player,engine,which in (('media3','system',0),('exoplayer','system',1),('gsyplayer','media3',0),('gsyplayer','legacy_exo',1)):
                row={'player':player,'engine':engine,'fixture':staged[which][0]};report['rows'].append(row)
                print('PHASE consumer '+player+'/'+engine,flush=True)
                a.set_player_config(player=player,gsy_engine=engine,streaming='pull',decoding='hardware',mim_direct_mode='off',video_deinterlace_mode='off')
                owned=True;a.launch();time.sleep(1)
                if not a.player_state_snapshot().get('connected'):a.connect_server(address=SERVER,save=False)
                state=wait(lambda state:state.get('connected') and state.get('automationReady'))
                assert state['clientId']==e.device()['client_id'];context=core.resolve_context(state['clientId']);row['identity']={'serial':a.serial,'clientId':state['clientId'],'context':context}
                cc=core.closed_caption_state(context);core.set_closed_caption_state(context,'CC1');a.set_playback_trace_enabled(True)
                core.clear_watched(resolved[which]['mediaFileId']);row['watch']=core.watch(context,resolved[which]['mediaFileId'])
                def healthy(state):return state.get('health_isPlaying') and state.get('health_firstVideoFrameRendered') and int(state.get('health_videoRendered',0))>0 and int(state.get('health_audioRendered',0))>0
                state=wait(healthy);assert state.get('health_pushMode') is False and state.get('streaming')=='pull',state
                decoder=str(state.get('health_videoDecoder',''));assert decoder and 'google' not in decoder.lower() and 'android' not in decoder.lower(),decoder
                row['started']=state;time.sleep(1)
                row['forwardSeek']=m.dev_server_seek_time(18000,timeout_s=30,max_attempts=1);assert row['forwardSeek']['passed']
                row['backwardSeek']=m.dev_server_seek_time(6000,timeout_s=30,max_attempts=1);assert row['backwardSeek']['passed']
                core.media_control(context,'pause');paused=wait(lambda state:not state.get('health_isPlaying'));time.sleep(.8);row['paused']=paused
                core.media_control(context,'play');row['resumed']=wait(healthy)
                row['fullscreen']=m.dev_ensure_fullscreen_playback(timeout_s=8)
                picture=args.output/f'{player}-{engine}.png';a.screenshot(picture);row['screenshot']=str(picture)
                if player=='media3':
                    marker=args.output/'live-stage.json';marker.write_text(json.dumps({'scopeVerified':True,'device':a.serial,'server':SERVER,'clientId':state['clientId'],'uiContext':context,'expiresAtMs':int(time.time()*1000)+28000}))
                    print('READY HDMI '+str(marker),flush=True);time.sleep(22)
                row['trace']=str(a.export_playback_trace(args.output/f'{player}-{engine}-trace.jsonl'))
                row['final']=a.player_state_snapshot()
                core.set_closed_caption_state(context,cc);cc=None;a.exit_session();owned=False;time.sleep(1)
                print('PASS consumer '+player+'/'+engine,flush=True)
            report['stockAfter']=ssh.remote(protect).count(': OK');assert report['stockAfter']==20
        report['passed']=True
    except (Exception,KeyboardInterrupt) as error:
        report['failure']=repr(error);raise
    finally:
        if cc is not None and context:restore('captionRestore',lambda:core.set_closed_caption_state(context,cc))
        if owned:restore('exit',a.exit_session)
        if checkpoint:
            restore('settingsRestore',a.restore_settings)
            def verify():
                restored=preferences();changed=[key for key in set(original)|set(restored) if original.get(key)!=restored.get(key)]
                assert not changed,changed
                return {'count':len(restored),'matched':True,'sha256':hashlib.sha256(json.dumps(restored,sort_keys=True).encode()).hexdigest()}
            restore('preferencesRestored',verify)
        if lease:restore('powerRestore',lambda:awake.end(e.device_serial(),awake.state_path(e.device_serial()),scope='TRANSPORT-026'))
        a.close()
        if staged or host:
            def remove_owned():
                with ServerFiles() as ssh:
                    container=cfg['unraid_container_name']
                    for path,digest in staged:
                        assert path.startswith('/var/media/OpenSageTV_Vibe_Tests/VibePersistentGpu-MIM-SEEK-004-')
                        assert ssh.remote(shlex.join(['docker','exec',container,'sha256sum',path])).split()[0]==digest
                        ssh.remote(shlex.join(['docker','exec',container,'rm','--',path]))
                    if host:ssh.remote('rm -rf -- '+shlex.quote(host))
                core.refresh_media_index(wait_until_done=True)
                return {'exactOwnedFixturesRemoved':len(staged)}
            restore('fixtureCleanup',remove_owned)
        restore('activityAfter',lambda:core._request('server.activity'))
        (args.output/'REPORT.json').write_text(json.dumps(report,indent=2)+'\n')
    assert report['passed'],report.get('restorationErrors')
    print(json.dumps({'passed':True,'rows':len(report['rows']),'productionIntegrated':False}))

if __name__=='__main__':main()
