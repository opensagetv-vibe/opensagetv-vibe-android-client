"""TRANSPORT-027: one actor, stock APIs, current callback evidence, no Pro.

PATH_LATENCY_MODES=push,pull,fixed,copy,direct,hls; PATH_LATENCY_PLAYER=media3
or exoplayer/gsyplayer, PATH_LATENCY_GSY=media3/legacy_exo. Optional test-only
PATH_LATENCY_PULL_START_MS changes the existing debug tuning, never defaults.
"""
import hashlib
import json
import os
from pathlib import Path
import re
import signal
import subprocess
import sys
import time
import uuid
import xml.etree.ElementTree as ET
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'mcp/src'))
import sagetv_dev_mcp.server as m
from sagetv_dev_mcp.config import load_test_environment, default_smb_mappings, default_smb_value
from sagetv_dev_mcp.core_mcp_api import CoreMcpApiClient,CoreMcpApiError
import android_test_keep_awake as awake
from android_test_network_proxy import capture_proxy
from transcoded_latency_evidence import path_frame_phases,events_after_checkpoint,qualified_other_target

def cancel(signum, frame):
    raise KeyboardInterrupt('Cancelled owned gate; restoring settings')
signal.signal(signal.SIGTERM, cancel)

e = load_test_environment()
a = m.adb
assert e.device()['alias'] == 'firetv-non-pro' and a.serial == '192.168.10.25:5555'
label = os.environ.get('PATH_LATENCY_LABEL', 'baseline')
assert re.fullmatch(r'[a-zA-Z0-9_-]+', label)
task = os.environ.get('PATH_LATENCY_TASK', 'TRANSPORT-027')
assert task in ('TRANSPORT-027', 'SETTINGS-006', 'TRANSPORT-032', 'TRANSPORT-037', 'TRANSPORT-038', 'TRANSPORT-039', 'TRANSPORT-040', 'TRANSPORT-044')
release_with_recording = os.environ.get('PATH_LATENCY_RELEASE_WITH_RECORDING') == '1'
SERVER=e.server_address()
AMD_WSL=task=='TRANSPORT-040' and SERVER=='192.168.10.176' and os.environ.get('SAGETV_TEST_SERVER_ALIAS')=='windows_amd_wsl'
AMD_LINUX=task=='TRANSPORT-044' and SERVER=='192.168.10.225' and os.environ.get('SAGETV_TEST_SERVER_ALIAS')=='ubuntu_amd'
NO_PROVIDER=os.environ.get('PATH_LATENCY_NO_PROVIDER')=='1'
FORCED_RESOLUTION=os.environ.get('PATH_LATENCY_FORCE_RESOLUTION','')
assert not FORCED_RESOLUTION or AMD_WSL and FORCED_RESOLUTION=='D1' and not NO_PROVIDER and all(v in ('fixed','direct','hls') for v in os.environ.get('PATH_LATENCY_MODES','').split(',')),'Forced size requires exact affected WSL resize scope'
assert not NO_PROVIDER or (task=='TRANSPORT-039' and SERVER=='192.168.10.185' or task=='TRANSPORT-040' and SERVER=='192.168.10.176') and all(v in ('push','pull','copy') for v in os.environ.get('PATH_LATENCY_MODES','').split(',')), 'Absent-provider gate requires exact commissioned native non-transcoding scope'
assert qualified_other_target(SERVER,task,os.environ.get('PATH_LATENCY_MODES','')),'Only scoped stock Fixed NVIDIA-host qualification; older tools retain232'
if task=='TRANSPORT-038':
    assert os.environ.get('SAGETV_TEST_SERVER_ALIAS')=='windows_wsl','Explicit WSL identity, not same-address native Windows'
if task=='TRANSPORT-037':
    assert os.environ.get('SAGETV_TEST_SERVER_ALIAS')=='windows_rtx','Explicit native identity, not same-address WSL'
if task=='TRANSPORT-039':
    assert os.environ.get('SAGETV_TEST_SERVER_ALIAS')=='windows_fixed','Explicit stock native Intel185 identity required'
if task=='TRANSPORT-040':
    assert os.environ.get('SAGETV_TEST_SERVER_ALIAS') in ('windows_amd','windows_amd_wsl'),'Explicit native or WSL RX5500 identity required'
if task=='TRANSPORT-044':assert AMD_LINUX,'Exact native225/ubuntu_amd profile required'
isolated_native=task in ('TRANSPORT-037','TRANSPORT-038','TRANSPORT-039','TRANSPORT-040','TRANSPORT-044')
fenced_trace=task in ('TRANSPORT-027','TRANSPORT-032','TRANSPORT-037','TRANSPORT-038','TRANSPORT-039','TRANSPORT-040','TRANSPORT-044')
out = (ROOT.parent.parent / 'workspace/opensagetv-vibe-android-client/tmp/active') / task
out.mkdir(parents=True, exist_ok=True)
stamp = time.strftime('%Y%m%dT%H%M%SZ', time.gmtime())
report = {'passed': False, 'rows': [], 'label': label, 'serverChanges': NO_PROVIDER,
          'pluginLifecycleOnly': NO_PROVIDER, 'stockFilesChanged': False}
checkpoint = lease = owns = False
core = context = cc = None
plugin_disabled=False

def snapshot():
    return {k: v for k, v in a.player_state_snapshot().items() if k != 'raw'}

def wait(predicate, seconds=45):
    deadline = time.monotonic() + seconds
    while True:
        s = snapshot()
        if predicate(s):
            return s
        if time.monotonic() >= deadline:
            report['failedState'] = s
            raise RuntimeError('Bounded state observation failed')
        time.sleep(.2)

def preferences():
    xml = a.shell('run-as opensagetv.vibe.miniclient.debug cat shared_prefs/opensagetv.vibe.miniclient.debug_preferences.xml')
    root = ET.fromstring(xml)
    values = {v.attrib['name']: (v.tag, v.attrib.get('value', v.text or ''),
              tuple(sorted(c.text or '' for c in v))) for v in root
              if v.attrib['name'] != 'client_diagnostics_web/status'}
    return hashlib.sha256(json.dumps(values, sort_keys=True).encode()).hexdigest()

def clean(name, action):
    try:
        report[name] = action()
    except Exception as exc:
        report.setdefault('cleanupErrors', {})[name] = str(exc)[:300]
        report['passed'] = False

def provider_state():
    if NO_PROVIDER:
        assert plugin_disabled,'Exact public lifecycle witness required'
        if AMD_WSL:
            program="""import importlib.util,json,re
spec=importlib.util.spec_from_file_location('c','/workspace/web-client-plugin/scripts/commission-mobile.py')
c=importlib.util.module_from_spec(spec);spec.loader.exec_module(c);cfg=c.configuration('windows_amd_wsl')
assert cfg['address']=='192.168.10.176' and cfg['server_platform']=='linux-wsl2'
with c.ssh(cfg) as ssh:raw=c.remote(ssh,'docker exec sagetv226-wsl ss -H -ltn')
listeners=[line for line in raw.splitlines() if re.search(r':31910(?:\\s|$)',line)]
assert not listeners,'Disabled Linux provider still listens'
print(json.dumps({'providerDisabled':True,'linuxListenerCount':len(listeners)}))
"""
            return json.loads(subprocess.run(['/opt/opensagetv-vibe/web-python/bin/python','-c',program],capture_output=True,text=True,check=True,timeout=35).stdout)
        program="""import sys,json
from pathlib import Path
sys.path.insert(0,'/workspace/web-client-plugin/tests')
from windows_encoder_evidence import WindowsEncoderEvidence
with WindowsEncoderEvidence(Path('/workspace/web-client-plugin'),'0'*32,__NATIVE_ALIAS__) as observer:r=observer.provider_listener185()
assert r['listeners']==[],'Disabled provider still listens'
print(json.dumps(r))
"""
        program=program.replace('__NATIVE_ALIAS__',repr('windows_amd' if task=='TRANSPORT-040' else 'windows_fixed'))
        observed=json.loads(subprocess.run(['/opt/opensagetv-vibe/web-python/bin/python','-c',program],capture_output=True,text=True,check=True,timeout=35).stdout)
        return {'providerDisabled':True,'nativeListenerCount':len(observed['listeners'])}
    with urlopen('http://'+SERVER+':31910/v1/capabilities', timeout=4) as response:
        cap = json.load(response)
    return {k: cap.get(k) for k in ('listeners', 'activeSessions', 'reservationAvailable')}

def restore_provider():
    global plugin_disabled
    if plugin_disabled:
        restored=core._request('plugin.lifecycle',context=context,plugin_id='sagetvffmpegpluginlinux' if AMD_WSL else 'sagetvffmpegpluginwinx64',expected=False,enabled=True,confirm=True)
        assert restored.get('enabled') is True,'Provider lifecycle restoration not confirmed'
        plugin_disabled=False
        return restored
    return {'unchanged':True}


def stock_fixed_runtime():
    """Actual read-only launcher/process proof; never infer hardware from a host GPU."""
    assert task=='TRANSPORT-032' and SERVER=='192.168.10.225'
    program="""import importlib.util,json
spec=importlib.util.spec_from_file_location('c','/workspace/web-client-plugin/scripts/commission-mobile.py')
c=importlib.util.module_from_spec(spec);spec.loader.exec_module(c);cfg=c.configuration('ubuntu_gpu')
with c.ssh(cfg) as ssh:
 status=json.loads(c.remote(ssh,'docker exec sagetvopen-sagetv-server-java11-gpu /opt/sagetv/server/plugins/SageTVFFmpegPlugin/runtime/ffmpeg_MIM --mim-status'))
 processes=c.remote(ssh,'docker exec sagetvopen-sagetv-server-java11-gpu ps -eo pid,args')
 print(json.dumps(dict(jobs=status.get('activeJobs',[]),processes=[v.strip() for v in processes.splitlines() if 'ffmpeg' in v and ' -i ' in v])))
"""
    return json.loads(subprocess.run(['/opt/opensagetv-vibe/web-python/bin/python','-c',program],capture_output=True,text=True,check=True,timeout=25).stdout)


def configure_buffer_ui(mode):
    """Select acceptance inputs through the real UI, never raw preference writes."""
    assert a.dev_control('main_settings_ui').get('launched')
    def find(label):
        for direction in (1, -1):
            previous = None
            for _ in range(14):
                remote = '/data/local/tmp/vibe-buffer-media-' + uuid.uuid4().hex + '.xml'
                try:
                    a.shell('uiautomator dump ' + remote, timeout=30)
                    raw = a.shell('cat ' + remote)
                    tree = ET.fromstring(raw[raw.index('<hierarchy'):raw.rindex('</hierarchy>')+12])
                finally:
                    a.shell('rm -f ' + remote, check=False)
                assert any(n.get('package') == 'opensagetv.vibe.miniclient.debug' for n in tree.iter('node'))
                for node in tree.iter('node'):
                    if node.get('text', '').lstrip('\u25bc\u25b6 ').casefold() == label.casefold():
                        return node
                signature = ET.tostring(tree)
                if signature == previous:
                    break
                previous = signature
                scroll = next((n for n in tree.iter('node') if n.get('scrollable') == 'true'), None)
                if scroll is None:
                    break
                x,y,x2,y2 = map(int,re.findall(r'\d+',scroll.get('bounds')))
                high,low = y+(y2-y)//4,y2-(y2-y)//4
                a.shell(f'input swipe {(x+x2)//2} {low if direction==1 else high} {(x+x2)//2} {high if direction==1 else low} 350')
        raise RuntimeError('Current buffer UI target unavailable: ' + label)
    def tap(label):
        node = find(label)
        x,y,x2,y2 = map(int,re.findall(r'\d+',node.get('bounds')))
        a.shell(f'input tap {(x+x2)//2} {(y+y2)//2}')
        time.sleep(.25)
    if find('Transport Settings').get('text','').startswith('\u25b6'):
        tap('Transport Settings')
    for title,choice in [('Buffer Target','30 seconds (Default)'),('Buffer Profile','Balanced')]:
        tap(title);tap(choice)
    if mode == 'hls':
        tap('Startup Segments (HLS)');tap('3 segments')
    raw = a.shell('run-as opensagetv.vibe.miniclient.debug cat shared_prefs/opensagetv.vibe.miniclient.debug_preferences.xml')
    selected = {n.get('name'): n.text for n in ET.fromstring(raw)}
    assert selected.get('playback_buffer_target_seconds') == '30'
    assert selected.get('playback_buffer_preset') == 'balanced'
    if mode == 'hls':
        assert selected.get('playback_startup_segments') == '3'
    a.force_stop()
    return {'targetSeconds':30,'profile':'balanced','startupSegments':3 if mode=='hls' else 'not applicable','productionUiSelected':True}

try:
    a.connect()
    assert a.device_info()['ro.product.model'] == 'AFTMM'
    assert snapshot().get('connected') is False
    report['build'] = re.search(r'versionCode=(\d+)', a.package_info()).group(1)
    report['proxy'] = capture_proxy(a)
    assert report['proxy']['global_http_proxy_host'] in ('', 'null')
    core = CoreMcpApiClient.discover(SERVER)
    activity = core._request('server.activity')
    if release_with_recording:
        # A release A/V smoke may coexist with one unrelated recording, but
        # concurrent timings must never become isolated latency evidence.
        assert task == 'TRANSPORT-027' and e.active_server == 'vibe'
        assert SERVER == e.server_address('vibe')
        assert os.environ.get('PATH_LATENCY_MODES') == 'hls'
        assert activity.get('recordingCount') == 1 and activity.get('connectedClientCount') == 0
        report['concurrentRecording'] = True
        report['timingsComparable'] = False
    else:
        assert activity.get('recordingCount') == 0 and activity.get('connectedClientCount') == 0
    if isolated_native:assert activity.get('safeToRestart') is True,'Exact isolated commissioned native/WSL gate required'
    # No server restart, plugin/site mutation or exclusive GPU assertion here.
    # Disconnected foreign UI state is observed, never dismissed or controlled.
    report['activityBefore'] = activity
    cleanup_deadline = time.monotonic() + 35
    while '444556303031' in core.ui_context_names():
        # Stop can finish on Android before stock retires that disconnected UI.
        # Observe only; never dismiss its context or send another Stop/Watch.
        assert time.monotonic() < cleanup_deadline, 'Owned UI cleanup still pending'
        time.sleep(.5)
    report['foreignContextsBefore'] = {ctx: core.ui_state(ctx) for ctx in core.ui_context_names()}
    assert '444556303031' not in report['foreignContextsBefore'], 'Owned UI is unexpectedly active'
    if task=='TRANSPORT-032':
        assert core._request('server.activity').get('safeToRestart') is True,'Independent225 idle required'
        report['runtimeBefore']=stock_fixed_runtime()
        assert not report['runtimeBefore']['jobs'] and not report['runtimeBefore']['processes'],'Preserve another producer'
    report['preferencesBefore'] = preferences()
    report['checkpoint'] = a.checkpoint_settings()
    assert report['checkpoint'].get('captured') is True
    checkpoint = True
    report['power'] = awake.begin(a.serial, awake.state_path(a.serial), scope=task)
    lease = True
    media = core.resolve_exact_path(r'V:\OpenSageTV_Vibe_Tests\VibeSeekTest-1080i-MPEG2-AC3-CC.ts' if task in ('TRANSPORT-037','TRANSPORT-039','TRANSPORT-040') and not AMD_WSL else '/var/media/OpenSageTV_Vibe_Tests/VibeSeekTest-1080i-MPEG2-AC3-CC.ts')
    report['media'] = media
    for mode in os.environ.get('PATH_LATENCY_MODES', 'push,pull,fixed,copy,direct,hls').split(','):
        assert mode in ('push', 'pull', 'fixed', 'copy', 'direct', 'hls', 'smb')
        row = {'selected': mode, 'samples': []}
        report['rows'].append(row)
        core.clear_watched(media['mediaFileId'])
        config = dict(player=os.environ.get('PATH_LATENCY_PLAYER', 'media3'),
            gsy_engine=os.environ.get('PATH_LATENCY_GSY', 'media3'),
            streaming='dynamic' if mode == 'push' else 'pull' if mode == 'pull' else 'smb_direct' if mode == 'smb' else 'fixed',
            decoding='hardware', mim_direct_mode='copy' if mode == 'copy' else
                'transcode' if mode == 'direct' else 'hls' if mode == 'hls' else 'off',
            fixed_encoding_preference='always', fixed_encoding_format='mpegts',
            fixed_video_bitrate_kbps=4000, fixed_audio_codec='aac',
            fixed_audio_bitrate_kbps=128, fixed_audio_channels='2',
            mim_direct_adaptive_quality=False, mim_direct_runtime_rate=False)
        if NO_PROVIDER:config.update(fixed_remuxing_preference='off')
        if FORCED_RESOLUTION:config.update(fixed_video_resolution=FORCED_RESOLUTION)
        if mode == 'smb':
            assert default_smb_mappings(), 'Commissioned SMB mapping required'
            config.update(smb_mappings=default_smb_mappings(),
                          smb_username=default_smb_value('username'),
                          smb_password=default_smb_value('password'))
        row['config'] = a.set_player_config(**config)
        if task=='TRANSPORT-039':row['explicitIntelBackend']=a.set_player_config(mim_direct_hardware_backend='qsv')
        if task=='TRANSPORT-040':row['explicitAmdBackend']=a.set_player_config(mim_direct_hardware_backend='vaapi' if AMD_WSL else 'amf')
        if AMD_LINUX:row['explicitAmdBackend']=a.set_player_config(mim_direct_hardware_backend='vaapi')
        if task=='TRANSPORT-032':row['localProcessing']=a.set_player_config(video_deinterlace_mode='auto')
        if task == 'SETTINGS-006':
            row['bufferSettings'] = configure_buffer_ui(mode)
        if os.environ.get('PATH_LATENCY_PULL_START_MS'):
            row['tuning'] = a.set_player_tuning(reset=True,
                media3_playback_buffer_ms=int(os.environ['PATH_LATENCY_PULL_START_MS']),
                exo2_playback_buffer_ms=int(os.environ['PATH_LATENCY_PULL_START_MS']))
        owns = True
        a.launch()
        if not snapshot().get('connected'):
            a.connect_server(address=SERVER, save=False)
        state = wait(lambda s: s.get('connected') and s.get('serverAddress') == SERVER, 35)
        assert state['clientId'] == '44:45:56:30:30:31'
        registration_deadline=time.monotonic()+30
        while True:
            try:
                context=core.resolve_context(state['clientId']);break
            except RuntimeError as registration_error:
                if (not (isolated_native or task=='TRANSPORT-027') or 'Unable to uniquely resolve MiniClient UI context' not in str(registration_error)
                        or time.monotonic()>=registration_deadline):raise
                time.sleep(.3) # exact read-only registration, never Watch/Seek replay
        if fenced_trace and not state.get('automationReady'):
            row['homeForCommissionedTest']=core._request('ui.command',context=context,command='Home')
        state=wait(lambda s:s.get('automationReady') and s.get('serverAddress')==SERVER,35)
        row['scope'] = dict(serial=a.serial, clientId=state['clientId'], uiContext=context)
        if NO_PROVIDER:
            row['providerDisable']=core._request('plugin.lifecycle',context=context,plugin_id='sagetvffmpegpluginlinux' if AMD_WSL else 'sagetvffmpegpluginwinx64',expected=True,enabled=False,confirm=True)
            assert row['providerDisable'].get('enabled') is False
            plugin_disabled=True
            row['providerAbsence']=provider_state()
        cc = core.closed_caption_state(context)
        assert core.set_closed_caption_state(context, 'CC1').get('ok')
        a.set_playback_trace_enabled(True)
        # Clear only after the old connection is gone. Closing a previous
        # Watch can otherwise save its bookmark after an earlier clear.
        core.clear_watched(media['mediaFileId'])
        if fenced_trace:
            prior=a.export_playback_trace(out/(stamp+'-'+label+'-append-checkpoint.jsonl'))
            row['traceAppendCheckpoint']=[json.loads(line) for line in prior.read_text().splitlines() if line.strip()][-1]
        fence = int(a.playback_trace_status()['traceCapturedMonotonicMs'])
        started = time.monotonic()
        row['watch'] = core._request('media.watch', context=context, media_id=media['mediaFileId'],
                                    wait_ms=15000 if release_with_recording else 0,
                                    from_beginning=release_with_recording)
        state = wait(lambda s: s.get('health_isPlaying') and int(s.get('health_videoRendered', 0)) > 0
                     and int(s.get('health_audioRendered', 0)) > 0, 60)
        row['firstObservedAvWallMs'] = round((time.monotonic() - started) * 1000)
        row['started'] = state
        if FORCED_RESOLUTION:
            row['actualScaledDimensions']=[int(state.get('health_videoWidth',0)),int(state.get('health_videoHeight',0))]
            assert 0<row['actualScaledDimensions'][0]<=720 and 0<row['actualScaledDimensions'][1]<=480,'Requested D1 size was not actually decoded'
        if task=='TRANSPORT-032':row['runtimeAtStart']=stock_fixed_runtime()
        if mode == 'smb':
            assert state.get('health_playbackSource') == 'SMB_DIRECT', 'Do not count Pull fallback as SMB'
        row['providerStarted'] = provider_state()
        assert bool(state.get('health_pushMode')) == (mode in ('push', 'fixed'))
        if mode in ('copy', 'direct', 'hls'):
            original_copy = mode == 'copy' and state.get('mimDirectSessionState') == 'copy_original_pull_no_remux'
            if NO_PROVIDER:
                assert mode=='copy' and not state.get('health_pushMode') and not str(state.get('mimDirectSessionState','')).startswith('active_'),'Absent provider must play original media without claiming owned transcoding'
                row['originalMediaFallback']=True
            else:assert original_copy or str(state.get('mimDirectSessionState', '')).startswith('active_'), 'Requested optional path not active'
        startup_trace = a.export_playback_trace(out / (stamp + '-' + label + '-' + mode + '-startup.jsonl'))
        events = [json.loads(line) for line in startup_trace.read_text().splitlines() if line.strip()]
        if fenced_trace:events=events_after_checkpoint(events,row['traceAppendCheckpoint'])
        row['startup'] = path_frame_phases(events, fence, startup=True)
        print(json.dumps({'mode': mode, 'startupMs': row['startup']['commandToFrameMs'],
                          'positionMs': row['startup']['framePlayerPositionMs']}), flush=True)
        comparison_targets=os.environ.get('PATH_LATENCY_SEEK_TARGETS','')
        preseek_wait=int(os.environ.get('PATH_LATENCY_PRESEEK_BUFFER_WAIT_SECONDS','0'))
        assert 0<=preseek_wait<=35 and (not preseek_wait or task=='TRANSPORT-027' and mode=='hls'), 'Bounded selected-server HLS buffer comparison only'
        if preseek_wait:
            time.sleep(preseek_wait)
            row['bufferBeforeSeek']=snapshot()
        if comparison_targets:
            assert task=='TRANSPORT-027', 'Comparison seek override is scoped to the selected TRANSPORT-027 server'
            targets=tuple(int(value) for value in comparison_targets.split(','))
            assert 1<=len(targets)<=3 and all(5000<=target<=300000 for target in targets), 'Bounded comparison targets required'
        else:
            targets = () if os.environ.get('PATH_LATENCY_START_ONLY') == '1' else (120000, 30000) if os.environ.get('PATH_LATENCY_TWO_SEEKS') == '1' else (120000, 135000, 125000)
        for target in targets:
            fence = int(a.playback_trace_status()['traceCapturedMonotonicMs'])
            started = time.monotonic()
            result = m.dev_server_seek_time(target, timeout_s=40, max_attempts=1)
            if not result.get('passed'):
                row['failedSeek'] = result
                row['providerFailedSeek'] = provider_state()
                raise RuntimeError('Ordered seek failed; exact result retained in row')
            trace = a.export_playback_trace(out / (stamp + '-' + label + '-' + mode + '-' + str(target) + '.jsonl'))
            events = [json.loads(line) for line in trace.read_text().splitlines() if line.strip()]
            if fenced_trace:events=events_after_checkpoint(events,row['traceAppendCheckpoint'])
            sample = dict(targetMs=target, verifierWallMs=round((time.monotonic()-started)*1000),
                          result=result, phases=path_frame_phases(events, fence, startup=False))
            row['samples'].append(sample)
            print(json.dumps({'mode': mode, 'target': target, 'seekMs': sample['phases']['commandToFrameMs']}), flush=True)
        core.media_control(context, 'pause')
        wait(lambda s: s.get('health_isPlaying') is False, 10)
        core.media_control(context, 'play')
        first = wait(lambda s: s.get('health_isPlaying'), 15)
        time.sleep(2)
        later = snapshot()
        assert int(later['health_videoRendered']) > int(first['health_videoRendered'])
        assert int(later['health_audioRendered']) > int(first['health_audioRendered'])
        row['final'] = later
        if task=='TRANSPORT-032':row['runtimeAfterSeeks']=stock_fixed_runtime()
        if os.environ.get('PATH_LATENCY_CAPTURE') == mode:
            m.dev_ensure_fullscreen_playback(timeout_s=8)
            marker = out / ('live-stage-' + label + '.json')
            marker.write_text(json.dumps(dict(scopeVerified=True, device=a.serial,
                server=SERVER, clientId=state['clientId'], uiContext=context,
                mode=mode, expiresAtMs=int(time.time()*1000)+35000)))
            print('READY ' + str(marker), flush=True)
            time.sleep(25)
        row['passed'] = True
        if NO_PROVIDER:row['providerRestore']=restore_provider()
        core.set_closed_caption_state(context, cc)
        cc = None
        a.exit_session()
        owns = False
        if isolated_native:
            retirement_deadline=time.monotonic()+95
            while True:
                try:
                    if context not in core.ui_context_names():break
                except CoreMcpApiError as observation_error:
                    if not any(token in str(observation_error) for token in ('Connection refused','timed out')):raise
                    row.setdefault('retirementUnknownObservations',[]).append(type(observation_error).__name__)
                    # Only this read-only poll is repeated, never a lifecycle,
                    # Watch/Seek/Stop. Unknown is not zero-context evidence.
                assert time.monotonic()<retirement_deadline,'Owned previous UI has not retired'
                time.sleep(.5)
            row['uiRetired']=True
        else:time.sleep(1)
    report['passed'] = True
except BaseException as exc:
    report['failure'] = type(exc).__name__ + ': ' + str(exc)[:3000]
    try:
        report['failureTrace'] = str(a.export_playback_trace(out / (stamp+'-'+label+'-failure.jsonl')))
    except Exception as trace_error:
        report['failureTraceError'] = type(trace_error).__name__
    raise
finally:
    if plugin_disabled:clean('providerRestore',restore_provider)
    if cc is not None:
        clean('captionRestore', lambda: core.set_closed_caption_state(context, cc))
    if owns:
        clean('exit', a.exit_session)
    if checkpoint:
        clean('settingsRestore', a.restore_settings)
        clean('preferencesAfter', preferences)
        if report.get('preferencesAfter') != report.get('preferencesBefore'):
            report['passed'] = False
            report['preferenceMismatch'] = True
    if lease:
        clean('powerRestore', lambda: awake.end(a.serial, awake.state_path(a.serial), scope=task))
        if not report.get('powerRestore', {}).get('restored'):
            report['passed'] = False
    a.close()
    if core:
        clean('finalActivity', lambda: core._request('server.activity'))
        clean('foreignContextsAfter', lambda: {ctx: core.ui_state(ctx)
              for ctx in report.get('foreignContextsBefore', {}) if ctx in core.ui_context_names()})
    path = out / (stamp + '-' + label + '.json')
    path.write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps({'report': str(path), 'passed': report['passed']}), flush=True)
