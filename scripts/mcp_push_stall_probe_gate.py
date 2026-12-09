#!/usr/bin/env python3
"""Authorized Pro update and read-only diagnostic smoke; never clears settings.

The caller must explicitly authorize --install and any --resume-original Watch.
No server restart, recording stop, seek, fault injection or recovery reset.
"""
import argparse
import hashlib
import json
from pathlib import Path
import shlex
import subprocess
import time
import xml.etree.ElementTree as ET

from sagetv_dev_mcp.adb import AdbClient
from sagetv_dev_mcp.config import load_config, load_test_environment
from sagetv_dev_mcp.core_mcp_api import CoreMcpApiClient

# Export receipts/status legitimately advance; these exact observation keys
# are not user configuration to restore/rewrite. Opt-in/destination keys remain protected.
REPORT_STATUS_KEYS=frozenset({'smb_diagnostics/last/time','smb_diagnostics/last/sha256',
                              'smb_diagnostics/last/bytes','smb_diagnostics/last/file',
                              'smb_diagnostics/last/status','server_diagnostics/status',
                              'server_diagnostics/last_time','server_diagnostics/automatic_status',
                              'client_diagnostics_web/status'})


def preference_values(adb):
    path='shared_prefs/'+adb.dev_package+'_preferences.xml'
    text=adb.shell('run-as '+shlex.quote(adb.dev_package)+' cat '+shlex.quote(path))
    root=ET.fromstring(text)
    return {node.attrib['name']: ET.tostring(node, encoding='unicode') for node in root}


def read_installed(adb):
    path=adb.shell('pm path '+adb.dev_package).strip().removeprefix('package:')
    if not path.startswith('/data/app/') or '\n' in path:
        raise RuntimeError('Unexpected exact development APK path')
    return subprocess.run(adb._base()+['exec-out','cat',path],stdin=subprocess.DEVNULL,
                          capture_output=True,check=True,timeout=adb.install_timeout_seconds).stdout


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apk', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--install', action='store_true')
    parser.add_argument('--resume-original', action='store_true')
    parser.add_argument('--resume-media-id', type=int, default=0,
                        help='Exact original ID retained by an interrupted prior gate; never guessed')
    args=parser.parse_args()
    if args.output.exists(): parser.error('Use a unique output file')
    cfg=load_config(); env=load_test_environment(); server=env.server()
    adb=AdbClient(cfg.device,cfg.dev_package,cfg.adb,cfg.aapt,cfg.install_timeout_seconds)
    report={'task':'STALL-003','passed':False,'serverMutations':0,'probes':[]}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    try:
        adb.connect(); info=adb.device_info()
        if info.get('ro.product.model')!='AFTKRT' or env.device().get('alias')!='firetv-pro':
            raise RuntimeError('This authorized install gate is Pro/AFTKRT only')
        report['deviceModel']=info['ro.product.model']
        report['sdk']=info['ro.build.version.sdk']
        before=adb.player_state_snapshot()
        if before.get('connected') and before.get('serverAddress')!=server['address']:
            raise RuntimeError('Configured server does not match the active Pro')
        baseline=preference_values(adb)
        report['originalPreferenceCount']=len(baseline)
        report['baselinePreferenceDigest']=hashlib.sha256(json.dumps(baseline,sort_keys=True).encode()).hexdigest()
        original=None; core=None
        if args.resume_original:
            core=CoreMcpApiClient.discover(server['address'])
            if args.resume_media_id:
                report['originalMediaId']=args.resume_media_id
            else:
                context=core.resolve_context(before['clientId'])
                original=core.ui_state(context)
                if original.get('dvd') or not original.get('media',{}).get('mediaFileId'):
                    raise RuntimeError('No exact ordinary original source; refuse an invented Watch')
                report['originalMediaId']=original['media']['mediaFileId']
        candidate=args.apk.read_bytes()
        report['candidateSha256']=hashlib.sha256(candidate).hexdigest()
        if args.install:
            rollback=args.output.with_suffix('.rollback.apk')
            if rollback.exists(): raise RuntimeError('Rollback staging already exists')
            previous=read_installed(adb)
            report['previousSha256']=hashlib.sha256(previous).hexdigest()
            rollback.write_bytes(previous)
            if hashlib.sha256(read_installed(adb)).hexdigest()!=report['previousSha256']:
                raise RuntimeError('Rollback verification mismatch; no install')
            if adb.detect_apk_package(args.apk)!=adb.dev_package:
                raise RuntimeError('Wrong APK namespace')
            if before.get('connected'): report['gracefulExit']=adb.exit_session()
            adb.force_stop()
            report['install']=adb.install_dev_apk(args.apk)
            if 'Success' not in report['install']: raise RuntimeError('Install did not finish successfully')
        report['installedSha256']=hashlib.sha256(read_installed(adb)).hexdigest()
        if report['installedSha256']!=report['candidateSha256']:
            raise RuntimeError('Installed APK differs from candidate')
        state=adb.player_state_snapshot() if not args.install else {}
        if not state.get('connected'):
            report['launch']=adb.launch()
            # Normal startup may itself auto-connect. Observe that before an
            # explicit connection, otherwise a delayed launcher can replace
            # the exact UI just after Watch and invalidate the measurement.
            deadline=time.monotonic()+15
            while time.monotonic()<deadline:
                state=adb.player_state_snapshot()
                if state.get('connected'): break
                time.sleep(.5)
            if not state.get('connected'):
                report['connect']=adb.connect_server(address=server['address'],port=server.get('miniclient_port',31099),save=False)
        stable=0; generation=None; deadline=time.monotonic()+20
        while time.monotonic()<deadline:
            state=adb.player_state_snapshot()
            current=state.get('connectionGeneration')
            if state.get('connected') and state.get('serverAddress')==server['address']:
                stable=stable+1 if current==generation else 1
                generation=current
                if stable>=3: break
            else: stable=0
            time.sleep(.5)
        else: raise RuntimeError('No stable exact Pro/server connection; no Watch sent')
        if state.get('clientId')!=env.device().get('client_id') or state.get('serverAddress')!=server['address']:
            raise RuntimeError('Exact Pro UI/server identity mismatch after install')
        if args.resume_original:
            deadline=time.monotonic()+15
            while True:
                try:
                    context=core.resolve_context(state['clientId'])
                    break
                except Exception:
                    if time.monotonic()>=deadline: raise
                    time.sleep(.5)
            report['watch']=core._request('media.watch',context=context,media_id=report['originalMediaId'],wait_ms=0)
            deadline=time.monotonic()+30
            while time.monotonic()<deadline:
                state=adb.player_state_snapshot()
                if state.get('health_isPlaying') and state.get('health_playbackSource')=='SAGETV_PUSH': break
                time.sleep(1)
            else: raise RuntimeError('Original ordinary Push did not become active')
        start=adb.player_state_snapshot()
        started_playing=bool(start.get('health_isPlaying')
                             and start.get('health_playbackSource')=='SAGETV_PUSH')
        report['observedPlayingAtStart']=started_playing
        for index in range(3):
            result=adb.push_stall_evidence()
            evidence=json.loads(result['evidence'])
            report['probes'].append(evidence)
            tcp=evidence.get('tcp',{})
            if tcp.get('supported') is not True or tcp.get('errno')!=0:
                raise RuntimeError('Pro native TCP evidence unavailable')
            if not evidence.get('sameConnection') or not evidence.get('sameConnectionAtEnd'):
                raise RuntimeError('Probe crossed a connection epoch')
            time.sleep(2)
        after=adb.player_state_snapshot()
        for key in ('connectionGeneration','connectionReconnectCount'):
            if after.get(key)!=start.get(key): raise RuntimeError('Probe changed connection lifecycle')
        report['videoFramesBefore']=start.get('health_videoRendered')
        report['videoFramesAfter']=after.get('health_videoRendered')
        report['audioBuffersBefore']=start.get('health_audioRendered')
        report['audioBuffersAfter']=after.get('health_audioRendered')
        report['playingAfter']=after.get('health_isPlaying')
        if (args.resume_original or started_playing) and not (after.get('health_isPlaying')
                and int(after.get('health_videoRendered',0))>int(start.get('health_videoRendered',0))
                and int(after.get('health_audioRendered',0))>int(start.get('health_audioRendered',0))):
            raise RuntimeError('Playback did not continue across read-only probes')
        final=preference_values(adb)
        # Connecting after an update legitimately advances this server's
        # generated receipt. Never exempt all server keys/user configuration.
        connection_receipt_key='servers/'+server['address']+'/last_connect_time'
        changed=[key for key,value in baseline.items() if final.get(key)!=value
                 and key not in REPORT_STATUS_KEYS and key!=connection_receipt_key]
        report['changedConnectionReceiptKeys']=[key for key in (connection_receipt_key,)
                                               if final.get(key)!=baseline.get(key)]
        report['changedExportReceiptKeys']=[key for key in REPORT_STATUS_KEYS if final.get(key)!=baseline.get(key)]
        report['changedExistingPreferenceKeys']=changed
        report['newPreferenceKeys']=sorted(set(final)-set(baseline))
        if changed: raise RuntimeError('Existing saved settings changed during upgrade')
        report['passed']=True
    except Exception as failure:
        report['failure']=type(failure).__name__+': '+str(failure)
        raise
    finally:
        adb.close()
        args.output.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
        print(json.dumps({'passed':report['passed'],'output':str(args.output),
                          'installedSha256':report.get('installedSha256'),'probes':len(report['probes'])}))


if __name__=='__main__': main()
