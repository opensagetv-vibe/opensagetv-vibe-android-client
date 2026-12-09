"""Exact, bounded manual-proxy leases for external Android network tests.

Deleting deprecated http_proxy alone does not clear Android's effective proxy.
Preserve all backing settings and explicitly apply the original route before
restoring their exact representation. Never alter PAC/exclusion configurations.
"""
import re
import shlex
import time

KEYS = ('http_proxy', 'global_http_proxy_host', 'global_http_proxy_port',
        'global_http_proxy_exclusion_list', 'global_proxy_pac_url')


def _manual(value):
    if value in ('null', '', ':0'):
        return '', 0
    match = re.fullmatch(r'([A-Za-z0-9.-]+):([0-9]{1,5})', value)
    if not match or not 1 <= int(match[2]) <= 65535:
        raise ValueError('Unsupported manual proxy; preserve unchanged')
    return match[1], int(match[2])


def _effective(saved):
    if set(saved) != set(KEYS):
        raise ValueError('Incomplete proxy checkpoint')
    if saved[KEYS[3]] not in ('null', '') or saved[KEYS[4]] not in ('null', ''):
        raise ValueError('PAC/exclusion proxy is outside this test; preserve unchanged')
    legacy = _manual(saved['http_proxy'])
    host, port = saved['global_http_proxy_host'], saved['global_http_proxy_port']
    if host in ('null', ''):
        if port not in ('null', '', '0'):
            raise ValueError('Port without proxy host; preserve unchanged')
        modern = '', 0
    else:
        modern = _manual(host + ':' + port)
    if saved['http_proxy'] == ':0' and modern != ('', 0):
        raise ValueError('Proxy clear still pending; preserve unchanged')
    if legacy != ('', 0) and modern != legacy:
        raise ValueError('Ambiguous proxy checkpoint; preserve unchanged')
    return modern


def capture_proxy(adb):
    saved = {key: adb.shell('settings get global ' + key).strip() for key in KEYS}
    _effective(saved)
    return saved


def _apply(adb, target):
    host, port = target
    adb.shell('settings put global http_proxy ' + shlex.quote(host + ':' + str(port)))
    deadline = time.monotonic() + 8
    while True:
        actual_host = adb.shell('settings get global global_http_proxy_host').strip()
        actual_port = adb.shell('settings get global global_http_proxy_port').strip()
        if actual_host == host and actual_port == str(port):
            return
        if time.monotonic() >= deadline:
            raise RuntimeError('Effective proxy backing fields did not settle')
        time.sleep(.1)


def set_proxy(adb, value):
    _apply(adb, _manual(value))


def restore_proxy(adb, saved):
    original = _effective(saved)  # Validate before any mutation.
    _apply(adb, original)  # :0 explicitly clears the effective proxy.
    # Restore the deprecated key first; its observer may write modern fields.
    ordered = ('http_proxy',) + KEYS[1:]
    for key in ordered:
        value = saved[key]
        command = 'settings delete global ' + key if value == 'null' else (
            'settings put global ' + key + ' ' + shlex.quote(value))
        adb.shell(command)
    actual = {key: adb.shell('settings get global ' + key).strip() for key in KEYS}
    if actual != saved:
        raise RuntimeError('Exact proxy checkpoint restoration failed')
