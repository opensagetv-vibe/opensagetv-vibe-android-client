"""SETTINGS-006 exact idle Non-Pro UI/upgrade gate; no server controls.

Uses the existing Android debug controls, SDK identity and private settings
checkpoint. No raw preferences or pairing data are written to the report.
"""
import argparse,hashlib,json,os,re,sys,time,uuid
from pathlib import Path
import xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'mcp/src'))
from sagetv_dev_mcp.adb import AdbClient
from sagetv_dev_mcp.config import load_test_environment
import android_test_keep_awake as awake
p=argparse.ArgumentParser();p.add_argument('--install',action='store_true')
p.add_argument('--task-id',choices=('SETTINGS-006','TRANSPORT-030'),default='SETTINGS-006');a=p.parse_args()
build=int(re.search(r'appVersionCode\s*=\s*(\d+)',(ROOT/'config/dev-root-build.gradle.canonical').read_text()).group(1))
os.environ.setdefault('SAGETV_MCP_CONFIG',str(ROOT/'../../workspace/opensagetv-vibe-android-client/persistent/config/firetv.toml'))
env=load_test_environment();serial=env.device_serial()
if not serial or serial!=env.device_serial('non_pro'):raise SystemExit('Exact commissioned Non-Pro required')
out=(ROOT.parent.parent / 'workspace/opensagetv-vibe-android-client/tmp/active')/a.task_id;out.mkdir(parents=True,exist_ok=True)
stamp=time.strftime('%Y%m%dT%H%M%SZ',time.gmtime());package='opensagetv.vibe.miniclient.debug'
adb=AdbClient(serial,package);saved=False;lease=False;passed=False;rows=[];cleanup={};failure=None
def values():
    return {n.get('name'):(n.tag,n.get('value'),n.text or '') for n in ET.fromstring(adb.shell('run-as '+package+' cat shared_prefs/'+package+'_preferences.xml'))}
def tree():
    name='/data/local/tmp/vibe-buffer-'+uuid.uuid4().hex+'.xml'
    try:
        adb.shell('uiautomator dump '+name,timeout=30)
        raw=adb.shell('cat '+name);return ET.fromstring(raw[raw.index('<hierarchy'):raw.rindex('</hierarchy>')+12])
    finally:adb.shell('rm -f '+name,check=False)
def find(label):
    for direction in (1,-1):
        previous=None
        for _ in range(14):
            current=tree()
            for n in current.iter('node'):
                if n.get('text','').lstrip('\u25bc\u25b6 ').casefold()==label.casefold():return n
            signature=ET.tostring(current)
            if signature==previous:break
            previous=signature
            scroll=next((n for n in current.iter('node') if n.get('scrollable')=='true'),None)
            if scroll is None:break
            x,y,x2,y2=map(int,re.findall(r'\d+',scroll.get('bounds')))
            high=y+(y2-y)//4;low=y2-(y2-y)//4
            adb.shell(f'input swipe {(x+x2)//2} {low if direction==1 else high} {(x+x2)//2} {high if direction==1 else low} 350')
    raise RuntimeError('Visible menu target unavailable: '+label)
def tap(label):
    x,y,x2,y2=map(int,re.findall(r'\d+',find(label).get('bounds')))
    adb.shell(f'input tap {(x+x2)//2} {(y+y2)//2}');time.sleep(.25)
def choose(title,label):tap(title);tap(label)
def expand(title):
    current=find(title)
    if current.get('text','').startswith('\u25b6'):tap(title)
def record(name):rows.append({'gate':name,'passed':True});print('PASS '+name,flush=True)
try:
    adb.connect()
    if adb.shell('getprop ro.product.model').strip()!='AFTMM':raise RuntimeError('Wrong model')
    state=adb.player_state_snapshot()
    if state.get('playerActive') is not False:raise RuntimeError('Non-Pro must be independently playback-idle')
    original=values();saved=bool(adb.checkpoint_settings().get('captured'))
    if not saved:raise RuntimeError('Private checkpoint refused')
    lease=bool(awake.begin(serial,out/(stamp+'-awake.json'),'automated').get('active'))
    apk=ROOT/'../../workspace/opensagetv-vibe-android-client/tmp/gradle-build/dev/android-tv/outputs/apk/debug/android-tv-debug.apk'
    digest=hashlib.sha256(apk.read_bytes()).hexdigest()
    if a.install:
        result=adb.install_dev_apk(apk)
        if 'Success' not in result:raise RuntimeError('Install did not report Success')
    if adb.shell('dumpsys package '+package).find('versionCode='+str(build))<0:raise RuntimeError('Candidate not installed')
    after=values()
    if any(after.get(k)!=v for k,v in original.items() if not k.startswith('client_diagnostics_web/')):raise RuntimeError('Upgrade changed existing preference values')
    record('idle-nonpro-upgrade-preserves-existing-settings')
    if not adb.dev_control('main_settings_ui').get('launched'):raise RuntimeError('Settings route refused')
    expand('Transport Settings')
    for label in ['Buffer Profile','Startup Segments (HLS)','Buffer Target']:find(label)
    tap('Buffer Target')
    for label in ['30 seconds (Default)','50 seconds','60 seconds','90 seconds','180 seconds','300 seconds','600 seconds']:find(label)
    tap('60 seconds')
    if values().get('playback_buffer_target_seconds')!=('string',None,'60'):raise RuntimeError('Target not saved as validated string')
    choose('Buffer Profile','Resilient')
    if values().get('playback_buffer_preset')!=('string',None,'resilient'):raise RuntimeError('Existing profile key not retained')
    record('shared-target-choices-and-existing-profile-key')
    arrays={n.get('name'):[c.text for c in n] for path in (ROOT/'source/dev/android-shared/src/main/res/values').glob('*.xml') for n in ET.parse(path).getroot() if n.tag=='string-array'}
    fixed=arrays['entries_list_streaming_mode_preference'][arrays['entryvalues_list_streaming_mode_preference'].index('fixed')]
    choose('Transport Method',fixed);tap('Fixed Playback Settings')
    choose('Processing Method','Transcode Low Latency (HLS)')
    choose('Transcode Delivery',arrays['entries_mim_direct_delivery'][arrays['values_mim_direct_delivery'].index('hls')])
    adb.shell('input keyevent 4');expand('Transport Settings')
    choose('Startup Segments (HLS)','3 segments')
    if values().get('playback_startup_segments')!=('string',None,'3'):raise RuntimeError('Startup count did not use the shared saved key')
    record('startup-count-enabled-for-hls-and-saved-without-playback')
    adb.force_stop()
    if not adb.dev_control('main_settings_ui').get('launched'):raise RuntimeError('Settings reopen refused')
    expand('Transport Settings');tap('Buffer Target')
    selected=find('60 seconds')
    if selected.get('checked')!='true':raise RuntimeError('Saved target not selected after restart')
    adb.shell('input keyevent 4');choose('Buffer Target','30 seconds (Default)')
    record('saved-target-survives-process-restart-and-explicit30-selection')
    passed=True
except Exception as error:failure=str(error);print(type(error).__name__+': '+str(error),flush=True)
finally:
    try:
        if saved:
            cleanup['restored']=bool(adb.restore_settings().get('restored'));adb.force_stop()
            final=values();cleanup['originalValuesPreserved']=all(final.get(k)==v for k,v in original.items() if not k.startswith('client_diagnostics_web/'))
        if lease:cleanup['powerRestored']=bool(awake.end(serial,out/(stamp+'-awake.json'),'automated').get('restored'))
    except Exception as error:cleanup['error']=type(error).__name__
    adb.close()
    passed=bool(passed and cleanup.get('restored') and cleanup.get('originalValuesPreserved') and cleanup.get('powerRestored') and 'error' not in cleanup)
    report={'passed':passed,'device':'Non-Pro25/AFTMM','build':build,'apkSha256':locals().get('digest'),'serverControls':False,'rows':rows,'error':failure,'cleanup':cleanup}
    (out/(stamp+'-device.json')).write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report),flush=True)
raise SystemExit(0 if passed else 1)
