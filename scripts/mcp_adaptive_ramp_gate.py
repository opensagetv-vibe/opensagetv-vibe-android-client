"""TRANSPORT-030 real Non-Pro/stock232 automatic ramp; no target injection.

Existing SDK/debug controls and public stock MCP only. Preserve settings/power,
never shorten policy cooldowns, claim physical WAN or use Pro/other clients.
"""
import argparse,hashlib,json,os,re,signal,sys,time
from pathlib import Path
import xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--player',choices=('media3','exoplayer'),default='media3');p.add_argument('--steps',type=int,choices=(3,7),default=7);args=p.parse_args()
sys.path.insert(0,str(ROOT/'mcp/src'))
import sagetv_dev_mcp.server as m
from sagetv_dev_mcp.config import load_test_environment
from sagetv_dev_mcp.core_mcp_api import CoreMcpApiClient
from mcp_config_values import FIXED_DEFAULTS
import android_test_keep_awake as awake
e=load_test_environment();a=m.adb
SERVER=e.server_address('vibe')
if e.device_serial()!=e.device_serial('non_pro') or e.server_address()!=SERVER:raise SystemExit('Exact Non-Pro/stock232 required')
out=(ROOT.parent.parent / 'workspace/opensagetv-vibe-android-client/tmp/active/TRANSPORT-030');out.mkdir(parents=True,exist_ok=True)
stamp=time.strftime('%Y%m%dT%H%M%SZ',time.gmtime());power=out/(stamp+'-ramp-awake.json')
r={'passed':False,'rows':[],'player':args.player,'rampSteps':args.steps,'physicalWan':False,'manualTargets':False}
checkpoint=lease=owns=False;core=context=cc=None
def interrupted(signum,frame):raise KeyboardInterrupt('Owned ramp interrupted')
signal.signal(signal.SIGTERM,interrupted)
def state():return {k:v for k,v in a.player_state_snapshot().items() if k!='raw'}
def observe(s):return {k:v for k,v in s.items() if k in ('versionCode','serverAddress','clientId','mediaTimeMs','mimDirectVideoTargetKbps','mimDirectQualityState','mimDirectQualityObservation','mimDirectQualityFailure','mimDirectSessionState','mimHlsProfile','mimHlsOwned','health_isPlaying','health_playerPositionMs','health_bufferedPositionMs','health_videoRendered','health_audioRendered','health_playerError','health_videoDecoder','health_audioDecoder','serverFlushSequence','serverSeekSequence')}
def wait(predicate,seconds,label):
 end=time.monotonic()+seconds;last={}
 while time.monotonic()<end:
  last=state()
  if last.get('health_playerError') or last.get('mimDirectQualityFailure'):raise RuntimeError('Actual player failure: '+str(observe(last)))
  if predicate(last):return last
  time.sleep(1)
 r['failedState']=observe(last);raise RuntimeError(label)
def prefs():
 data=a.shell('run-as opensagetv.vibe.miniclient.debug cat shared_prefs/opensagetv.vibe.miniclient.debug_preferences.xml')
 values={n.get('name'):(n.tag,n.get('value'),n.text or '',tuple((c.tag,c.text) for c in n)) for n in ET.fromstring(data) if n.get('name')!='client_diagnostics_web/status'}
 return hashlib.sha256(json.dumps(values,sort_keys=True).encode()).hexdigest()
def cleanup(name,action):
 try:r[name]=action()
 except Exception as exc:r.setdefault('cleanupErrors',{})[name]=str(exc)[:300];r['passed']=False
try:
 a.connect()
 if a.device_info().get('ro.product.model')!='AFTMM':raise RuntimeError('Wrong model')
 initial=state()
 if initial.get('connected') or initial.get('playerActive'):raise RuntimeError('Preserve current Non-Pro use')
 r['version']=re.search(r'versionCode=(\d+)',a.package_info()).group(1)
 if r['version']!='2101231':raise RuntimeError('Exact qualified APK1231 required')
 core=CoreMcpApiClient.discover(SERVER);r['beforeActivity']=core._request('server.activity')
 if not r['beforeActivity'].get('safeToRestart'):raise RuntimeError('Independent server idle required')
 media=core.resolve_exact_path('/var/media/OpenSageTV_Vibe_Tests/VibeSeekTest-1080i-MPEG2-AC3-CC.ts')
 if not media.get('mediaFileId'):raise RuntimeError('Canonical completed fixture missing')
 r['preferencesBefore']=prefs();r['checkpoint']=a.checkpoint_settings()
 if not r['checkpoint'].get('captured'):raise RuntimeError('Settings checkpoint refused')
 checkpoint=True;lease=bool(awake.begin(a.serial,power,'automated').get('active'))
 a.set_player_config(player=args.player,streaming='fixed',decoding='hardware',
  **dict(FIXED_DEFAULTS,fixed_video_bitrate_kbps=8000,fixed_audio_channels='2',
   fixed_caption_side_channel_enabled=True,fixed_caption_side_channel_port=31910,
   mim_direct_mode='hls',mim_direct_delivery='hls',mim_direct_deinterlace='on',
   mim_direct_runtime_rate=False,mim_direct_adaptive_quality=True,mim_direct_minimum_kbps=250))
 owns=True;a.launch()
 if not state().get('connected'):a.connect_server(address=SERVER,save=False)
 connected=wait(lambda s:s.get('automationReady') and s.get('serverAddress')==SERVER,45,'No exact server UI')
 if connected.get('clientId')!=e.device()['client_id']:raise RuntimeError('Client identity mismatch')
 context=core.resolve_context(connected['clientId']);r['scope']={'device':a.serial,'clientId':connected['clientId'],'context':context}
 cc=core.closed_caption_state(context);core.set_closed_caption_state(context,'CC1')
 core.clear_watched(media['mediaFileId']);core._request('media.watch',context=context,media_id=media['mediaFileId'],wait_ms=0)
 started=wait(lambda s:s.get('health_isPlaying') and int(s.get('health_videoRendered',0))>5 and int(s.get('health_audioRendered',0))>5,60,'No actual startup A/V')
 if started.get('mimHlsProfile')!='responsive' or not started.get('mimHlsOwned'):raise RuntimeError('Requested responsive HLS not active')
 r['started']=observe(started);print('READY actual Non-Pro adaptive HLS; target '+str(started.get('mimDirectVideoTargetKbps')),flush=True)
 for target in (2500,3100,3850,4800,6000,7500,8000)[:args.steps]:
  confirmed=wait(lambda s:int(s.get('mimDirectVideoTargetKbps',0))==target and s.get('mimDirectQualityState')=='presented' and s.get('health_isPlaying'),125,'Automatic presented target missing: '+str(target))
  time.sleep(2);after=state()
  if not (int(after.get('health_videoRendered',0))>int(confirmed.get('health_videoRendered',0)) and int(after.get('health_audioRendered',0))>int(confirmed.get('health_audioRendered',0))):raise RuntimeError('Confirmed rate has no advancing A/V')
  r['rows'].append({'gate':'actual-automatic-presented-ramp','targetKbps':target,'passed':True,'state':observe(after)})
  print('PASS Non-Pro automatic confirmed '+str(target),flush=True)
 core.media_control(context,'pause');paused=wait(lambda s:s.get('health_isPlaying') is False,12,'Pause failed')
 time.sleep(1);held=state()
 if abs(int(held['mediaTimeMs'])-int(paused['mediaTimeMs']))>600:raise RuntimeError('Pause clock advancing')
 core.media_control(context,'play');wait(lambda s:s.get('health_isPlaying'),15,'Resume failed')
 core.seek(context,42000)
 sought=wait(lambda s:s.get('health_isPlaying') and 42000<=int(s.get('mediaTimeMs',0))<52000,45,'Ordered seek did not recover file target')
 time.sleep(2);after=state()
 if int(after.get('health_videoRendered',0))<=int(sought.get('health_videoRendered',0)) or int(after.get('health_audioRendered',0))<=int(sought.get('health_audioRendered',0)):raise RuntimeError('Seek recovered no A/V')
 r['rows'].append({'gate':'post-ramp-pause-resume-seek','passed':True,'state':observe(after)})
 r['passed']=True
except BaseException as exc:
 r['failure']=type(exc).__name__+': '+str(exc)[:1200];print(r['failure'],flush=True)
finally:
 if cc is not None:cleanup('captionRestore',lambda:core.set_closed_caption_state(context,cc))
 if owns:cleanup('exit',a.exit_session)
 if checkpoint:
  cleanup('settingsRestore',a.restore_settings);cleanup('preferencesAfter',prefs)
  if r.get('preferencesBefore')!=r.get('preferencesAfter'):r['passed']=False;r['preferenceMismatch']=True
 if lease:
  cleanup('powerRestore',lambda:awake.end(a.serial,power,'automated'))
  if not r.get('powerRestore',{}).get('restored'):r['passed']=False
 a.close()
 if core:
  end=time.monotonic()+40
  while context in core.ui_context_names() and time.monotonic()<end:time.sleep(.5)
  cleanup('finalActivity',lambda:core._request('server.activity'))
  if context in core.ui_context_names():r['passed']=False
 path=out/(stamp+'-automatic-ramp.json');path.write_text(json.dumps(r,indent=2)+'\n')
 print(json.dumps({'passed':r['passed'],'report':str(path)}),flush=True)
raise SystemExit(0 if r['passed'] else 1)
