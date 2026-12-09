#!/usr/bin/env python3
"""Finite, read-only external correlation of a client's automatic Push stall.

Optional existing MCP server thread capture and commissioned SSH TCP/source
observations. Never sends playback, preference, install or restart commands.
Normal client playback and incident recording do not depend on this observer.
"""
import argparse
import ipaddress
import json
from pathlib import Path
import shlex
import time

from sagetv_dev_mcp.adb import AdbClient
from sagetv_dev_mcp.config import load_config, load_test_environment
from sagetv_dev_mcp.core_mcp_api import CoreMcpApiClient


def stalled(state):
    buffered = int(state.get('health_bufferedPositionMs', -1))
    position = int(state.get('health_playerPositionMs', -1))
    return (state.get('health_playbackSource') == 'SAGETV_PUSH'
            and int(state.get('health_playbackState', -1)) == 2
            and buffered >= 0 and position >= 0 and buffered-position <= 0)


def compact(state):
    keys = ('connectionGeneration', 'health_capturedMonotonicMs', 'health_playbackState',
            'health_isPlaying', 'health_playbackSource', 'health_bufferedPositionMs', 'health_playerPositionMs',
            'health_videoRendered', 'health_audioRendered', 'mediaTimeMs', 'mediaTransportJson')
    return {key: state[key] for key in keys if key in state}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--seconds', type=int, default=120)
    parser.add_argument('--ssh', action='store_true', help='Use existing commissioned host/known-hosts only')
    parser.add_argument('--known-hosts', type=Path, help='Existing verified host-key file; never auto-enroll keys')
    parser.add_argument('--source-path', default='', help='Exact current source inside /var/media/tv; optional')
    args = parser.parse_args()
    if not 10 <= args.seconds <= 900 or args.output.exists():
        parser.error('Use10..900 seconds and a unique output file')
    if args.source_path and (not args.source_path.startswith('/var/media/tv/')
                             or '..' in Path(args.source_path).parts or '\n' in args.source_path):
        parser.error('Source must be one exact /var/media/tv path')
    env = load_test_environment(); cfg = load_config(); server = env.server()
    adb = AdbClient(cfg.device, cfg.dev_package, cfg.adb, cfg.aapt, cfg.install_timeout_seconds)
    core = CoreMcpApiClient(str(server.get('core_mcp_base_url', '')),
                            str(server.get('core_mcp_token', '')), timeout_s=3)
    ssh = None
    thread_capability = False
    thread_capability_status = 'unavailable'
    args.output.parent.mkdir(parents=True, exist_ok=True)
    try:
        adb.connect()
        info = adb.device_info()
        if str(info.get('ro.product.model', '')) != str(env.device().get('model', '')):
            raise RuntimeError('Commissioned device model mismatch')
        try:
            capabilities = core._request('capabilities')
            thread_capability = 'diagnostics.threads' in capabilities.get('actions', [])
            thread_capability_status = 'supported' if thread_capability else 'unsupported_plugin_version'
        except Exception as unavailable:
            thread_capability_status = 'unavailable_' + type(unavailable).__name__
        if args.ssh:
            import paramiko
            host = env.data['servers']['vibe']
            # Only established stock175 or stock232 container identities.
            containers = {'192.168.10.175':'sagetvopen-sagetv-server-java11',
                          env.server_address('vibe'):'sagetv-vibe-server-u26-gpu-j11'}
            container = containers[str(server['address'])]
            ip = str(ipaddress.ip_address(cfg.device.split(':')[0]))
            ssh = paramiko.SSHClient(); ssh.load_system_host_keys()
            ssh.load_host_keys(str(args.known_hosts or Path.home()/'.ssh/known_hosts'))
            ssh.set_missing_host_key_policy(paramiko.RejectPolicy())
            ssh.connect(host['unraid_host'], port=host['unraid_ssh_port'],
                        username=host['unraid_ssh_username'], password=host['unraid_ssh_password'],
                        look_for_keys=False, allow_agent=False, timeout=5)
        started = time.monotonic(); last_probe = -100.0; probes = 0; ready_seen = False
        with args.output.open('x', encoding='utf-8') as output:
            while time.monotonic()-started < args.seconds:
                state = adb.player_state_snapshot()
                if state.get('serverAddress') != server['address']:
                    raise RuntimeError('Selected server differs from the current client; no controls sent')
                row = {'wallMs':int(time.time()*1000), 'client':compact(state),
                       'serverThreadCapability':thread_capability_status}
                if state.get('health_playbackState') == 3 and state.get('health_isPlaying'):
                    ready_seen = True
                if ssh:
                    command = 'date -Iseconds; ss -tin dst '+shlex.quote(ip)
                    if args.source_path:
                        command += '; docker exec '+shlex.quote(container)+' stat -c %s '+shlex.quote(args.source_path)
                    _, stdout, stderr = ssh.exec_command(command, timeout=3)
                    row['serverTcpAndSource'] = stdout.read(16384).decode('utf-8', errors='replace')
                    row['serverQueryExit'] = stdout.channel.recv_exit_status()
                    stderr.close()
                now = time.monotonic()
                if thread_capability and ready_seen and stalled(state) and probes < 4 and now-last_probe >= 3:
                    probes += 1; last_probe = now
                    try:
                        row['serverThreads'] = core._request('diagnostics.threads')
                    except Exception as failure:
                        row['serverThreadsUnavailable'] = type(failure).__name__
                output.write(json.dumps(row, ensure_ascii=True)+'\n'); output.flush()
                time.sleep(1)
        print(json.dumps({'completed':True, 'seconds':round(time.monotonic()-started,1),
                          'threadProbes':probes, 'playbackCommandsSent':0}))
    finally:
        adb.close()
        if ssh: ssh.close()


if __name__ == '__main__':
    main()
