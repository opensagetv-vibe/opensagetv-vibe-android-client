"""MIM-WIN-003 Windows Non-Pro routes, exact native owner and restoration."""
import sys,time,json,os
from pathlib import Path
sys.path.insert(0,'/workspace/android-client/mcp/src');sys.path.insert(0,'/workspace/android-client/scripts');sys.path.insert(0,'/workspace/web-client-plugin/tests');sys.path.append('/opt/opensagetv-vibe/web-python/lib/python3.14/site-packages')
from sagetv_dev_mcp.adb import AdbClient
from sagetv_dev_mcp.config import load_config
from sagetv_dev_mcp.core_mcp_api import CoreMcpApiClient
from windows_encoder_evidence import WindowsEncoderEvidence
import android_test_keep_awake as awake
cfg=load_config();assert cfg.device=='192.168.10.25:5555'
a=AdbClient(serial=cfg.device,dev_package=cfg.dev_package,adb=cfg.adb,aapt=cfg.aapt,install_timeout_seconds=cfg.install_timeout_seconds)
out=Path('/workspace/opensagetv-vibe-android-client/tmp/active/MIM-WIN-003');out.mkdir(parents=True,exist_ok=True);stamp=time.strftime('%Y%m%dT%H%M%SZ',time.gmtime());file=out/(stamp+'-nonpro.json');r={'task':'MIM-WIN-003','server':'192.168.10.226','device':cfg.device,'passed':False,'rows':[]};context=None;core=None;checkpoint=False;site=None
def save():file.write_text(json.dumps(r,indent=2)+'\n')
def snap():return {k:v for k,v in a.player_state_snapshot().items() if k!='raw'}
def wait(predicate,seconds=60):
 end=time.monotonic()+seconds
 while True:
  s=snap()
  if predicate(s):return s
  if time.monotonic()>end:r['failedState']=s;save();raise RuntimeError('Bounded client witness failed')
  time.sleep(.5)
def controllers():return json.loads(core._request('plugin.adaptive_test',plugin_id='SageTVFFmpegPluginWinx64',operation='status')['sessions'])
try:
 a.connect();assert a.device_info()['ro.product.model']=='AFTMM' and not snap().get('connected')
 core=CoreMcpApiClient.discover('192.168.10.226');assert core._request('server.activity')['safeToRestart'] is True
 r['checkpoint']=a.checkpoint_settings();checkpoint=True;r['power']=awake.begin(a.serial,awake.state_path(a.serial),scope='MIM-WIN-003');r['build']=a.package_info()
 site=core._request('plugin.config_get',plugin_id='SageTVFFmpegPluginWinx64',setting='stdinctrl.runtime_bitrate_control')['value'];assert site in ('true','false')
 if site=='false':core._request('plugin.config_set',plugin_id='SageTVFFmpegPluginWinx64',setting='stdinctrl.runtime_bitrate_control',expected=site,value='true',confirm='true')
 media=core.resolve_exact_path(r'V:\OpenSageTV_Vibe_Tests\VibeSeekTest-1080i-MPEG2-AC3-CC.ts');r['media']=media
 for mode in os.environ.get('WINDOWS226_PUSH_MODES','transcoded_push,hls').split(','):
  assert mode in ('transcoded_push','hls');row={'mode':mode,'player':os.environ.get('WINDOWS226_PUSH_PLAYER','media3'),'delegate':os.environ.get('WINDOWS226_GSY_ENGINE','auto'),'seeks':[],'changes':[]};r['rows'].append(row);a.force_stop();save()
  transition=os.environ.get('WINDOWS226_TRANSITION')=='1';adjusted=not transition or mode=='hls'
  row['configuration']=a.set_player_config(player=os.environ.get('WINDOWS226_PUSH_PLAYER','media3'),gsy_engine=os.environ.get('WINDOWS226_GSY_ENGINE','auto'),streaming='transcoded_push' if mode=='transcoded_push' else 'fixed',decoding='hardware',mim_direct_mode='hls',mim_direct_delivery='hls',mim_direct_adaptive_quality=adjusted,mim_direct_runtime_rate=adjusted,mim_direct_minimum_kbps=250,fixed_encoding_preference='always',fixed_encoding_format='mpegts',fixed_video_bitrate_kbps=4000,fixed_video_resolution='SOURCE',fixed_audio_codec='aac',fixed_audio_bitrate_kbps=128,fixed_audio_channels='2',fixed_remuxing_preference='off',fixed_caption_side_channel_enabled=True,fixed_caption_side_channel_port=31910,mim_direct_deinterlace='auto')
  row['connection']=a.connect_server(address='192.168.10.226',save=False,renderer='opengl');s=wait(lambda s:s.get('connected') and s.get('serverAddress')=='192.168.10.226');assert s['clientId'].replace(':','').lower()=='444556303031'
  end=time.monotonic()+30
  while True:
   try:context=core.resolve_context(s['clientId']);break
   except Exception:
    assert time.monotonic()<end;time.sleep(.5)
  assert context=='444556303031';row['identity']={'serial':a.serial,'clientId':s['clientId'],'context':context};time.sleep(3)
  if not snap().get('automationReady'):core.remote_command(context,'Home')
  wait(lambda s:s.get('automationReady'),30);core.set_closed_caption_state(context,'CC1');core.clear_watched(media['mediaFileId'])
  began=time.monotonic();row['watch']=core.watch(context,media['mediaFileId']);s=wait(lambda s:s.get('health_isPlaying') and int(s.get('health_videoRendered',0))>0 and int(s.get('health_audioRendered',0))>0);row['startupMs']=round((time.monotonic()-began)*1000);row['started']=s;save();print('PLAYING '+mode+' '+str(row['startupMs']),flush=True)
  # Native identity is exact while the sole guarded test UI owns this fixture.
  with WindowsEncoderEvidence(Path('/workspace/web-client-plugin'),'0'*32) as evidence:
   def native():
    return evidence._powershell(r"""$root='C:\Program Files\SageTV\SageTV\plugins\SageTVFFmpegPlugin\runtime';$p=@(Get-CimInstance Win32_Process -Filter "Name='ffmpeg.real.exe'"|Where-Object {$_.ExecutablePath -and [IO.Path]::GetFullPath($_.ExecutablePath) -eq ($root+'\ffmpeg.real.exe') -and $_.CommandLine -like '*VibeSeekTest-1080i-MPEG2-AC3-CC.ts*'});if($p.Count -ne 1){throw 'Exact fixture encoder ambiguous or missing'};@{pid=$p[0].ProcessId;createdUtc=$p[0].CreationDate.ToUniversalTime().ToString('o');command=$p[0].CommandLine}|ConvertTo-Json -Compress""")
   owner=native();row['native']=owner;assert 'h264_nvenc' in owner['command'] and '-hwaccel cuda' in owner['command'];save()
   if mode=='transcoded_push':assert s.get('health_pushMode') is True and (not adjusted or 'fixed_rate_' not in s.get('mimDirectSessionState','')),'Requested optional Push control fell back'
   if transition:
    if adjusted:
     initial=int(s.get('mimDirectVideoTargetKbps',0));assert 250<=initial<4000
     row['automaticRecovery']=wait(lambda v:v.get('health_isPlaying') and int(v.get('mimDirectVideoTargetKbps',0))>initial,90)
     assert {k:native()[k] for k in ('pid','createdUtc')}=={k:owner[k] for k in ('pid','createdUtc')},'Automatic recovery restarted encoder'
    else:assert '-sagetvruntimebitrate' not in owner['command'],'Fixed-rate Push unexpectedly enabled adaptation'
    row['passed']=True;save();core.media_control(context,'stop');row['gracefulExit']=a.request_graceful_exit();wait(lambda v:not v.get('connected'),30);a.force_stop();context=None
    end=time.monotonic()+30
    while not core._request('server.activity')['safeToRestart']:
     assert time.monotonic()<end,'Owned transition did not retire';time.sleep(1)
    continue
   end=time.monotonic()+35
   while True:
    candidates=[v for v in controllers() if v.get('eligible') and v.get('inPlace') and v.get('reportAgeMs',99999)<10000]
    if len(candidates)==1:break
    assert time.monotonic()<end,'Missing single eligible in-place consumer';time.sleep(1)
   selected=candidates[0];row['controller']=selected;initial=selected['observedKbps'];lower=initial*3//4//50*50;upper=min(initial,lower*5//4//50*50);assert 250<=lower<upper
   for index,target in enumerate((lower,upper)):
    if index:time.sleep(16)
    selected=next(v for v in controllers() if v['sessionId']==selected['sessionId'])
    core._request('plugin.adaptive_test',plugin_id='SageTVFFmpegPluginWinx64',operation='override',session_id=selected['sessionId'],expected_revision=selected['revision'],target_kbps=target,lease_seconds=45,confirm='true')
    end=time.monotonic()+30
    while True:
     s=snap();now=next(v for v in controllers() if v['sessionId']==selected['sessionId'])
     if now['observedKbps']==target:break
     assert time.monotonic()<end,'No observed native bitrate';time.sleep(1)
    assert {k:native()[k] for k in ('pid','createdUtc')}=={k:owner[k] for k in ('pid','createdUtc')},'Encoder restarted during rate change'
    before=s;time.sleep(3);s=wait(lambda s:s.get('health_isPlaying') and int(s.get('health_videoRendered',0))>int(before['health_videoRendered'])+20 and int(s.get('health_audioRendered',0))>int(before['health_audioRendered'])+20)
    row['changes'].append({'targetKbps':target,'controller':now,'state':s,'sameEncoder':True});save();print('RATE '+mode+' '+str(target),flush=True)
   selected=next(v for v in controllers() if v['sessionId']==selected['sessionId']);core._request('plugin.adaptive_test',plugin_id='SageTVFFmpegPluginWinx64',operation='clear',session_id=selected['sessionId'],expected_revision=selected['revision'],confirm='true')
  for target in (120000,45000):
   if mode=='transcoded_push':
    import sagetv_dev_mcp.server as verifier
    verifier.adb=a;began=time.monotonic();proof=verifier.dev_server_seek_time(target,timeout_s=45,max_attempts=1)
    row['seeks'].append({'targetMs':target,'observerMs':round((time.monotonic()-began)*1000),'verifier':proof});save();assert proof.get('passed'),proof;continue
   previous=snap();began=time.monotonic();ack=core.seek(context,target)
   if mode=='hls':s=wait(lambda s:s.get('health_isPlaying') and not s.get('health_seekPending') and s.get('serverRequestedSeekMs')==target and abs(int(s.get('mediaTimeMs',0))-target)<15000)
   else:
    s=wait(lambda s:s.get('health_isPlaying') and int(s.get('health_videoRendered',0))>0 and int(s.get('health_audioRendered',0))>0 and int(s.get('mediaTimeMs',0))>=target-2500 and int(s.get('mediaTimeMs',0))<target+20000)
   row['seeks'].append({'targetMs':target,'observerMs':round((time.monotonic()-began)*1000),'ack':ack,'state':s,'stock':core.ui_state(context)});save()
  core.media_control(context,'pause');time.sleep(1);row['pause']=snap();core.media_control(context,'play');time.sleep(3);row['resumed']=snap();assert row['resumed'].get('health_isPlaying')
  a.screenshot(out/(stamp+'-'+mode+'.png'));row['captions']=core.closed_caption_state(context);row['final']=snap();save();print('CAPTURE_READY '+mode,flush=True)
  if os.environ.get('WINDOWS226_FOCUSED')=='1':
   row['passed']=True;save();core.media_control(context,'stop');a.request_graceful_exit();wait(lambda v:not v.get('connected'),30)
   a.force_stop();context=None
   end=time.monotonic()+35
   while not core._request('server.activity')['safeToRestart']:
    assert time.monotonic()<end,'Owned focused row did not retire';time.sleep(1)
   continue
  marker=out/(mode+'-stage.json');marker.write_text(json.dumps({'scopeVerified':True,'device':cfg.device,'server':'192.168.10.226','clientId':s['clientId'],'uiContext':context,'mode':mode,'expiresAtMs':int(time.time()*1000)+35000}));time.sleep(35)
  alternate=core.resolve_exact_path(r'V:\OpenSageTV_Vibe_Tests\VibeCaptionTest-1080i-CEA608-90s-2s.ts');assert alternate['mediaFileId']!=media['mediaFileId'];core.clear_watched(alternate['mediaFileId']);row['switch']=core.watch(context,alternate['mediaFileId'])
  first=wait(lambda s:s.get('health_isPlaying') and int(s.get('health_videoRendered',0))>0 and int(s.get('health_audioRendered',0))>0 and int(s.get('mediaTimeMs',0))<30000);time.sleep(3);later=snap();assert later['health_videoRendered']>first['health_videoRendered'] and later['health_audioRendered']>first['health_audioRendered'];row['switched']=later
  if mode=='transcoded_push':
   import sagetv_dev_mcp.server as verifier
   verifier.adb=a;row['eofSeek']=verifier.dev_server_seek_time(82000,timeout_s=45,max_attempts=1);assert row['eofSeek'].get('passed'),row['eofSeek']
  else:
   row['eofSeek']=core.seek(context,82000);wait(lambda s:s.get('health_isPlaying') and int(s.get('mediaTimeMs',0))>79500 and int(s.get('mediaTimeMs',0))<105000)
  time.sleep(12);row['tail']=snap();row['tailStock']=core.ui_state(context);assert not row['tail'].get('health_isPlaying') or mode=='transcoded_push' or int(row['tail'].get('mediaTimeMs',0))>79500,'EOF replayed source start';row['passed']=True;save()
  core.media_control(context,'stop')
  if os.environ.get('WINDOWS226_GRACEFUL')=='1':
   row['gracefulExit']=a.request_graceful_exit();wait(lambda v:not v.get('connected'),30)
  a.force_stop();context=None;time.sleep(3)
 r['passed']=True
except Exception as error:r['error']=str(error);save();raise
finally:
 if core and context:
  try:core.media_control(context,'stop')
  except Exception as e:r['stopError']=type(e).__name__
 try:
  a.force_stop()
  if checkpoint:r['restored']=a.restore_settings();r['powerRestored']=awake.end(a.serial,awake.state_path(a.serial),scope='MIM-WIN-003')
 except Exception as e:r['restoreError']=str(e);r['passed']=False
 if core and site=='false':
  try:r['siteRestored']=core._request('plugin.config_set',plugin_id='SageTVFFmpegPluginWinx64',setting='stdinctrl.runtime_bitrate_control',expected='true',value=site,confirm='true')
  except Exception as e:r['siteRestoreError']=str(e);r['passed']=False
 a.close();save();print('REPORT '+str(file),flush=True)
