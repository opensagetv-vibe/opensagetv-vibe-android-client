"""Affected Non-Pro compatibility gate: explicit native delivery must not silently
open ordinary Fixed on an unsupported backend. Uses existing MCP/ADB controls."""
import json,time,hashlib,sys,signal,os,xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'mcp/src'))
from sagetv_dev_mcp.config import load_test_environment
from sagetv_dev_mcp.core_mcp_api import CoreMcpApiClient
import sagetv_dev_mcp.server as m
import android_test_keep_awake as awake
from urllib.request import urlopen
e=load_test_environment();a=m.adb
SERVER=e.server_address('vibe')
def cancelled(signum,frame):raise KeyboardInterrupt('Owned refusal gate cancelled; restore checkpoint')
signal.signal(signal.SIGTERM,cancelled)
assert e.device_serial()=='192.168.10.25:5555' and e.server_address()==SERVER
out=(ROOT.parent.parent / 'workspace/opensagetv-vibe-android-client/tmp/active/TRANSPORT-007');out.mkdir(parents=True,exist_ok=True)
r={'passed':False,'rows':[],'scope':'control-only' if os.environ.get('NATIVE_REFUSAL_CONTROL_ONLY')=='1' else 'full'};checkpoint=False;lease=False
def prefvalues():
 tree=ET.fromstring(a.shell('run-as opensagetv.vibe.miniclient.debug cat shared_prefs/opensagetv.vibe.miniclient.debug_preferences.xml'))
 values=sorted((v.attrib['name'],v.tag,v.attrib.get('value',v.text or ''),tuple(sorted(c.text or '' for c in v))) for v in tree)
 return {v[0]:v[1:] for v in values}
def prefhash(values):return hashlib.sha256(json.dumps(values,sort_keys=True).encode()).hexdigest()
try:
 a.connect();assert a.device_info()['ro.product.model']=='AFTMM' and not a.player_state_snapshot().get('connected')
 core=CoreMcpApiClient.discover(e.server_address());assert core._request('server.activity')['safeToRestart']
 original_preferences=prefvalues();r['preferencesBefore']=prefhash(original_preferences);a.checkpoint_settings();checkpoint=True
 awake.begin(e.device_serial(),awake.state_path(e.device_serial()),scope='TRANSPORT-007');lease=True
 cases=[('ijkplayer','system',31910,'Native continuous delivery requires Media3 or legacy Exo'),
        ('gsyplayer','system',31910,'Native continuous delivery requires Media3 or legacy Exo'),
        ('gsyplayer','auto',31910,'Native continuous delivery requires Media3 or legacy Exo'),
        ('media3','system',31909,'Selected transcoding output requires an available compatible FFmpeg/MIM provider')]
 if r['scope']=='control-only':cases=[]
 for backend,delegate,port,reason in cases:
  a.set_player_config(player=backend,gsy_engine=delegate,streaming='fixed',mim_direct_mode='hls',mim_direct_delivery='websocket_ts',fixed_caption_side_channel_port=port,fixed_audio_codec='aac',fixed_audio_bitrate_kbps=128)
  a.launch();time.sleep(1);a.connect_server(address=e.server_address(),port=31099,save=False)
  time.sleep(4)
  state=a.player_state_snapshot();log=a.logcat_tail(lines=10000)
  assert not state.get('connected'),'Unsupported explicit delivery silently connected'
  assert 'Playback configuration refused: '+reason in log,'Missing bounded actionable refusal'
  with urlopen('http://'+SERVER+':31910/v1/capabilities',timeout=4) as response:cap=json.load(response)
  assert cap['mimDirect']['activeSessions']==0,'Refusal allocated a producer'
  r['rows'].append({'backend':backend,'delegate':delegate,'providerPort':port,'connected':False,'activeSessions':0,'actionableRefusal':True})
  print(json.dumps(r['rows'][-1]),flush=True)
  a.exit_session();time.sleep(1)
 # Positive HLS control on a qualified backend; strict output preferences
 # intentionally remain strict. IJK plus a saved Hardware Only/output choice
 # is not an ordinary-default fallback and must not be declared a regression.
 a.set_player_config(player='media3',gsy_engine='system',streaming='fixed',mim_direct_mode='hls',mim_direct_delivery='hls',fixed_caption_side_channel_port=31910,fixed_audio_codec='aac',fixed_audio_bitrate_kbps=128)
 a.launch();time.sleep(1);a.connect_server(address=e.server_address(),port=31099,save=False)
 deadline=time.monotonic()+25
 while not a.player_state_snapshot().get('connected'):
  assert time.monotonic()<deadline,'Existing HLS/stock connection regressed';time.sleep(.5)
 r['hlsConnectionRetained']=True;a.exit_session();time.sleep(2)
 r['passed']=True
except BaseException as error:
 r['failure']={'type':type(error).__name__,'message':str(error)}
 raise
finally:
 try:
  if a.player_state_snapshot().get('connected'):a.exit_session()
  try:
   if checkpoint:
    a.force_stop();a.restore_settings();a.force_stop();time.sleep(1)
    after=prefvalues();r['preferencesAfter']=prefhash(after)
    changes=[key for key in sorted(set(original_preferences)|set(after)) if original_preferences.get(key)!=after.get(key)]
    # Runtime listener status changes on process stop; it is not a saved user
    # setting. Keep this exact known observation separate, never ignore other
    # preferences or claim byte-identical status after stopping its listener.
    r['runtimeStatusChanges']=[key for key in changes if key=='client_diagnostics_web/status']
    r['changedPreferenceKeys']=[key for key in changes if key!='client_diagnostics_web/status']
    assert not r['changedPreferenceKeys'],r['changedPreferenceKeys']
  finally:
   if lease:awake.end(e.device_serial(),awake.state_path(e.device_serial()),scope='TRANSPORT-007')
 finally:
  a.close();(out/(time.strftime('%Y%m%dT%H%M%SZ',time.gmtime())+'-unsupported-refusal.json')).write_text(json.dumps(r,indent=2)+'\n')
print(json.dumps(r))
