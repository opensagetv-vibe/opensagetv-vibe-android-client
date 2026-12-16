"""TRANSPORT-002 single-actor Non-Pro/stock232 timing; existing MCP controls only.

Run in the commissioned Android SDK container, with non_pro/vibe aliases.
LATENCY_PLAYER=media3|exoplayer|gsyplayer; LATENCY_GSY_ENGINE=media3|legacy_exo.
LATENCY_MODES=hls,transcoded_push; LATENCY_LOCAL=1 exercises retained forward
seeks; LATENCY_START_ONLY=1 profiles startup only. Optional LATENCY_CAPTURE=1
holds a verified live stage for the separate Windows HDMI capture tool.
LATENCY_REMOTE requires the already-ready bounded reverse shaper owned by
direct_network_reverse_gate.py; it selects31911 and does not create a proxy.
"""
import json,time,os,sys,re,subprocess,signal,hashlib,shlex,xml.etree.ElementTree as ET
from urllib.request import urlopen
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'mcp/src'))
from sagetv_dev_mcp.config import load_test_environment
from sagetv_dev_mcp.core_mcp_api import CoreMcpApiClient,CoreMcpApiError
import sagetv_dev_mcp.server as m
import android_test_keep_awake as awake
from android_test_network_proxy import capture_proxy
from transcoded_latency_evidence import buffered_seek_witness,push_startup_phases,qualified_target,path_frame_phases,optional_seek_frame_phases,events_after_checkpoint,qualified_processing,hls_processing_witness,owned_growing_idle
from transcoded_latency_evidence import terminal_pause_candidate,stock_terminal_pause_witness
e=load_test_environment();a=m.adb
SERVER=e.server_address()
STOCK_SERVER=e.server_address('vibe')
TASK=os.environ.get('LATENCY_TASK','TRANSPORT-002')
GPU225=SERVER=='192.168.10.225' and TASK in ('TRANSPORT-031','TRANSPORT-032','TRANSPORT-033','TRANSPORT-034')
GPUAMDLINUX=SERVER=='192.168.10.225' and TASK=='TRANSPORT-044' and os.environ.get('SAGETV_TEST_SERVER_ALIAS')=='ubuntu_amd'
GPUAMDWSL=(SERVER=='192.168.10.176' and TASK in ('TRANSPORT-040','TRANSPORT-043') or SERVER=='192.168.10.172' and TASK=='TRANSPORT-043') and os.environ.get('SAGETV_TEST_SERVER_ALIAS')=='windows_amd_wsl'
VAAPI_RUNTIME=GPUAMDWSL and TASK=='TRANSPORT-043' or GPUAMDLINUX
GPUWSL=SERVER=='192.168.10.226' and TASK=='TRANSPORT-038' and os.environ.get('SAGETV_TEST_SERVER_ALIAS')=='windows_wsl' or GPUAMDWSL
GPUINTEL=SERVER=='192.168.10.185' and TASK=='TRANSPORT-039' and os.environ.get('SAGETV_TEST_SERVER_ALIAS')=='windows_fixed'
GPUAMD=SERVER=='192.168.10.176' and TASK in ('TRANSPORT-040','TRANSPORT-042') and os.environ.get('SAGETV_TEST_SERVER_ALIAS')=='windows_amd'
GPUNV172=SERVER=='192.168.10.172' and TASK=='TRANSPORT-045' and os.environ.get('SAGETV_TEST_SERVER_ALIAS')=='windows_nv172'
GPUNV172WSL=SERVER=='192.168.10.172' and TASK=='TRANSPORT-045' and os.environ.get('SAGETV_TEST_SERVER_ALIAS')=='windows_nv172_wsl'
GPUWSL=GPUWSL or GPUNV172WSL
NATIVE_WINDOWS=GPUINTEL or GPUAMD or GPUNV172
AMF_RUNTIME=GPUAMD and TASK=='TRANSPORT-042'
PROVIDER_ID='SageTVFFmpegPluginWinx64' if NATIVE_WINDOWS else 'SageTVFFmpegPluginLinux'
NATIVE_AUDIO=os.environ.get('LATENCY_NATIVE_AUDIO','')
assert NATIVE_AUDIO in ('','menu','stv') and (not NATIVE_AUDIO or (NATIVE_WINDOWS or GPUWSL or GPUAMDLINUX) and all(v in ('hls','http_ts','websocket_ts') for v in os.environ.get('LATENCY_MODES','').split(','))),'Source-audio capture requires exact commissioned owned routes'
HLS_SWITCH=os.environ.get('LATENCY_NVENC_SWITCH')=='1' or os.environ.get('LATENCY_HLS_SWITCH')=='1'
assert os.environ.get('LATENCY_HLS_SWITCH')!='1' or GPUINTEL or GPUAMD or GPUAMDWSL or GPUAMDLINUX,'New switching scope requires explicit commissioned qualification'
CAPTION_RENDERER=os.environ.get('LATENCY_CAPTION_RENDERER','')
assert CAPTION_RENDERER in ('','opengl','gdx') and (not CAPTION_RENDERER or GPUINTEL and os.environ.get('LATENCY_START_ONLY')=='1'),'Caption renderer A/B requires exact native185 startup-only scope'
GFX_CHILD=os.environ.get('LATENCY_GFX_CHILD')=='1'
assert not GFX_CHILD or GPUINTEL and CAPTION_RENDERER,'GFX child evidence requires scoped native caption A/B'
FILTER_MATRIX=TASK=='TRANSPORT-032' or (GPUWSL or GPUAMDLINUX) and os.environ.get('LATENCY_FILTER_MATRIX')=='1'
FENCED_TRACE=FILTER_MATRIX or NATIVE_WINDOWS or GPUAMDWSL or GPUAMDLINUX or GPUNV172WSL
EXPECTED_BACKEND=os.environ.get('LATENCY_GPU_BACKEND','amf' if GPUAMD else 'qsv' if GPUINTEL else 'nvenc')
if GPUAMDWSL:assert EXPECTED_BACKEND=='vaapi','AMD WSL requires explicitly selected VAAPI; no NVIDIA default'
if GPUAMDLINUX:assert EXPECTED_BACKEND=='vaapi','Native RX5500 requires explicitly selected VAAPI'
EXPECT_SOFTWARE_DECODE=os.environ.get('LATENCY_EXPECT_SOFTWARE_DECODE')=='1'
assert EXPECTED_BACKEND in ('nvenc','vaapi','qsv','amf') and (EXPECTED_BACKEND=='amf' if GPUAMD else EXPECTED_BACKEND=='qsv' if GPUINTEL else EXPECTED_BACKEND=='nvenc' or (GPUWSL or GPUAMDLINUX) and EXPECTED_BACKEND=='vaapi'),'Exact GPU/backend gate required'
assert not GPUAMD or AMF_RUNTIME or not any(os.environ.get(k)=='1' for k in ('LATENCY_RUNTIME','LATENCY_SITE_OFF','LATENCY_FILTER_MATRIX')),'AMD in-place control requires exact TRANSPORT-042 follow-up'
assert not GPUAMDWSL or not any(os.environ.get(k)=='1' for k in (('LATENCY_FILTER_MATRIX','LATENCY_INSTALL_FFMPEG_STVI') if VAAPI_RUNTIME else ('LATENCY_RUNTIME','LATENCY_SITE_OFF','LATENCY_FILTER_MATRIX','LATENCY_INSTALL_FFMPEG_STVI'))),'AMD WSL runtime requires exact043; CUDA-filter/legacy-STVI remains unqualified'
assert not GPUINTEL or not any(os.environ.get(k)=='1' for k in ('LATENCY_RUNTIME','LATENCY_SITE_OFF','LATENCY_FILTER_MATRIX')),'Native Intel runtime control/filter scope is separately unqualified'
assert not EXPECT_SOFTWARE_DECODE or (GPUWSL or GPUAMDLINUX) and EXPECTED_BACKEND=='vaapi','Do not weaken NVDEC proof'
INSTALL_FFMPEG_STVI=os.environ.get('LATENCY_INSTALL_FFMPEG_STVI')=='1'
assert not INSTALL_FFMPEG_STVI or GPUWSL,'STVI commissioning needs exact WSL test scope'
GROWING_JOB=os.environ.get('LATENCY_GROWING_JOB','')
GROWING_MEDIA=int(os.environ.get('LATENCY_GROWING_MEDIA_ID','0'))
if GROWING_JOB or GROWING_MEDIA:
 assert (GPUWSL or NATIVE_WINDOWS or GPUAMDLINUX) and re.fullmatch('[a-f0-9]{32}',GROWING_JOB) and GROWING_MEDIA>0,'Exact commissioned native/WSL test-recording custody required'
 assert os.environ.get('LATENCY_RUNTIME')!='1' and os.environ.get('LATENCY_ADAPTIVE')!='1','Separate growing and rate gates'
SERVER_DEINTERLACE=os.environ.get('LATENCY_DEINTERLACE','auto')
SERVER_PROCESSING=os.environ.get('LATENCY_PROCESSING','hls')
if not qualified_processing(TASK,SERVER_PROCESSING):raise SystemExit('Unqualified processing profile')
if SERVER_PROCESSING!='hls' and not FILTER_MATRIX:raise SystemExit('Explicit legacy filter matrix required')
if SERVER_DEINTERLACE not in ('auto','on','off'):raise SystemExit('Unknown deinterlacing policy')
if SERVER_DEINTERLACE!='auto' and not FILTER_MATRIX:raise SystemExit('Explicit qualified filter matrix required')
def cancel_owned_gate(signum,frame):raise KeyboardInterrupt('Owned gate cancelled; restore checkpoint')
signal.signal(signal.SIGTERM,cancel_owned_gate)
if not qualified_target(e.device()['alias'],a.serial,e.device_serial('non_pro'),SERVER,TASK):
 raise SystemExit('Exact Non-Pro and commissioned stock test-server aliases required')
REMOTE=os.environ.get('LATENCY_REMOTE','')
PUSH_REMOTE=os.environ.get('LATENCY_PUSH_REMOTE','')
if PUSH_REMOTE not in ('','800','2000'):raise SystemExit('Unreviewed Push remote profile')
if REMOTE not in ('','2000','800'):raise SystemExit('Unreviewed remote profile')
REMOTE_CAPTURE=os.environ.get('LATENCY_REMOTE_CAPTURE')=='1'
assert not REMOTE_CAPTURE or (GPUAMDWSL or GPUAMDLINUX) and REMOTE=='800' and os.environ.get('LATENCY_MODES')=='hls','Physical reduced-rate caption capture requires exact AMD HLS scope'
if TASK not in ('TRANSPORT-002','TRANSPORT-003','TRANSPORT-005','TRANSPORT-007','TRANSPORT-008','TRANSPORT-009','TRANSPORT-010','TRANSPORT-012','TRANSPORT-014','TRANSPORT-017','TRANSPORT-021','TRANSPORT-022','TRANSPORT-024','TRANSPORT-029','TRANSPORT-030','TRANSPORT-031','TRANSPORT-032','TRANSPORT-033','TRANSPORT-034','TRANSPORT-038','TRANSPORT-039','TRANSPORT-040','TRANSPORT-042','TRANSPORT-043','TRANSPORT-044','TRANSPORT-045','AUDIO-007','AUDIO-009'):raise SystemExit('Unreviewed task ID')
if TASK in ('TRANSPORT-031','TRANSPORT-032','TRANSPORT-033','TRANSPORT-034') and not GPU225:raise SystemExit('NVIDIA gate requires its separately commissioned225 alias')
if TASK=='TRANSPORT-038' and not GPUWSL:raise SystemExit('WSL226 requires its explicit Linux WSL alias; native Windows is not interchangeable')
if TASK=='TRANSPORT-039' and not GPUINTEL:raise SystemExit('Intel185 requires explicit stock native Windows alias')
if TASK=='TRANSPORT-040' and not (GPUAMD or GPUAMDWSL):raise SystemExit('AMD176 requires an explicit native or separate WSL alias')
if TASK=='TRANSPORT-042' and not AMF_RUNTIME:raise SystemExit('Native AMF follow-up requires its exact host/alias')
if TASK=='TRANSPORT-043' and not VAAPI_RUNTIME:raise SystemExit('VAAPI follow-up requires its exact WSL176 host/alias')
if TASK=='TRANSPORT-044' and not GPUAMDLINUX:raise SystemExit('Native AMD requires exact225/ubuntu_amd alias')
if TASK=='TRANSPORT-045' and not (GPUNV172 or GPUNV172WSL):raise SystemExit('Returned NVIDIA requires explicit native/WSL172 alias')
if TASK=='TRANSPORT-045' and os.environ.get('LATENCY_RUNTIME')=='1' and os.environ.get('LATENCY_SITE_OFF')!='1' and os.environ.get('LATENCY_SKIP_OVERRIDES')!='1':
 assert os.environ.get('LATENCY_ADAPTIVE')=='1','In-place controller override gate requires adaptive playback enabled, not just runtime capability'
out=(ROOT.parent.parent / 'workspace/opensagetv-vibe-android-client/tmp/active')/('GFX-003' if GFX_CHILD else TASK);out.mkdir(parents=True,exist_ok=True)
stamp=time.strftime('%Y%m%dT%H%M%SZ',time.gmtime());r={'passed':False,'rows':[],'task':'GFX-003' if GFX_CHILD else TASK,'parentTask':TASK if GFX_CHILD else None};checkpoint=False;lease=False;original_cc=None;context=None;core=None;original_rate=None;owns_connection=False;active_override=None
def snap():
 s=a.player_state_snapshot()
 return {k:v for k,v in s.items() if k!='raw' and (k.startswith(('health_','mimDirect','mimHls','mimAccepted','serverSeek','fixedCaption','legacyCaption')) or k in ('mediaTimeMs','streaming','clientId','connected','serverAddress','automationReady'))}

def test_consumer_idle(activity):
 if not GROWING_JOB:return activity.get('safeToRestart') is True
 job=core._request('recording.test',operation='status',job_id=GROWING_JOB)
 r['ownedGrowingRecording']=job
 r['growingIsRestartIdle']=False
 return owned_growing_idle(activity,job,GROWING_MEDIA)

def user_preferences():
 tree=ET.fromstring(a.shell('run-as opensagetv.vibe.miniclient.debug cat shared_prefs/opensagetv.vibe.miniclient.debug_preferences.xml'))
 return {v.attrib['name']:(v.tag,v.attrib.get('value',v.text or ''),tuple(sorted(c.text or '' for c in v))) for v in tree if v.attrib['name']!='client_diagnostics_web/status'}
def preference_signature(values):return hashlib.sha256(json.dumps(values,sort_keys=True).encode()).hexdigest()
def wait(test,limit=60):
 end=time.monotonic()+limit
 while time.monotonic()<end:
  s=snap()
  if test(s):return s
  time.sleep(.25)
 r['failedState']=s;raise RuntimeError('Bounded wait failed')

def restore_step(name,action):
 try:r[name]=action()
 except Exception as error:
  r.setdefault('restorationErrors',{})[name]=type(error).__name__
  r['passed']=False

def choose_second_audio_from_ui(row):
 # Existing typed MCP panel control plus observed UI bounds; never a guessed
 # coordinate or a new server/private Core test API. One tap per action.
 path='/data/local/tmp/vibe-audio-007-'+stamp+'.xml'
 assert a.shell('if [ -e '+path+' ]; then echo present; else echo absent; fi').strip()=='absent'
 def hierarchy():
  a.shell('uiautomator dump '+path,timeout=15)
  raw=a.shell('cat '+path,timeout=5)
  start=raw.find('<?xml');end=raw.rfind('</hierarchy>')
  assert start>=0 and end>start,'Complete Android UI hierarchy required'
  return ET.fromstring(raw[start:end+len('</hierarchy>')])
 def observed_bounds(node):
  bounds=re.fullmatch(r'\[(\d+),(\d+)\]\[(\d+),(\d+)\]',node.attrib.get('bounds',''))
  assert bounds,'Observed node bounds required'
  x1,y1,x2,y2=map(int,bounds.groups());assert x2>x1 and y2>y1
  return x1,y1,x2,y2
 def tap(node):
  x1,y1,x2,y2=observed_bounds(node)
  a.shell('input tap '+str((x1+x2)//2)+' '+str((y1+y2)//2))
 try:
  row['audioMenu']=a.show_active_player_adjustments(panel='audio');time.sleep(.5)
  tree=hierarchy()
  # Saved focus may scroll the audio row above the viewport. Scroll only the
  # observed panel, with a bounded count, before declaring the row missing.
  for attempt in range(4):
   if any(n.attrib.get('text')=='Audio Stream' or n.attrib.get('content-desc')=='Audio Settings, collapsed' for n in tree.iter('node')):break
   scrolls=[n for n in tree.iter('node') if n.attrib.get('scrollable')=='true']
   assert len(scrolls)==1,'Unique observed settings scroll area required'
   x1,y1,x2,y2=observed_bounds(scrolls[0]);x=(x1+x2)//2;inset=(y2-y1)//5
   a.shell('input swipe '+str(x)+' '+str(y1+inset)+' '+str(x)+' '+str(y2-inset)+' 300')
   time.sleep(.5);tree=hierarchy()
  # This panel intentionally remembers section expansion. Respect the saved
  # navigation state rather than assuming the initially-expanded default.
  collapsed=[n for n in tree.iter('node') if n.attrib.get('content-desc')=='Audio Settings, collapsed']
  if collapsed:
   assert len(collapsed)==1,'Unique collapsed Audio Settings section required'
   tap(collapsed[0]);time.sleep(.5);tree=hierarchy()
  row['audioMenuHierarchy']=[{k:n.attrib.get(k,'') for k in ('text','content-desc','bounds','clickable','enabled')} for n in tree.iter('node')]
  picture=out/(stamp+'-audio-panel.png');a.screenshot(picture)
  row['audioMenuScreenshot']=str(picture)
  items=[n for n in tree.iter('node') if n.attrib.get('text')=='Audio Stream']
  assert len(items)==1,'Exact Audio Stream control required'
  tap(items[0]);time.sleep(.5);tree=hierarchy()
  labels=[n.attrib.get('text','') for n in tree.iter('node')]
  assert 'Active audio track' in labels and any('Track 1' in text for text in labels),'Source-choice dialog required'
  targets=[n for n in tree.iter('node') if n.attrib.get('text','').startswith('Track 2')]
  assert len(targets)==1,'Exactly one second source choice required'
  picture=out/(stamp+'-audio-source-choices.png');a.screenshot(picture)
  row['audioMenuChoices']={'sourceCount':2,'secondLabel':targets[0].attrib['text'],'screenshot':str(picture)}
  tap(targets[0])
  time.sleep(.5);a.shell('input keyevent 4') # close returned Audio Settings only
  return {'accepted':True,'selectionDomain':'source','inputPath':'observed_audio_menu_choice'}
 finally:
  a.shell('rm -f '+path,timeout=5) # exact newly owned generated hierarchy only

def gpu_producer(require_full_gpu=True):
 # config_get intentionally accepts Boolean settings only. Use the existing
 # read-only MIM management diagnostic, not an arbitrary API/config bypass.
 if NATIVE_WINDOWS:
  native_source=r'V:\OpenSageTV_Vibe_Tests\VibeAudioSelection-ATSC-EN1000-ES440.ts' if NATIVE_AUDIO else r'V:\OpenSageTV_Vibe_Tests\VibeSeekTest-1080i-MPEG2-AC3-CC.ts'
  if GROWING_JOB:
   owned=core._request('recording.test',operation='status',job_id=GROWING_JOB)
   current=core.ui_state(context).get('media',{})
   assert owned.get('recording') is True and owned.get('stopSubmitted') is False and owned.get('mediaFileId')==GROWING_MEDIA,'Growing job no longer owned/active'
   assert current.get('mediaFileId')==GROWING_MEDIA and len(current.get('paths',[]))==1,'Exact current growing source required'
   native_source=current['paths'][0]
   assert isinstance(native_source,str) and re.match(r'^[A-Za-z]:[\\/]',native_source),'Native absolute recording path required'
  probe="""import sys,json
from pathlib import Path
sys.path.insert(0,'/workspace/web-client-plugin/tests')
from windows_encoder_evidence import WindowsEncoderEvidence
# Sentinel is not source custody: host status is validated below against the
# only active MIM, exact canonical input and its one actual real-engine child.
with WindowsEncoderEvidence(Path('/workspace/web-client-plugin'),'0'*32,__NATIVE_ALIAS__) as observer:r=observer.runtime_status185()
jobs=r['status'].get('activeJobs',[]);assert len(jobs)==1,'Require isolated native MIM producer'
job=jobs[0];assert job.get('input','').replace('\\\\','/').lower()==__NATIVE_SOURCE__,'Exact owned native source required'
children=[v for v in r['children'] if v['parent']==job['mimPid']];assert len(children)==1,'Require one owned real encoder child'
job['encoderProcessIdentity']={k:children[0][k] for k in ('pid','startedUtc')};job['encoderCommand']=children[0]['command']
assert __NATIVE_ENCODER__ in job['encoderCommand'],'Exact selected native hardware encoder required'
if __IS_INTEL__:assert 'child_device=0' in job['encoderCommand'],'Exact UHD QSV route required'
print(json.dumps({'activeJobs':[job]}))
"""
  probe=probe.replace('__NATIVE_SOURCE__',json.dumps(native_source.replace('\\','/').lower()))
  probe=probe.replace('__NATIVE_ALIAS__',repr('windows_nv172' if GPUNV172 else 'windows_amd' if GPUAMD else 'windows_fixed')).replace('__NATIVE_ENCODER__',repr('h264_'+EXPECTED_BACKEND)).replace('__IS_INTEL__',repr(GPUINTEL))
  status=json.loads(subprocess.run(['/opt/opensagetv-vibe/web-python/bin/python','-c',probe],capture_output=True,text=True,check=True,timeout=25).stdout)
  job=status['activeJobs'][0];r.setdefault('gpuObservations',[]).append(status['activeJobs'])
  assert job.get('hardwareEncode') is True and job.get('encoder')=='h264_'+EXPECTED_BACKEND,job
  return job # report actual decode/filter; conservative Windows Push can CPU-decode
 probe="""import importlib.util,shlex,json
spec=importlib.util.spec_from_file_location('c','/workspace/web-client-plugin/scripts/commission-mobile.py')
c=importlib.util.module_from_spec(spec);spec.loader.exec_module(c)
amd_wsl=os.environ.get('LATENCY_TASK') in ('TRANSPORT-040','TRANSPORT-043') and os.environ.get('SAGETV_TEST_SERVER_ALIAS')=='windows_amd_wsl'
amd_linux=os.environ.get('LATENCY_TASK')=='TRANSPORT-044' and os.environ.get('SAGETV_TEST_SERVER_ALIAS')=='ubuntu_amd'
nv_wsl=os.environ.get('LATENCY_TASK')=='TRANSPORT-045' and os.environ.get('SAGETV_TEST_SERVER_ALIAS')=='windows_nv172_wsl'
wsl=os.environ.get('LATENCY_TASK')=='TRANSPORT-038' and os.environ.get('SAGETV_TEST_SERVER_ALIAS')=='windows_wsl' or amd_wsl or nv_wsl
cfg=c.configuration('windows_nv172_wsl' if nv_wsl else 'ubuntu_amd' if amd_linux else 'windows_amd_wsl' if amd_wsl else 'windows_wsl' if wsl else 'ubuntu_gpu' if os.environ.get('SAGETV_TEST_SERVER_ALIAS')=='ubuntu_gpu' else 'vibe')
if amd_linux:assert cfg['address']=='192.168.10.225' and cfg.get('server_platform')=='linux-native' and cfg.get('qualification_profile')=='amd-linux225','Exact native AMD host profile required'
allowed_wsl=('192.168.10.172',) if nv_wsl else ('192.168.10.176','192.168.10.172') if amd_wsl and os.environ.get('LATENCY_TASK')=='TRANSPORT-043' else ('192.168.10.176',) if amd_wsl else ('192.168.10.226',)
assert cfg['address'] in allowed_wsl and cfg.get('server_platform')=='linux-wsl2' if wsl else cfg['address'] in (STOCK_SERVER,'192.168.10.225')
with c.ssh(cfg) as ssh:
 prefix='docker exec '+shlex.quote(cfg['unraid_container_name'])+' '
 status=json.loads(c.remote(ssh,prefix+'/opt/sagetv/server/plugins/SageTVFFmpegPlugin/runtime/ffmpeg_MIM --mim-status'))
 if os.environ.get('LATENCY_TASK') in ('TRANSPORT-033','TRANSPORT-034','TRANSPORT-038') or amd_wsl or amd_linux or nv_wsl:
  processes=c.remote(ssh,prefix+'ps -eo pid,ppid,comm').splitlines()
  for job in status.get('activeJobs',[]):
   matches=[int(line.split()[0]) for line in processes if len(line.split())==3 and line.split()[1]==str(job['mimPid']) and line.split()[2]=='ffmpeg.real']
   assert len(matches)==1,'Need exactly one owned real encoder child'
   pid=matches[0];raw=c.remote(ssh,prefix+'cat /proc/'+str(pid)+'/stat').rsplit(')',1)[1].split()
   job['encoderProcessIdentity']={'pid':pid,'startTicks':raw[19]}
   if os.environ.get('LATENCY_TASK')=='TRANSPORT-043' or amd_linux or nv_wsl:
    job['encoderCommand']=c.remote(ssh,prefix+'cat /proc/'+str(pid)+'/cmdline').replace(chr(0),' ')
 print(json.dumps(status))
"""
 probe='import os\n'+probe
 status=json.loads(subprocess.run(['/opt/opensagetv-vibe/web-python/bin/python','-c',probe],
     capture_output=True,text=True,check=True,timeout=25).stdout)
 jobs=status.get('activeJobs',[])
 r.setdefault('gpuObservations',[]).append(jobs)
 assert len(jobs)==1,'Require one independently isolated producer, not last-job guessing'
 job=jobs[0]
 if NATIVE_AUDIO:assert job.get('input')=='/var/media/OpenSageTV_Vibe_Tests/VibeAudioSelection-ATSC-EN1000-ES440.ts','Exact Linux selected-tone source required'
 if GPU225 or GPUWSL or GPUAMDLINUX:assert job.get('encoder')=='h264_'+EXPECTED_BACKEND,job
 if GPUAMDLINUX:
  assert '/dev/dri/renderD129' in job.get('encoderCommand',''),'Exact RX5500 render device required'
 assert job.get('hardwareEncode') is True and (not require_full_gpu or EXPECT_SOFTWARE_DECODE or job.get('hardwareDecode') is True),job
 if EXPECT_SOFTWARE_DECODE:assert job.get('hardwareDecode') is False,'Encode-only fallback must not claim GPU decode'
 assert job.get('captionSideChannel') is True,job
 if os.environ.get('LATENCY_MATCHED_QSV')=='1':
  assert os.environ.get('LATENCY_MATCHED')=='1' and job.get('encoder')=='h264_qsv','Comparison requires the same actual QSV encoder: '+str(job)
 return job

def filter_process_witness():
 probe="""import importlib.util,json,os
spec=importlib.util.spec_from_file_location('c','/workspace/web-client-plugin/scripts/commission-mobile.py')
c=importlib.util.module_from_spec(spec);spec.loader.exec_module(c);cfg=c.configuration('ubuntu_amd' if os.environ.get('SAGETV_TEST_SERVER_ALIAS')=='ubuntu_amd' else 'windows_wsl' if os.environ.get('SAGETV_TEST_SERVER_ALIAS')=='windows_wsl' else 'ubuntu_gpu')
with c.ssh(cfg) as ssh:
 raw=c.remote(ssh,'docker exec '+cfg['unraid_container_name']+' ps -eo pid,args')
 encoder='h264_vaapi' if os.environ.get('SAGETV_TEST_SERVER_ALIAS')=='ubuntu_amd' else 'h264_nvenc'
 print(json.dumps([line.strip() for line in raw.splitlines() if 'ffmpeg.real ' in line and 'VibeSeekTest-' in line and '-c:v '+encoder in line]))
"""
 commands=json.loads(subprocess.run(['/opt/opensagetv-vibe/web-python/bin/python','-c',probe],capture_output=True,text=True,check=True,timeout=25).stdout)
 assert len(commands)==1,'Require exactly one source-owned selected encoder'
 command=commands[0]
 if GPUAMDLINUX:
  assert '/dev/dri/renderD129' in command and '-c:v h264_vaapi' in command,command
  if SERVER_DEINTERLACE=='off':assert not any(v in command for v in ('yadif','bwdif','deinterlace_vaapi')),command
  else:assert 'deinterlace_vaapi=' in command,command
 elif SERVER_DEINTERLACE=='off':assert 'yadif' not in command and 'bwdif' not in command,command
 else:assert 'yadif_cuda=' in command,command
 return {'requested':SERVER_DEINTERLACE,'command':command}
try:
 a.connect();assert e.device()['alias']=='firetv-non-pro' and a.device_info()['ro.product.model']=='AFTMM'
 package_info=a.package_info()
 r['clientBuild']={'versionCode':int(re.search(r'versionCode=(\d+)',package_info).group(1)),
                   'versionName':re.search(r'versionName=([^\s]+)',package_info).group(1)}
 assert not snap().get('connected'),'Non-Pro active: refuse interruption'
 r['networkProxyCheckpoint']=capture_proxy(a)
 assert r['networkProxyCheckpoint']['global_http_proxy_host'] in ('null',''),'Unthrottled timing requires no effective manual proxy; preserve it unchanged'
 core=CoreMcpApiClient.discover(SERVER)
 # Stock can retain a disconnected UI briefly after the previous row exits.
 # Wait read-only for its removal; never dismiss another client or recording.
 idle_deadline=time.monotonic()+90
 while True:
  activity=core._request('server.activity')
  if test_consumer_idle(activity):break
  assert activity.get('recordingCount')==0 and activity.get('connectedClientCount')==0,'Other server activity'
  assert time.monotonic()<idle_deadline,'Server UI cleanup still pending'
  time.sleep(1)
 original_user_preferences=user_preferences();r['userPreferencesBefore']=preference_signature(original_user_preferences)
 r['checkpoint']=a.checkpoint_settings();checkpoint=True
 print('PHASE exact device/checkpoint/idle guards passed',flush=True)
 if os.environ.get('LATENCY_SITE_OFF')=='1':
  r['runtimeSiteOffWitness']=core._request('plugin.config_get',plugin_id=PROVIDER_ID,setting='stdinctrl.runtime_bitrate_control')['value']
  assert r['runtimeSiteOffWitness']=='false','Disabled-control fallback requires actual site policy off'
 if os.environ.get('LATENCY_RUNTIME')=='1' and os.environ.get('LATENCY_SITE_OFF')!='1':
  original_rate=core._request('plugin.config_get',plugin_id=PROVIDER_ID,setting='stdinctrl.runtime_bitrate_control')['value']
  r['runtimeSiteCheckpoint']=original_rate
  if original_rate!='true':core._request('plugin.config_set',plugin_id=PROVIDER_ID,setting='stdinctrl.runtime_bitrate_control',expected=original_rate,value='true',confirm=True)
 r['power']=awake.begin(e.device_serial(),awake.state_path(e.device_serial()),scope=TASK);lease=True
 fixture=r'V:\OpenSageTV_Vibe_Tests\VibeSeekTest-1080i-MPEG2-AC3-CC.ts' if NATIVE_WINDOWS else '/var/media/OpenSageTV_Vibe_Tests/VibeSeekTest-1080i-MPEG2-AC3-CC.ts'
 if NATIVE_AUDIO:fixture='/var/media/OpenSageTV_Vibe_Tests/VibeAudioSelection-ATSC-EN1000-ES440.ts' if GPUWSL or GPUAMDLINUX else r'V:\OpenSageTV_Vibe_Tests\VibeAudioSelection-ATSC-EN1000-ES440.ts'
 if os.environ.get('LATENCY_FIXTURE')=='caption90':
  assert TASK in ('TRANSPORT-009','TRANSPORT-017','TRANSPORT-021','TRANSPORT-022')
  fixture='/var/media/OpenSageTV_Vibe_Tests/VibeCaptionTest-1080i-CEA608-90s-2s.ts'
 media={'mediaFileId':GROWING_MEDIA} if GROWING_JOB else core.resolve_exact_path(fixture);r['media']=media
 for mode in os.environ.get('LATENCY_MODES','hls,transcoded_push').split(','):
  if GROWING_JOB:
   r['tunerLoanGuard']=CoreMcpApiClient.discover(STOCK_SERVER)._request('server.activity')
   assert r['tunerLoanGuard'].get('safeToRestart') is True,'232 must remain idle while borrowing tuner3'
  assert mode in ('hls','transcoded_push','http_ts','websocket_ts'),'Unreviewed transport'
  capture_requested=os.environ.get('LATENCY_CAPTURE')=='1' and os.environ.get('LATENCY_CAPTURE_MODE',mode)==mode
  ownedDirect=mode!='transcoded_push'
  assert SERVER_PROCESSING=='hls' or mode=='hls','Legacy processing exposes no continuous delivery selector'
  if not GROWING_JOB:core.clear_watched(media['mediaFileId']) # canonical generated fixture only
  r['config']=a.set_player_config(player=os.environ.get('LATENCY_PLAYER','media3'),gsy_engine=os.environ.get('LATENCY_GSY_ENGINE','system'),streaming='fixed' if ownedDirect else 'transcoded_push',decoding='hardware',mim_direct_mode='hls',mim_direct_delivery=mode if mode in ('http_ts','websocket_ts') else 'hls',mim_direct_adaptive_quality=os.environ.get('LATENCY_ADAPTIVE')=='1',mim_direct_runtime_rate=os.environ.get('LATENCY_RUNTIME')=='1',fixed_encoding_preference='always',fixed_encoding_format='mpegts',fixed_video_bitrate_kbps=4000,fixed_audio_codec='aac',fixed_audio_bitrate_kbps=128,fixed_audio_channels='source')
  if EXPECTED_BACKEND=='vaapi':r['explicitHardwareBackend']=a.set_player_config(mim_direct_hardware_backend='vaapi')
  if GPUINTEL:r['explicitHardwareBackend']=a.set_player_config(mim_direct_hardware_backend='qsv')
  if GPUAMD:r['explicitHardwareBackend']=a.set_player_config(mim_direct_hardware_backend='amf')
  if GPUNV172 or GPUNV172WSL:r['explicitHardwareBackend']=a.set_player_config(mim_direct_hardware_backend='nvenc')
  if os.environ.get('LATENCY_GROWING_RESOLUTION'):
   assert GROWING_JOB and GPUAMDWSL and mode=='hls' and os.environ['LATENCY_GROWING_RESOLUTION']=='D1','Exact scaled WSL040 growing case only'
   r['growingResolutionConfig']=a.set_player_config(fixed_video_resolution='D1')
  if FILTER_MATRIX:
   assert ownedDirect or SERVER_DEINTERLACE=='auto','Server Deinterlace is disabled for continuous Push'
   r['serverFilterConfig']=a.set_player_config(video_deinterlace_mode='auto',mim_direct_deinterlace=SERVER_DEINTERLACE,mim_direct_mode=SERVER_PROCESSING)
  if REMOTE:
   assert mode=='hls' and (TASK in ('TRANSPORT-010','TRANSPORT-029','TRANSPORT-030','TRANSPORT-031') or GPUAMD or GPUAMDWSL or GPUAMDLINUX) and os.environ.get('LATENCY_ADAPTIVE')=='1'
   remote_resolution=os.environ.get('LATENCY_REMOTE_RESOLUTION','D1');assert remote_resolution in ('D1','SOURCE')
   r['remoteConfig']=a.set_player_config(fixed_caption_side_channel_port=31911,mim_direct_minimum_kbps=250,fixed_video_resolution=remote_resolution,fixed_audio_channels='2',fixed_audio_bitrate_kbps=128)
  if os.environ.get('LATENCY_HLS_OUTAGE')=='1':
   assert TASK=='TRANSPORT-034' and GPU225 and mode=='hls'
   r['outageEndpoint']=a.set_player_config(fixed_caption_side_channel_port=31911)
  print('PHASE configured '+mode,flush=True)
  if os.environ.get('LATENCY_MATCHED')=='1':
   assert TASK in ('TRANSPORT-009','TRANSPORT-017','TRANSPORT-021','TRANSPORT-022','TRANSPORT-024')
   r['matchedOutput']=a.set_player_config(fixed_video_resolution='SOURCE',fixed_video_fps='SOURCE',fixed_audio_channels='2',fixed_audio_bitrate_kbps=128)
   r['comparisonScope']={'source':'same canonical MPEG2/AC3/CEA fixture','videoKbps':4000,'resolution':'SOURCE','audio':'AAC128 stereo','decoder':'Hardware','directReserveMs':20000,'stockPushReserveMs':50000,'reserveDifference':'intrinsic qualified paths; not a controlled equal-reserve experiment'}
   if os.environ.get('LATENCY_MATCHED_QSV')=='1':
    assert os.environ.get('LATENCY_RUNTIME')=='1' and os.environ.get('LATENCY_ADAPTIVE')=='1' and os.environ.get('LATENCY_SKIP_OVERRIDES')=='1'
    # Select the already qualified Push QSV control profile without allowing
    # differing automatic startup/rate changes to confound this comparison.
    # Test-only checkpointed min=max; do not change production defaults.
    r['matchedRateBounds']=a.set_player_config(mim_direct_minimum_kbps=4000)
    r['comparisonScope'].update(encoder='h264_qsv',minimumKbps=4000,maximumKbps=4000)
  if os.environ.get('LATENCY_TAKEOVER')=='1':
   assert TASK=='TRANSPORT-008' and mode=='websocket_ts'
   a.set_player_config(fixed_caption_side_channel_port=31911)
  owns_connection=True
  if TASK=='TRANSPORT-043' or GPUAMDLINUX or GPUNV172 or GPUNV172WSL:
   assert not snap().get('connected'),'Preserve any active device session before isolated startup'
   r.setdefault('isolatedProcessStartups',[]).append({'mode':mode,'reason':'retire the preceding owned debug Activity before explicit fresh connection'})
   a.force_stop()
  a.launch();time.sleep(1)
  if not snap().get('connected'):
   r.setdefault('connectReplies',[]).append({'mode':mode,'reply':a.connect_server(address=SERVER,port=31913 if PUSH_REMOTE else 31099,save=False,renderer=CAPTION_RENDERER)})
  s=wait(lambda s:s.get('connected') and s.get('serverAddress')==SERVER)
  a.set_playback_trace_enabled(True)
  assert s['clientId']==e.device()['client_id']
  deadline=time.monotonic()+25
  while True:
   try:context=core.resolve_context(s['clientId']);break
   except Exception:
    if time.monotonic()>deadline:raise
    time.sleep(.4)
  if GPU225 or GPUWSL or NATIVE_WINDOWS or GPUAMDLINUX:
   r['initialUi225']=core.ui_state(context)
   r['initialClient225']={k:v for k,v in a.player_state_snapshot().items() if k!='raw'}
   a.screenshot(out/(stamp+'-initial225.png'))
   if not r['initialClient225'].get('automationReady'):
    r['home225']=core._request('ui.command',context=context,command='Home')
  wait(lambda s:s.get('automationReady'),30)
  if INSTALL_FFMPEG_STVI and 'stviCommissioning' not in r:
   info=core._request('plugin.inspect',plugin_id='SageTVFFmpegPluginSTVILinux',context=context,refresh=True)
   assert info.get('compatible') is True and info.get('type')=='STVI'
   assert info['version']=='0.1.37.20261206.1700','Exact reviewed STVI catalog required'
   r['stviCommissioning']={'inspect':info}
   if info.get('installedVersion')!=info['version']:
    job=core._request('plugin.install',plugin_id='SageTVFFmpegPluginSTVILinux',expected_version=info['version'],catalog_checkpoint=info['catalogCheckpoint'],context=context,confirm=True)
    r['stviCommissioning']['job']=job
    (out/(stamp+'-stvi-job.json')).write_text(json.dumps(r['stviCommissioning'],indent=2)+'\n')
    end=time.monotonic()+90
    while True:
     result=core._request('plugin.install_status',job_id=job['jobId'])
     r['stviCommissioning']['result']=result
     if result.get('terminal'):break
     assert time.monotonic()<end,'Inspect saved STVI job; never replay Install';time.sleep(1)
    assert result.get('phase')=='complete' and result.get('uiReloaded') is True,result
    wait(lambda s:s.get('automationReady'),30)
  original_cc=core.closed_caption_state(context)
  print('PHASE exact UI connected '+context,flush=True)
  if TASK=='TRANSPORT-045':
   m.bind_verified_sage_control_session(SERVER,s['clientId'],core,context)
   r['stockVerifierControl']='authenticated exact Core MCP/ui.list reused; ordered commands never retried'
  assert core.set_closed_caption_state(context,'CC1').get('ok')
  row={'mode':mode,'processing':SERVER_PROCESSING,'context':context,'samples':[]};r['rows'].append(row)
  if os.environ.get('LATENCY_START_THREADS')=='1':
   row['configuredHttpProxy']=a.shell('settings get global http_proxy').strip()
  if TASK=='TRANSPORT-024' or FENCED_TRACE:
   if FENCED_TRACE:
    checkpoint_trace=a.export_playback_trace(out/(stamp+'-'+mode+'-append-checkpoint.jsonl'))
    checkpoint_events=[json.loads(line) for line in checkpoint_trace.read_text().splitlines() if line.strip()]
    assert checkpoint_events,'Need an exact append checkpoint; preserve existing diagnostics'
    row['traceAppendCheckpoint']=checkpoint_events[-1]
   row['beforeWatchClientMonotonicMs']=int(a.playback_trace_status().get('traceCapturedMonotonicMs',0))
   assert row['beforeWatchClientMonotonicMs']>0,'Need current debug trace clock; health clock is not interchangeable'
  if (NATIVE_WINDOWS or GPUAMDLINUX or GPUNV172WSL) and not GROWING_JOB:
   # The previous connection can save its final bookmark during teardown,
   # after the early loop-level clear. Reset this generated fixture only
   # after the new exact context is ready; ordinary user bookmarks stay intact.
   row['fixtureBookmarkClearedBeforeWatch']=core.clear_watched(media['mediaFileId'])
  start=time.monotonic();row['watch']=core._request('media.watch',context=context,media_id=media['mediaFileId'],wait_ms=0)
  row['watchAckMs']=round((time.monotonic()-start)*1000)
  def started(s):
   ready=s.get('health_isPlaying') and int(s.get('health_videoRendered',0))>0 and int(s.get('health_audioRendered',0))>0
   if not ready and os.environ.get('LATENCY_START_THREADS')=='1' and time.monotonic()-start>=6 and 'startupThreads' not in row:
    # One existing read-only MCP action, never a playback command or retry.
    # This diagnostic round trip can perturb observation wall time; use the
    # player's monotonic HTTP/frame markers for the latency comparison.
    try:row['startupThreads']=core._request('diagnostics.threads')
    except Exception as error:row['startupThreads']={'unavailable':type(error).__name__}
    try:row['startupTcp']=a.shell('cat /proc/net/tcp',timeout=4)
    except Exception as error:row['startupTcp']={'unavailable':type(error).__name__}
    try:row['startupTcp6']=a.shell('cat /proc/net/tcp6',timeout=4)
    except Exception as error:row['startupTcp6']={'unavailable':type(error).__name__}
   return ready
  s=wait(started)
  row['firstObservedAvMs']=round((time.monotonic()-start)*1000);row['started']=s
  if TASK=='TRANSPORT-045' and os.environ.get('LATENCY_START_ONLY')=='1' and not GROWING_JOB:
   row['fromZeroStartupWitness']=core.ui_state(context)
   raw_start=row['fromZeroStartupWitness'].get('rawMediaTimeMs')
   assert type(raw_start) in (int,float) and 0<=raw_start<20000,'Generated fixture startup resumed an old file position; do not label it from-zero'
  print('PHASE decoded A/V '+mode+' '+str(row['firstObservedAvMs'])+'ms',flush=True)
  if GPU225 or GPUWSL or NATIVE_WINDOWS or GPUAMDLINUX:row['gpuProducerAtStart']=gpu_producer()
  if GROWING_JOB:assert row['gpuProducerAtStart'].get('activeFile') is True,'Actual growing producer required'
  if os.environ.get('LATENCY_GROWING_RESOLUTION'):
   assert 0<s.get('health_videoWidth',0)<=720 and 0<s.get('health_videoHeight',0)<=480,'Actual scaled growing output required'
  if FILTER_MATRIX and ownedDirect:
   assert s.get('mimAcceptedDeinterlace')==SERVER_DEINTERLACE,(SERVER_DEINTERLACE,s.get('mimAcceptedDeinterlace'))
   if mode=='hls':row['processingWitness']=hls_processing_witness(SERVER_PROCESSING,s)
   row['filterProcessAtStart']=filter_process_witness()
  if (TASK=='TRANSPORT-024' or FENCED_TRACE) and (mode=='transcoded_push' or FENCED_TRACE):
   startup_trace=a.export_playback_trace(out/(stamp+'-'+os.environ.get('LATENCY_LABEL','candidate')+'-startup-trace.jsonl'))
   startup_events=[json.loads(line) for line in startup_trace.read_text().splitlines() if line.strip()]
   if FENCED_TRACE:startup_events=events_after_checkpoint(startup_events,row['traceAppendCheckpoint'])
   row['startupFramePhases']=(push_startup_phases(startup_events,row['beforeWatchClientMonotonicMs']) if mode=='transcoded_push' else path_frame_phases(startup_events,row['beforeWatchClientMonotonicMs'],startup=True))
   row['startupTrace']=str(startup_trace)
   print('OBSERVED startup '+json.dumps(row['startupFramePhases']),flush=True)
   row['gpuProducerAtStart']=gpu_producer()
  if PUSH_REMOTE:
   assert TASK in ('TRANSPORT-010','TRANSPORT-029') and mode=='transcoded_push' and os.environ.get('LATENCY_ADAPTIVE')=='1' and os.environ.get('LATENCY_RUNTIME')=='1'
   first_producer=gpu_producer();row['pushRemote']={'profileKbps':int(PUSH_REMOTE),'physicalVpn':False,'latencyEmulated':False,'samples':[],'expected':'automatic pressure reduction' if PUSH_REMOTE=='800' else 'healthy conservative seed'}
   deadline=time.monotonic()+115;stable_since=None
   while True:
    state=snap();row['pushRemote']['samples'].append(state)
    target=int(state.get('mimDirectVideoTargetKbps',0))
    healthy=state.get('health_isPlaying') and (250<=target<1000 if PUSH_REMOTE=='800' else 1000<=target<=1500)
    if healthy:
     if stable_since is None:stable_since=time.monotonic()
     if time.monotonic()-stable_since>=18:break
    else:stable_since=None
    assert time.monotonic()<deadline,'No sustained buffer-only Push downshift/output under real media shaping'
    time.sleep(2)
   safe=target;row['pushRemote']['safeKbps']=safe
   assert gpu_producer()['mimPid']==first_producer['mimPid'],'Automatic reduction replaced the producer'
   print('READY restore Push capacity after '+('acknowledged automatic reduction ' if PUSH_REMOTE=='800' else 'healthy conservative start ')+str(safe),flush=True)
   deadline=time.monotonic()+125
   while True:
    state=snap();row['pushRemote']['samples'].append(state)
    if state.get('health_isPlaying') and safe<int(state.get('mimDirectVideoTargetKbps',0))<=4000:break
    assert time.monotonic()<deadline,'No buffer-only Push recovery after real capacity restoration'
    time.sleep(2)
   assert gpu_producer()['mimPid']==first_producer['mimPid'],'Automatic recovery replaced the producer'
   row['pushRemote']['recoveredKbps']=state['mimDirectVideoTargetKbps']
   seek=m.dev_server_seek_time(180000,timeout_s=40,max_attempts=1);row['pushRemote']['seek']=seek;assert seek.get('passed'),seek
   row['pushRemote']['afterSeek']=wait(lambda value:value.get('health_isPlaying') and 250<=int(value.get('mimDirectVideoTargetKbps',0))<=state['mimDirectVideoTargetKbps'],25)
   print('OBSERVED real Push automatic down/up and safe seek',flush=True)
  if TASK=='TRANSPORT-014':
   assert mode=='transcoded_push' and os.environ.get('LATENCY_RUNTIME')=='1' and os.environ.get('LATENCY_ADAPTIVE')=='1'
   row['startupSeed']=wait(lambda state:state.get('mimDirectVideoTargetKbps')==1000 and state.get('health_isPlaying'),20)
   row['gpuProducerAtStart']=gpu_producer()
   print('OBSERVED Push acknowledged conservative1000kbps startup with actual GPU A/V',flush=True)
  assert bool(s.get('mimHlsOwned'))==(mode=='hls' and SERVER_PROCESSING=='hls')
  assert ownedDirect or s.get('health_pushMode') is True
  if mode in ('http_ts','websocket_ts'):
   assert any(':actual='+v in s.get('mimDirectSessionState','') for v in ((mode,'http_ts_takeover') if os.environ.get('LATENCY_TAKEOVER')=='1' else (mode,))),'Requested native transport did not actually run'
   row['gpuProducerAtStart']=gpu_producer()
  if TASK in ('TRANSPORT-010','TRANSPORT-029','TRANSPORT-030') and mode=='hls' and os.environ.get('LATENCY_ADAPTIVE')=='1':
   assert s.get('mimDirectVideoTargetKbps')==1000,'Shared startup seed not acknowledged'
   row['sharedStartupPolicy']={'acknowledgedInitialKbps':1000,'configuredCeilingKbps':4000,'policyOwner':'MIM'}
  if (TASK=='TRANSPORT-005' and mode=='transcoded_push') or TASK in ('TRANSPORT-009','TRANSPORT-017','TRANSPORT-021','TRANSPORT-022') and mode not in ('http_ts','websocket_ts'):row['gpuProducerAtStart']=gpu_producer()
  if mode=='transcoded_push' and os.environ.get('LATENCY_SITE_OFF')=='1':
   if AMF_RUNTIME or VAAPI_RUNTIME or GPUNV172 or GPUNV172WSL:
    # Modern providers retain their fixed-rate output pipeline when only
    # adaptation is disabled. That is not an unavailable provider, and must
    # not be mistaken for an active runtime-control session.
    assert ':fixed_rate_pipeline:' in s.get('mimDirectSessionState',''),'Site-off did not retain the fixed-rate pipeline'
    assert '-sagetvamfratectrl' not in row['gpuProducerAtStart']['encoderCommand'],'Disabled native rate bridge remained active'
    assert '-sagetv_runtime_rate 1' not in row['gpuProducerAtStart']['encoderCommand'],'Disabled VAAPI rate bridge remained active'
   else:
    assert 'fixed_rate_provider_unavailable' in s.get('mimDirectSessionState',''),'Did not exercise unavailable-provider fallback'
  time.sleep(8)
  if CAPTION_RENDERER:
   row['captionRendererProbe']={'requestedRenderer':CAPTION_RENDERER,'state':snap(),'activity':a.app_status()}
   picture=out/(stamp+'-'+os.environ.get('LATENCY_LABEL','caption-renderer')+'-captions.png')
   a.screenshot(picture);row['captionRendererProbe']['screenshot']=str(picture)
  if os.environ.get('LATENCY_TAKEOVER')=='1':
   takeover=wait(lambda state:':actual=http_ts_takeover' in state.get('mimDirectSessionState','') and state.get('health_isPlaying') and state.get('health_firstVideoFrameRendered'),40)
   after=gpu_producer();assert after['mimPid']==row['gpuProducerAtStart']['mimPid'],'HTTP recovery replaced the encoder'
   row['httpTakeover']={'sameMimPid':True,'state':takeover}
   print('OBSERVED native WS loss recovered exact-byte HTTP with same encoder',flush=True)
  if os.environ.get('LATENCY_AUDIO')=='1' or NATIVE_AUDIO:
   assert (TASK in ('AUDIO-007','AUDIO-009') or NATIVE_AUDIO) and ownedDirect,'Source-audio test requires owned Direct transport'
   before=snap();assert before.get('mimDirectSourceAudioCount')==2 and before.get('mimDirectSourceAudioSelected')==1,before
   if NATIVE_AUDIO:
    marker=out/(stamp+'-'+os.environ.get('LATENCY_LABEL','native-audio')+'-'+mode+'-en1000-stage.json')
    marker.write_text(json.dumps(dict(scopeVerified=True,device=a.serial,server=SERVER,clientId=e.device()['client_id'],uiContext=context,mode=mode,expectedHz=1000,expiresAtMs=int(time.time()*1000)+30000)))
    row['firstToneCaptureStage']=str(marker);print('READY '+str(marker),flush=True);time.sleep(24)
   if TASK=='AUDIO-009' or NATIVE_AUDIO=='stv':
    row['sourceInventoryBefore']=core.ui_state(context).get('audioTracks',{})
    assert row['sourceInventoryBefore'].get('observed') and len(row['sourceInventoryBefore'].get('languages',[]))==2,'Stock STV must advertise both source choices'
    selectedByStv=core._request('ui.command',context=context,command='DVD Audio Change')
    row['audioSelection']={'accepted':selectedByStv.get('ok') is True,'selectionDomain':'source','path':'stock_stv_audio_change'}
   else:row['audioSelection']=choose_second_audio_from_ui(row) if (os.environ.get('LATENCY_AUDIO_MENU')=='1' or NATIVE_AUDIO=='menu') and mode=='hls' else a.set_audio_track(1)
   assert row['audioSelection'].get('accepted') is True and row['audioSelection'].get('selectionDomain')=='source',row['audioSelection']
   selected=wait(lambda s:s.get('mimDirectSourceAudioSelected')==2 and not s.get('mimDirectSourceAudioPending') and s.get('health_isPlaying') and s.get('health_firstVideoFrameRendered'),35)
   row['audioSelected']=selected
   if TASK=='AUDIO-009' or NATIVE_AUDIO:
    row['decodedAudioTrackCount']=a.player_state_snapshot().get('audioTrackCount')
    assert row['decodedAudioTrackCount']==1 and selected.get('health_audioChannels')==2,'Decode the selected stereo source as one output track'
   if TASK=='AUDIO-009' or NATIVE_AUDIO=='stv':
    row['sourceInventoryAfter']=core.ui_state(context).get('audioTracks',{})
    assert row['sourceInventoryAfter'].get('selectedIndex')==1,'STV must retain second source selection'
   origin=int(selected.get('mediaTimeMs',0));time.sleep(3)
   row['audioAdvancing']=wait(lambda s:s.get('health_isPlaying') and int(s.get('mediaTimeMs',0))>=origin+1500,10)
   print('PHASE selected second source audio with advancing A/V',flush=True)
  if REMOTE:
   row['remote']={'profileKbps':int(REMOTE),'requestDelayMs':100 if REMOTE=='2000' else 150,'minimumKbps':250,'maximumKbps':4000,'resolution':remote_resolution,'audioKbpsPerTrack':128,'audioChannelsPerTrack':2,'inPlace':os.environ.get('LATENCY_RUNTIME')=='1','samples':[],'physicalVpn':False}
   if GPUAMDLINUX and row['remote']['inPlace']:
    row['remote']['nativeEncoderBeforePressure']=row['gpuProducerAtStart']['encoderProcessIdentity']
    assert '-sagetv_runtime_rate 1' in row['gpuProducerAtStart']['encoderCommand'],'Native pressure gate requires actual native encoder option'
   deadline=time.monotonic()+280;stable=None
   while True:
    state=snap();now=time.monotonic();row['remote']['samples'].append({'atMs':round(now*1000),'state':state})
    target=int(state.get('mimDirectVideoTargetKbps',0))
    healthy=state.get('health_isPlaying') and not state.get('health_isBuffering',False)
    rate_ok=0<target<=400 if REMOTE=='800' else 1000<=target<=1500
    if GPU225 and REMOTE=='800':rate_ok=0<target<int(row['started'].get('mimDirectVideoTargetKbps',0))
    if TASK=='TRANSPORT-029' and REMOTE=='2000':rate_ok=1000<target<=1500
    if healthy and rate_ok:
     if stable is None:stable=(now,int(state.get('mediaTimeMs',0)))
     if now-stable[0]>=20 and int(state.get('mediaTimeMs',0))-stable[1]>=18000:break
    else:stable=None
    assert now<deadline,'Constrained playback did not reach a stable advancing tail'
    time.sleep(2)
   row['remote']['safeSeekRateKbps']=target
   if GPUAMDLINUX and row['remote']['inPlace']:
    row['remote']['nativeEncoderAfterPressure']=gpu_producer()['encoderProcessIdentity']
    assert row['remote']['nativeEncoderAfterPressure']==row['remote']['nativeEncoderBeforePressure'],'Native pressure adjustment replaced its encoder'
   if REMOTE_CAPTURE:
    row['remote']['captionAtStable']=snap();row['remote']['captionAuthorityAtStable']=core.closed_caption_state(context)
    row['remote']['fullscreenCapture']=m.dev_ensure_fullscreen_playback(timeout_s=8)
    marker=out/(stamp+'-amd-wsl-remote-caption-stage.json')
    marker.write_text(json.dumps(dict(scopeVerified=True,device=a.serial,server=SERVER,clientId=e.device()['client_id'],uiContext=context,mode='hls-remote-caption',expiresAtMs=int(time.time()*1000)+30000)))
    print('READY '+str(marker),flush=True);time.sleep(12)
    row['remote']['captionAfterCapture']=snap()
    captured=row['remote']['captionAfterCapture'];before_cc=row['remote']['captionAtStable']
    assert captured.get('fixedCaptionReceivedPackets',0)>0 and captured.get('fixedCaptionLastPollClockMs',-1)>before_cc.get('fixedCaptionLastPollClockMs',-1),'Replacement caption tap lost its attached playback clock'
    assert captured.get('legacyCaptionWireEventCount',0)>before_cc.get('legacyCaptionWireEventCount',0),'No fresh caption delivery during stable reduced-rate HDMI capture'
   print('OBSERVED stable constrained native playback; seek at acknowledged rate',flush=True)
  if TASK=='TRANSPORT-005':
   row['bufferSamples']=[]
   for _ in range(6):
    sample=snap();row['bufferSamples'].append({'observedMs':round((time.monotonic()-start)*1000),'state':sample})
    time.sleep(2)
  if HLS_SWITCH:
   assert (GPU225 or GPUINTEL or GPUAMD or GPUAMDWSL or GPUAMDLINUX) and mode=='hls' and os.environ.get('LATENCY_ADAPTIVE')=='1' and os.environ.get('LATENCY_RUNTIME')!='1'
   if os.environ.get('LATENCY_QUALITY_CC')=='1':assert GPUAMDWSL and mode=='hls','Exact WSL040 caption-transfer qualification only'
   seed=int(row['started'].get('mimDirectVideoTargetKbps',0));assert seed>0
   switching={'startupKbps':seed,'samples':[],'inPlaceClaim':False,'backend':EXPECTED_BACKEND}
   row['bufferDrivenSwitching']=switching
   if GPU225:row['nvencSwitching']=switching # retain existing report interface
   deadline=time.monotonic()+150
   while True:
    current=snap();switching['samples'].append(current)
    if int(current.get('mimDirectVideoTargetKbps',0))>seed and current.get('health_isPlaying') and current.get('health_firstVideoFrameRendered'):break
    assert time.monotonic()<deadline,'No actual buffer-driven HLS rate increase'
    time.sleep(2)
   switching['raisedKbps']=current['mimDirectVideoTargetKbps']
   switching['gpuAfterSwitch']=gpu_producer()
   before=int(current.get('mediaTimeMs',0));time.sleep(3)
   advanced=snap();assert int(advanced.get('mediaTimeMs',0))>before+1500 and advanced.get('health_isPlaying')
   switching['advancing']=advanced
   # A presented replacement is not yet the controller's learned healthy
   # rate. Let real eligible buffer reports qualify it before testing the
   # restart-retention policy; do not bypass warmup or inject confirmations.
   switching['healthyReports']=[];qualified=0;deadline=time.monotonic()+65
   while qualified<4:
    current=snap();switching['healthyReports'].append(current)
    observed=str(current.get('mimDirectQualityObservation',''))
    healthy=current.get('health_isPlaying') and int(current.get('mimDirectVideoTargetKbps',0))>=switching['raisedKbps'] and observed.startswith('MIM buffer-only: ') and not any(x in observed for x in ('ineligible','unavailable','draining','warming','unconfirmed'))
    qualified=qualified+1 if healthy else 0
    assert time.monotonic()<deadline,'No real healthy replacement buffer reports'
    time.sleep(4)
   print('OBSERVED '+EXPECTED_BACKEND+' HLS buffer-driven stream switch '+str(seed)+'->'+str(current['mimDirectVideoTargetKbps']),flush=True)
   if os.environ.get('LATENCY_QUALITY_CC')=='1':
    before_cc=snap();time.sleep(4);after_cc=snap()
    switching['captionTransfer']={'before':before_cc,'after':after_cc}
    assert after_cc.get('fixedCaptionReceivedPackets',0)>0 and after_cc.get('fixedCaptionLastPollClockMs',-1)>before_cc.get('fixedCaptionLastPollClockMs',-1),'Quality transfer lost attached caption clock'
    assert after_cc.get('legacyCaptionWireEventCount',0)>before_cc.get('legacyCaptionWireEventCount',0),'Quality transfer did not deliver fresh caption events'
  targets=() if PUSH_REMOTE else (120000,) if REMOTE else () if os.environ.get('LATENCY_START_ONLY')=='1' else (120000,135000,140000,145000,125000) if mode=='hls' and os.environ.get('LATENCY_RAPID')=='1' else (120000,135000,125000)
  if os.environ.get('LATENCY_AFFECTED_SMOKE')=='1':
   assert TASK=='TRANSPORT-045' and (GPUNV172 or GPUNV172WSL) and os.environ.get('LATENCY_PLAYER') in ('exoplayer','gsyplayer') and mode in ('hls','transcoded_push') and not REMOTE and not PUSH_REMOTE,'Exact returned-NVIDIA delegate smoke only'
   targets=(120000,)
   row['validationScope']='affected delegate: one ordered seek; primary Media3 full seek matrix retained separately'
  if os.environ.get('LATENCY_PORTABLE_SMOKE')=='1':
   assert TASK in ('TRANSPORT-043','TRANSPORT-044') and VAAPI_RUNTIME and not GROWING_JOB and not REMOTE and not PUSH_REMOTE
   targets=(120000,)
   row['validationScope']='same-source compiler/ABI replacement: one ordered seek and pause; earlier full seeks retained with native-rate matrix'
   assert '-sagetv_runtime_rate 1' in row['gpuProducerAtStart']['encoderCommand'],'ABI smoke must retain the qualified native-rate profile, not fixed fallback'
  if os.environ.get('LATENCY_FIXTURE')=='caption90' and os.environ.get('LATENCY_START_ONLY')!='1':targets=(30000,45000,35000)
  if GROWING_JOB:
   native=core.ui_state(context);available=int(native['seekEndMs'])-int(native['seekStartMs'])
   assert available>45000,'Actual growing recording needs a safe seek window'
   targets=(available-30000,available-12000,available-20000)
   row['growingSeekWindow']={'availableMs':available,'restartIdle':False}
  for target in targets:
   before_seek_monotonic=int(a.playback_trace_status().get('traceCapturedMonotonicMs',0)) if TASK=='TRANSPORT-024' or FENCED_TRACE else int(snap().get('health_capturedMonotonicMs',0))
   assert before_seek_monotonic>0,'Missing current seek observation fence'
   start=time.monotonic()
   if mode=='transcoded_push':
    result=m.dev_server_seek_time(target,timeout_s=40,max_attempts=1)
    assert result.get('passed'),result
    row['samples'].append({'targetMs':target,'afterMonotonicMs':before_seek_monotonic,'observedMs':round((time.monotonic()-start)*1000),'result':result})
   else:
    ack=core._request('media.seek',context=context,target_ms=target)
    samples=[]
    def recovered(s):
     samples.append({'elapsedMs':round((time.monotonic()-start)*1000),'state':s})
     return s.get('health_isPlaying') and s.get('health_firstVideoFrameRendered') and not s.get('health_seekPending') and abs(s.get('mediaTimeMs',0)-target)<5000
    s=wait(recovered,45)
    row['samples'].append({'targetMs':target,'afterMonotonicMs':before_seek_monotonic,'observedMs':round((time.monotonic()-start)*1000),'samples':samples})
   print(json.dumps({'mode':mode,'startupMs':row['firstObservedAvMs'],'targetMs':target,'seekMs':row['samples'][-1]['observedMs']}),flush=True)
   if TASK in ('TRANSPORT-005','TRANSPORT-017','TRANSPORT-021','TRANSPORT-022') and mode=='transcoded_push':row['samples'][-1]['gpuProducer']=gpu_producer()
   capture_target=targets[1] if GROWING_JOB and len(targets)>1 else (45000 if os.environ.get('LATENCY_FIXTURE')=='caption90' else 145000 if mode=='hls' and os.environ.get('LATENCY_RAPID')=='1' else 135000)
   if target==capture_target and capture_requested and os.environ.get('LATENCY_LOCAL')!='1':
    m.dev_ensure_fullscreen_playback(timeout_s=8)
    marker=out/('live-stage-'+os.environ.get('LATENCY_LABEL','candidate')+'.json')
    marker.write_text(json.dumps(dict(scopeVerified=True,device=e.device_serial(),server=SERVER,clientId=e.device()['client_id'],uiContext=context,mode=mode,expiresAtMs=int(time.time()*1000)+35000)))
    print('READY '+str(marker),flush=True)
    if TASK=='TRANSPORT-005':
     row['statsModes']=[]
     for display in ('graphs','info','compact'):
      shown=a.set_active_player_overlay(mode=display)
      time.sleep(4)
      picture=out/(stamp+'-'+os.environ.get('LATENCY_LABEL','candidate')+'-'+display+'.png')
      a.screenshot(picture)
      row['statsModes'].append({'mode':display,'result':shown,'picture':str(picture),'state':snap()})
     a.set_active_player_overlay(mode='off')
     time.sleep(16)
    else:time.sleep(8 if mode=='transcoded_push' and os.environ.get('LATENCY_FIXTURE')=='caption90' and os.environ.get('LATENCY_PUSH_EOF_RACE')!='1' else 30)
    a.screenshot(out/(stamp+'-'+mode+'-post-seek.png'))
    if TASK=='TRANSPORT-009' and os.environ.get('LATENCY_FIXTURE')=='caption90':
     if ownedDirect:
      row['ownedTapEndedBeforeBackwardSeek']=wait(lambda value:value.get('fixedCaptionSideChannelState')=='owned_session_ended' and value.get('health_isPlaying'),15)
      print('OBSERVED owned caption EOF without legacy reservation; buffered picture continues '+mode,flush=True)
     else:
      row['legacyTapTail']=snap()
   time.sleep(3)
  if mode=='hls' and os.environ.get('LATENCY_LOCAL')=='1':
   row['bufferedForward']=[]
   for i in range(3):
    s=wait(lambda s:s.get('health_isPlaying') and int(s.get('health_bufferedPositionMs',0))-int(s.get('health_playerPositionMs',0))>=8000,40)
    target=int(s['mediaTimeMs'])+2000;start=time.monotonic()
    sample=dict(targetMs=target,beforeMonotonicMs=int(s['health_capturedMonotonicMs']))
    row['bufferedForward'].append(sample)
    core._request('media.seek',context=context,target_ms=target)
    time.sleep(.2)
    # A slow API/debug round trip can observe already-advancing playback past
    # the landing window. This is only liveness; the exact new frame is proven
    # from the action/callback trace below, never from this tolerance alone.
    s=wait(lambda s:s.get('health_isPlaying') and s.get('health_firstVideoFrameRendered') and target-2500<=int(s.get('mediaTimeMs',0))<=target+int((time.monotonic()-start)*1000)+2500,15)
    sample.update(observedMs=round((time.monotonic()-start)*1000),state=s)
    print(json.dumps(dict(mode=mode,bufferedForward=target,observedMs=row['bufferedForward'][-1]['observedMs'])),flush=True)
    time.sleep(1)
   evidence=a.export_playback_trace(out/(stamp+'-'+str(len(r['rows']))+'-buffered-'+os.environ.get('LATENCY_LABEL','candidate')+'-trace.jsonl'))
   events=[json.loads(line) for line in evidence.read_text().splitlines() if line.strip()]
   for sample in row['bufferedForward']:
    sample['frameWitness']=buffered_seek_witness(events,sample['targetMs'],sample['beforeMonotonicMs'])
   row['bufferedFrameEvidence']=str(evidence)
   if capture_requested:
    m.dev_ensure_fullscreen_playback(timeout_s=8)
    marker=out/('live-stage-'+os.environ.get('LATENCY_LABEL','candidate')+'.json')
    marker.write_text(json.dumps(dict(scopeVerified=True,device=e.device_serial(),server=SERVER,clientId=e.device()['client_id'],uiContext=context,mode='hls-buffered-forward',expiresAtMs=int(time.time()*1000)+35000)))
    print('READY '+str(marker),flush=True);time.sleep(30)
    a.screenshot(out/(stamp+'-hls-post-buffered-seek.png'))
  row['pause']=core.media_control(context,'pause');wait(lambda s:not s.get('health_isPlaying'),10)
  if ownedDirect:
   paused=snap();target=int(paused.get('mediaTimeMs',0))+3000
   row['pausedSeek']=core._request('media.seek',context=context,target_ms=target)
   time.sleep(1);assert not snap().get('health_isPlaying'),'Paused seek unexpectedly played'
  row['play']=core.media_control(context,'play');wait(lambda s:s.get('health_isPlaying') and s.get('health_firstVideoFrameRendered'),15)
  row['final']=snap()
  if os.environ.get('LATENCY_PUSH_TERMINAL_RESTART')=='1':
   assert TASK in ('TRANSPORT-009','TRANSPORT-017','TRANSPORT-021','TRANSPORT-022') and mode=='transcoded_push' and os.environ.get('LATENCY_FIXTURE')=='caption90'
   terminal=wait(lambda state:state.get('health_playbackState')==4,75)
   # A completed STV file is restarted with a new public Watch, not by
   # replaying a Seek against its retired VideoFrame or guessing a clock.
   # Watch of the same still-loaded file is a stock no-op, even at EOS.
   row['terminalClose']=core.media_control(context,'stop')
   assert core.current_media_file_id(context) is None,'Completed file did not close'
   core.clear_watched(media['mediaFileId'])
   row['terminalWatch']=core._request('media.watch',context=context,media_id=media['mediaFileId'],wait_ms=0)
   fresh=wait(lambda state:core.current_media_file_id(context)==media['mediaFileId'] and state.get('health_isPlaying') and state.get('health_firstVideoFrameRendered'),40)
   clock=m._server_file_relative_time(core.ui_state(context),media['mediaFileId'])
   assert 0<=clock<15000,'New stock-owned Watch did not restart the completed fixture'
   core.media_control(context,'pause');wait(lambda state:not state.get('health_isPlaying'),10)
   core.media_control(context,'play');resumed=wait(lambda state:state.get('health_isPlaying'),15)
   row['terminalRestart']={'verified':True,'terminal':terminal,'newWatch':fresh,'publicStockFileClockMs':clock,'resumed':resumed,'seekReplayed':False}
   print('OBSERVED terminal EOF/new public Watch/pause/resume; no replayed Seek',flush=True)
  if os.environ.get('LATENCY_EOF')=='1':
   assert TASK in ('TRANSPORT-007','TRANSPORT-009','TRANSPORT-031','TRANSPORT-039','TRANSPORT-040','TRANSPORT-044') and (ownedDirect or (GPUAMDWSL or GPUAMDLINUX) and mode=='transcoded_push' and os.environ.get('LATENCY_PUSH_EOF')=='1')
   duration=int(core.ui_state(context).get('durationMs',0));assert duration>10000
   eof_fence=int(a.playback_trace_status()['traceCapturedMonotonicMs']) if GPUINTEL or GPUAMD or GPUAMDWSL or GPUAMDLINUX else 0
   row['eofSeek']=core._request('media.seek',context=context,target_ms=duration-6000)
   tail=wait(lambda state:state.get('health_isPlaying') and state.get('health_firstVideoFrameRendered'),25)
   ended=wait(lambda state:state.get('health_playbackState')==4 or (GPUINTEL or GPUAMD or GPUAMDWSL or GPUAMDLINUX) and terminal_pause_candidate(state),30)
   time.sleep(2);held=snap();assert not held.get('health_isPlaying'),'EOF replayed'
   if ended.get('health_playbackState')==4:
    assert held.get('health_playbackState')==4,'Decoder EOF did not remain ended'
    terminal={'kind':'decoder_ended','decoderEnded':True}
   else:
    assert (GPUINTEL or GPUAMD or GPUAMDWSL or GPUAMDLINUX) and terminal_pause_candidate(held) and abs(held['health_playerPositionMs']-ended['health_playerPositionMs'])<=100,'Stock terminal pause did not hold'
    stock=core.ui_state(context);file_ms=m._server_file_relative_time(stock,media['mediaFileId'])
    trace=a.export_playback_trace(out/(stamp+'-'+mode+'-terminal-pause-trace.jsonl'))
    events=events_after_checkpoint([json.loads(line) for line in Path(trace).read_text().splitlines() if line.strip()],row['traceAppendCheckpoint'])
    terminal=stock_terminal_pause_witness(held,file_ms,duration,events,eof_fence)
    terminal.update(publicStockState=stock,trace=str(trace))
   row['eof']={'durationMs':duration,'tail':tail,'ended':ended,'held':held,'terminal':terminal}
   print('OBSERVED terminal '+terminal['kind']+'; no replay or synthetic decoder EOS',flush=True)
   if GPUINTEL:
    picture=out/(stamp+'-'+mode+'-decoder-eof.png');a.screenshot(picture);row['eof']['screenshot']=str(picture)
  if os.environ.get('LATENCY_AUDIO')=='1' or NATIVE_AUDIO:
   assert row['final'].get('mimDirectSourceAudioSelected')==2 and not row['final'].get('mimDirectSourceAudioPending'),'Seek/paused seek lost selected source audio'
   if NATIVE_AUDIO:
    marker=out/(stamp+'-'+os.environ.get('LATENCY_LABEL','native-audio')+'-'+mode+'-es440-stage.json')
    marker.write_text(json.dumps(dict(scopeVerified=True,device=a.serial,server=SERVER,clientId=e.device()['client_id'],uiContext=context,mode=mode,expectedHz=440,expiresAtMs=int(time.time()*1000)+30000)))
    row['secondToneAfterSeeksCaptureStage']=str(marker);print('READY '+str(marker),flush=True);time.sleep(24)
  if REMOTE:
   safe=row['remote']['safeSeekRateKbps']
   assert 0<int(row['final'].get('mimDirectVideoTargetKbps',0))<=safe,'Seek raised a pressure-reduced bitrate'
   if TASK=='TRANSPORT-029' and REMOTE=='2000':assert int(row['final'].get('mimDirectVideoTargetKbps',0))==safe,'Healthy confirmed rate reverted to startup seed on seek'
   if GPUAMDLINUX and row['remote']['inPlace']:
    row['remote']['nativeEncoderBeforeRecovery']=gpu_producer()['encoderProcessIdentity']
   print('OBSERVED remote seek retained safe rate; restore capacity',flush=True)
   row['remote']['recovery']=[];deadline=time.monotonic()+100
   while True:
    state=snap();row['remote']['recovery'].append(state)
    if state.get('health_isPlaying') and safe<int(state.get('mimDirectVideoTargetKbps',0))<=4000:break
    assert time.monotonic()<deadline,'No acknowledged buffer-driven recovery after capacity restoration'
    time.sleep(2)
   row['final']=state
   if GPUAMDLINUX and row['remote']['inPlace']:
    row['remote']['nativeEncoderAfterRecovery']=gpu_producer()['encoderProcessIdentity']
    assert row['remote']['nativeEncoderAfterRecovery']==row['remote']['nativeEncoderBeforeRecovery'],'Native recovery replaced its encoder'
  if os.environ.get('LATENCY_RUNTIME')=='1' and os.environ.get('LATENCY_SITE_OFF')!='1' and not REMOTE and not PUSH_REMOTE and os.environ.get('LATENCY_SKIP_OVERRIDES')!='1':
   def controllers():
    return json.loads(core._request('plugin.adaptive_test',plugin_id=PROVIDER_ID,operation='status')['sessions'])
   deadline=time.monotonic()+35
   while True:
    witness=re.search(r':controller=([0-9a-f]{32})',str(snap().get('mimDirectSessionState','')))
    observed_controllers=controllers()
    row.setdefault('controllerEligibilityObservations',[]).append(observed_controllers)
    row['controllerEligibilityObservations']=row['controllerEligibilityObservations'][-32:]
    live=[c for c in observed_controllers if (mode!='transcoded_push' or witness and c.get('sessionId')==witness.group(1)) and c.get('eligible') and c.get('inPlace') and c.get('reportAgeMs',99999)<10000]
    if len(live)==1:break
    assert time.monotonic()<deadline,'No unique eligible current in-place controller'
    time.sleep(2)
   row['adaptive']=[]
   producer=gpu_producer() if mode in ('http_ts','websocket_ts') or TASK in ('TRANSPORT-033','TRANSPORT-034','TRANSPORT-038','TRANSPORT-042','TRANSPORT-043','TRANSPORT-044','TRANSPORT-045') else None
   if TASK in ('TRANSPORT-033','TRANSPORT-034','TRANSPORT-038','TRANSPORT-042','TRANSPORT-043','TRANSPORT-044','TRANSPORT-045'):row['rateProducerBefore']=producer
   initial=int(live[0]['observedKbps'])
   lower=max(int(live[0]['minimumKbps']),initial*3//4//50*50)
   if TASK=='TRANSPORT-014':lower=int(live[0]['minimumKbps'])
   upper=min(initial,lower*5//4//50*50)
   assert lower<upper<=initial,'No two-way test range within configured limits'
   for index,target in enumerate((lower,upper)):
    if index:time.sleep(21)
    # Independent WSL PID/status diagnostics can outlive an eligible report.
    # Obtain a fresh exact-owner checkpoint immediately before one mutation;
    # never retry a refused or uncertain rate request.
    eligible_deadline=time.monotonic()+35
    while True:
     selected=next(c for c in controllers() if c['sessionId']==live[0]['sessionId'])
     if selected.get('eligible') and selected.get('inPlace') and selected.get('reportAgeMs',99999)<10000:break
     assert time.monotonic()<eligible_deadline,'Exact current controller not eligible for rate override'
     time.sleep(.25)
    core._request('plugin.adaptive_test',plugin_id=PROVIDER_ID,operation='override',
      session_id=selected['sessionId'],expected_revision=str(selected['revision']),target_kbps=str(target),lease_seconds='45',confirm=True)
    active_override=selected['sessionId']
    deadline=time.monotonic()+20;samples=[]
    row['adaptive'].append({'targetKbps':target,'samples':samples})
    while True:
     value=next(c for c in controllers() if c['sessionId']==selected['sessionId'])
     current=snap();samples.append({'controller':value,'playback':current})
     if value.get('observedKbps')==target:break
     assert time.monotonic()<deadline,'Encoder bitrate reset/progress not confirmed'
     time.sleep(1)
    assert bool(current.get('health_pushMode'))==(mode=='transcoded_push')
    assert bool(current.get('mimHlsOwned'))==(mode=='hls')
    if producer is not None:
     after=gpu_producer()
     assert isinstance(producer.get('mimPid'),int) and after.get('mimPid')==producer['mimPid'],'In-place adjustment replaced the producer'
     if TASK in ('TRANSPORT-033','TRANSPORT-034','TRANSPORT-038','TRANSPORT-042','TRANSPORT-043','TRANSPORT-044','TRANSPORT-045'):
      assert after['encoderProcessIdentity']==producer['encoderProcessIdentity'],'In-place adjustment replaced the real encoder child'
      row['adaptive'][-1]['encoderProcessIdentity']=after['encoderProcessIdentity']
     if mode in ('http_ts','websocket_ts'):assert ':actual='+mode in current.get('mimDirectSessionState',''),'Requested transport was replaced'
    assert current.get('health_isPlaying') and current.get('health_videoRendered',0)>row['started'].get('health_videoRendered',0)
    # Keep an observed target stable for the independent progress/byte-window
    # collector, not merely for an encoder setting/ACK assertion.
    time.sleep(8)
    later=snap()
    elapsed=int(later.get('health_capturedMonotonicMs',0))-int(current.get('health_capturedMonotonicMs',0))
    body=int(later.get('health_dataSourceNetworkReadBytes',-1))-int(current.get('health_dataSourceNetworkReadBytes',-1))
    if mode in ('http_ts','websocket_ts'):
     assert elapsed>0 and body>0,'No actual native TS delivery after acknowledged rate'
     row['adaptive'][-1]['deliveryWindow']={'elapsedMs':elapsed,'bodyBytes':body,'muxedKbps':round(body*8/elapsed,1),'videoTargetKbps':target,'includesAudioAndMux':True}
    if TASK=='TRANSPORT-014' and index==0:
     row['pressureReducedSeek']=m.dev_server_seek_time(180000,timeout_s=40,max_attempts=1)
     assert row['pressureReducedSeek'].get('passed'),'Stock-owned pressure-reduced seek failed'
     row['retainedAfterSeek']=wait(lambda state:state.get('mimDirectVideoTargetKbps')==target and state.get('health_isPlaying'),25)
     row['gpuProducerAfterSeek']=gpu_producer()
     assert row['gpuProducerAfterSeek']['mimPid']!=row['gpuProducerAtStart']['mimPid'],'Seek did not exercise a new encoder epoch'
     print('OBSERVED Push seek retained reduced'+str(target)+'kbps rather than restarting at maximum',flush=True)
    value=next(c for c in controllers() if c['sessionId']==value['sessionId'])
    core._request('plugin.adaptive_test',plugin_id=PROVIDER_ID,operation='clear',session_id=value['sessionId'],expected_revision=str(value['revision']),confirm=True)
    active_override=None
   row['final']=snap()
  if mode=='hls' and os.environ.get('LATENCY_ADAPTIVE')=='1' and not REMOTE:
   # Without an explicit rate override, compare against the actual negotiated
   # startup seed; the shared controller can conservatively start below max.
   if os.environ.get('LATENCY_RUNTIME')!='1' and not HLS_SWITCH:
    expected=row['started'].get('mimDirectVideoTargetKbps')
    assert isinstance(expected,int) and expected>0,'Acknowledged startup rate required'
    assert row['final'].get('mimDirectVideoTargetKbps')==expected,'Seek warmup changed the acknowledged startup rate'
   if HLS_SWITCH:
    assert int(row['final'].get('mimDirectVideoTargetKbps',0))>=switching['raisedKbps'],'Seek discarded the acknowledged switching rate'
  if os.environ.get('LATENCY_AUDIO')=='1' or NATIVE_AUDIO:
   row['audioAfterAdaptation']=snap()
   assert row['audioAfterAdaptation'].get('mimDirectSourceAudioSelected')==2 and not row['audioAfterAdaptation'].get('mimDirectSourceAudioPending'),'Selected source audio changed after seek/rate control'
  if os.environ.get('LATENCY_SOURCE_SWITCH')=='1':
   assert not REMOTE and os.environ.get('LATENCY_EOF')!='1'
   replacement=core.resolve_exact_path(r'V:\OpenSageTV_Vibe_Tests\VibeCaptionTest-1080i-CEA608-90s-2s.ts' if NATIVE_WINDOWS else '/var/media/OpenSageTV_Vibe_Tests/VibeCaptionTest-1080i-CEA608-90s-2s.ts')
   assert replacement['mediaFileId']!=media['mediaFileId']
   core.clear_watched(replacement['mediaFileId'])
   row['sourceSwitchAck']=core._request('media.watch',context=context,media_id=replacement['mediaFileId'],wait_ms=0)
   wait(lambda state:core.current_media_file_id(context)==replacement['mediaFileId'] and state.get('health_isPlaying') and state.get('health_firstVideoFrameRendered') and 0<int(state.get('mediaTimeMs',0))<90000,45)
   before=snap();time.sleep(3);after=snap()
   assert int(after.get('mediaTimeMs',0))>=int(before.get('mediaTimeMs',0))+1500,'New source did not advance'
   row['sourceSwitch']={'before':before,'after':after,'ownedSourceVerified':True}
   if TASK=='AUDIO-009':assert after.get('mimDirectSourceAudioSelected')==1 and not after.get('mimDirectSourceAudioPending'),'New source inherited old explicit audio selection'
   if TASK=='TRANSPORT-014':
    row['newSourceSeed']=wait(lambda state:state.get('mimDirectVideoTargetKbps')==1000 and state.get('health_isPlaying'),25)
    print('OBSERVED Push new source reset conservative startup without inheriting old rate',flush=True)
  if os.environ.get('LATENCY_LIVE')=='7.1':
   assert TASK=='TRANSPORT-009' and mode in ('http_ts','websocket_ts') and os.environ.get('LATENCY_ADAPTIVE')!='1'
   guard=json.loads((out/'live-tuner-guard.json').read_text())
   assert guard['onlyConfiguredTuner']=='10703705-3' and guard['server']==STOCK_SERVER and 0<=round(time.time()*1000)-guard['timestampMs']<1800000
   row['liveTune']=core.tune_channel(context,'7.1')
   live=wait(lambda state:core.current_media_file_id(context)!=media['mediaFileId'] and state.get('health_isPlaying') and state.get('health_firstVideoFrameRendered') and ':actual='+mode in state.get('mimDirectSessionState',''),60)
   before=int(live.get('mediaTimeMs',0));time.sleep(10);later=snap()
   assert later.get('health_isPlaying') and int(later.get('mediaTimeMs',0))>=before+7000,'Growing live playback did not advance'
   row['live']={'before':live,'after':later,'tunerGuard':guard['onlyConfiguredTuner']}
   # The existing growing/caption-safe path can CPU-decode while QSV encodes;
   # do not transplant completed-file full-GPU qualification onto a live input.
   producer=gpu_producer(False);row['live']['producer']=producer
   assert producer.get('activeFile') is True,'Actual growing source required'
  if os.environ.get('LATENCY_HLS_OUTAGE')=='1':
   producer=gpu_producer();before=snap();row['deliveryOutage']={'before':before,'samples':[],'durationSeconds':40,'producerBefore':producer}
   print('READY start owned HLS outage',flush=True)
   for _ in range(20):
    time.sleep(2);row['deliveryOutage']['samples'].append(snap())
   during=snap();print('READY restore owned HLS delivery',flush=True)
   recovered=wait(lambda value:value.get('health_isPlaying') and value.get('mimHlsOwned') and value.get('health_videoRendered',0)>during.get('health_videoRendered',0)+75 and value.get('health_audioRendered',0)>during.get('health_audioRendered',0)+75,75)
   row['deliveryOutage']['recovered']=recovered
   row['deliveryOutage']['producerAfter']=gpu_producer()
   assert row['deliveryOutage']['producerAfter']['encoderProcessIdentity']==producer['encoderProcessIdentity'],'Delivery fault replaced the encoder'
   target=int(recovered.get('mediaTimeMs',0))+5000
   row['deliveryOutage']['seek']=core._request('media.seek',context=context,target_ms=target)
   row['deliveryOutage']['afterSeek']=wait(lambda value:value.get('health_isPlaying') and value.get('mimHlsOwned') and abs(value.get('mediaTimeMs',0)-target)<10000,40)
   print('OBSERVED real HLS media outage recovered decoded A/V and stock seek',flush=True)
  if os.environ.get('LATENCY_NVENC_EXTENDED')=='1':
   assert TASK=='TRANSPORT-034' and GPU225 and os.environ.get('LATENCY_RUNTIME')=='1'
   producer=gpu_producer();before=snap()
   deadline=time.monotonic()+45
   while True:
    available=json.loads(core._request('plugin.adaptive_test',plugin_id='SageTVFFmpegPluginLinux',operation='status')['sessions'])
    selected=[v for v in available if v.get('eligible') and v.get('inPlace') and v.get('reportAgeMs',99999)<10000]
    if len(selected)==1:break
    assert not selected and time.monotonic()<deadline,'Exact isolated Android controller before companion'
    time.sleep(2)
   stage=out/(stamp+'-'+mode+'-companion-stage.json')
   stage.write_text(json.dumps({'task':TASK,'server':SERVER,'serial':a.serial,'context':context,'mode':mode,'encoderIdentity':producer['encoderProcessIdentity'],'controllerId':selected[0]['sessionId'],'expiresAtMs':int(time.time()*1000)+900000}))
   child=subprocess.run(['/opt/opensagetv-vibe/web-python/bin/python','/workspace/web-client-plugin/tests/installed-nvenc-extended.py','--run-ubuntu225','--android-stage',str(stage),'--concurrent-only'],text=True,timeout=750)
   assert child.returncode==0,'Companion gate failed; retain its independent report'
   after=wait(lambda value:value.get('health_isPlaying') and value.get('health_videoRendered',0)>before.get('health_videoRendered',0)+100 and value.get('health_audioRendered',0)>before.get('health_audioRendered',0)+100,25)
   row['concurrentCompanion']={'before':before,'after':after,'sameEncoder':gpu_producer()['encoderProcessIdentity']==producer['encoderProcessIdentity']}
   assert row['concurrentCompanion']['sameEncoder'],'Other client operations replaced Android encoder'
   print('OBSERVED concurrent browser rates/seeks with unchanged Android encoder/A-V '+mode,flush=True)
  if os.environ.get('LATENCY_GROWING_CONTINUATION')=='1':
   assert GROWING_JOB and (GPUAMDWSL or GPUAMDLINUX or GPUNV172 or GPUNV172WSL),'Exact commissioned growing continuation only'
   from transcoded_latency_evidence import growing_continuation_witness
   before_continuation=snap();deadline=time.monotonic()+45
   while True:
    current=snap();stock=core.ui_state(context)
    witness=growing_continuation_witness(GROWING_MEDIA,row['growingSeekWindow']['availableMs'],stock,before_continuation,current)
    if witness:break
    assert time.monotonic()<deadline,'No decoded A/V beyond observed growing write head'
    time.sleep(2)
   row['growingContinuation']=witness
   print('OBSERVED new decoded A/V beyond previous write head '+mode,flush=True)
   if os.environ.get('LATENCY_GROWING_BYTE_SEEK')=='1':
    assert GPUAMDLINUX or GPUNV172 or GPUNV172WSL,'Exact MIM40 growing byte-window qualification only'
    producer=gpu_producer();args=shlex.split(producer['encoderCommand']);ip=args.index('-i')
    assert producer['mimVersion']=='0.4.40' and producer['activeFile'] is True
    assert '-ss' not in args[:ip] and '-skip_initial_bytes' in args[:ip],'Do not accept a silently failing follow/input seek'
    offset=int(args[args.index('-skip_initial_bytes')+1]);assert offset>0 and offset%188==0
    trims=[float(args[i+1]) for i,v in enumerate(args) if v=='-ss'];assert len(trims)==2 and trims[0]==trims[1] and 0<=trims[0]<=8,'Primary and caption paths must trim the same bounded preroll'
    row['growingByteSeek']={'producer':producer,'byteOffset':offset,'primaryAndCaptionPrerollSeconds':trims,'verifiedTargetMs':row['samples'][-1]['targetMs']}
    print('OBSERVED growing source byte window and matching primary/caption preroll '+mode,flush=True)
  if GROWING_JOB and mode=='transcoded_push':
   captions=wait(lambda value:value.get('fixedCaptionAttached') is True and value.get('fixedCaptionReceivedPackets',0)>0 and value.get('legacyCaptionWireEventCount',0)>0,20)
   row['growingCaptionWitness']={key:captions.get(key) for key in ('fixedCaptionAttached','fixedCaptionReceivedPackets','legacyCaptionWireEventCount','legacyCaptionWireBytes','legacyCaptionCallbackCount')}
  row['trace']=str(a.export_playback_trace(out/(stamp+'-'+mode+'-'+str(len(r['rows']))+'-'+os.environ.get('LATENCY_LABEL','baseline')+'-trace.jsonl')))
  if FILTER_MATRIX and ownedDirect:
   row['filterProcessAfterSeeks']=filter_process_witness()
  if FENCED_TRACE and (ownedDirect or NATIVE_WINDOWS or GPUAMDWSL or GPUAMDLINUX or GPUNV172WSL):
   events=[json.loads(line) for line in Path(row['trace']).read_text().splitlines() if line.strip()]
   events=events_after_checkpoint(events,row['traceAppendCheckpoint'])
   for sample in row['samples']:
    fence=sample['afterMonotonicMs']
    sample['framePhases']=optional_seek_frame_phases(events,fence,sample['targetMs'])
  core.set_closed_caption_state(context,original_cc);original_cc=None
  a.exit_session();time.sleep(1)
 r['passed']=True
except (Exception,KeyboardInterrupt) as error:
 r['failure']={'type':type(error).__name__,'message':str(error)}
 raise
finally:
 try:
  if active_override is not None:
   def clear_override():
    live=json.loads(core._request('plugin.adaptive_test',plugin_id=PROVIDER_ID,operation='status')['sessions'])
    selected=next((v for v in live if v['sessionId']==active_override),None)
    if selected is not None:return core._request('plugin.adaptive_test',plugin_id=PROVIDER_ID,operation='clear',session_id=active_override,expected_revision=str(selected['revision']),confirm=True)
   restore_step('overrideRestore',clear_override)
  if not r['passed']:
   try:r['failureTrace']=str(a.export_playback_trace(out/(stamp+'-'+os.environ.get('LATENCY_LABEL','candidate')+'-failure-trace.jsonl')))
   except Exception as error:r['failureTraceUnavailable']=type(error).__name__
  if original_cc is not None and context:restore_step('captionRestore',lambda:core.set_closed_caption_state(context,original_cc))
  if owns_connection:restore_step('exit',lambda:a.exit_session() if snap().get('connected') else {'alreadyDisconnected':True})
  if checkpoint:
   restore_step('restore',a.restore_settings)
   def verify_user_preferences():
    restored=user_preferences();r['userPreferencesAfter']=preference_signature(restored)
    changed=[k for k in sorted(set(original_user_preferences)|set(restored)) if original_user_preferences.get(k)!=restored.get(k)]
    assert not changed,changed
    return {'matched':True,'count':len(restored),'excludedRuntimeStatus':'client_diagnostics_web/status'}
   restore_step('userPreferenceVerification',verify_user_preferences)
  if original_rate is not None:
   def restore_site():
    current=core._request('plugin.config_get',plugin_id=PROVIDER_ID,setting='stdinctrl.runtime_bitrate_control')['value']
    if current!=original_rate:return core._request('plugin.config_set',plugin_id=PROVIDER_ID,setting='stdinctrl.runtime_bitrate_control',expected=current,value=original_rate,confirm=True)
    return {'unchanged':True,'value':current}
   restore_step('runtimeSiteRestore',restore_site)
  if lease:restore_step('powerRestore',lambda:awake.end(e.device_serial(),awake.state_path(e.device_serial()),scope=TASK))
 finally:
  a.close()
  try:
   with urlopen('http://'+SERVER+':31910/v1/capabilities',timeout=10 if VAAPI_RUNTIME else 4) as response:r['finalProviderSessions']=json.load(response)['mimDirect']['activeSessions']
   if core is not None:
    end=time.monotonic()+90
    observer=CoreMcpApiClient(core.base_url,core.token,timeout_s=3)
    while True:
     try:r['finalActivity']=observer._request('server.activity')
     except (CoreMcpApiError,TimeoutError) as error:
      if not isinstance(error,TimeoutError) and 'timed out' not in str(error) or time.monotonic()>=end:raise
      r.setdefault('cleanupReadTimeouts',[]).append(type(error).__name__)
      time.sleep(1);continue
     if test_consumer_idle(r['finalActivity']):break
     if r['finalActivity'].get('recordingCount')!=(1 if GROWING_JOB else 0) or r['finalActivity'].get('connectedClientCount')!=0 or time.monotonic()>=end:break
     time.sleep(1)
    if not test_consumer_idle(r['finalActivity']):
     r['passed']=False;r['cleanupObservationError']='Independent final idle was not observed'
  except Exception as error:r['cleanupObservationError']=type(error).__name__;r['passed']=False
  (out/(stamp+'-'+os.environ.get('LATENCY_LABEL','baseline')+'.json')).write_text(json.dumps(r,indent=2))
print(json.dumps({'passed':r['passed'],'file':str(out/(stamp+'-'+os.environ.get('LATENCY_LABEL','baseline')+'.json'))}))
if not r['passed']:raise SystemExit('Gate/restoration failed; inspect the retained report')
