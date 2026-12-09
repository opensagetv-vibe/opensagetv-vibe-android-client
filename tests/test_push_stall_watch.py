import ast
import importlib.util
from pathlib import Path
import sys
import unittest

ROOT=Path(__file__).resolve().parents[1]
SCRIPT=ROOT/'scripts/mcp_push_stall_watch.py'


class PushStallWatchTests(unittest.TestCase):
    def test_install_gate_does_not_replace_auto_connect_or_hide_user_changes(self):
        text=(ROOT/'scripts/mcp_push_stall_probe_gate.py').read_text()
        self.assertIn('if not state.get(\'connected\'):',text)
        self.assertIn('stable>=3',text)
        self.assertIn('baselinePreferenceDigest',text)
        self.assertIn('changedExistingPreferenceKeys',text)
        self.assertIn('REPORT_STATUS_KEYS=frozenset',text)
        for key in ('smb_diagnostics/last/time','smb_diagnostics/last/sha256','smb_diagnostics/last/bytes',
                    'smb_diagnostics/last/file','smb_diagnostics/last/status',
                    'server_diagnostics/automatic_status','server_diagnostics/status','server_diagnostics/last_time'):
            self.assertIn(key,text)
        self.assertNotIn('clear_data(',text)
        self.assertNotIn('startswith(\'smb_diagnostics/\')',text)
        self.assertIn("else:\n                context=core.resolve_context(before['clientId'])",text)

    def test_trigger_is_actual_push_buffering_not_pause_or_startup_policy(self):
        tree=ast.parse(SCRIPT.read_text())
        node=next(node for node in tree.body if isinstance(node,ast.FunctionDef) and node.name=='stalled')
        module=ast.Module(body=[node],type_ignores=[]); space={}
        exec(compile(module,str(SCRIPT),'exec'),space)
        good={'health_playbackSource':'SAGETV_PUSH','health_playbackState':2,
              'health_bufferedPositionMs':1000,'health_playerPositionMs':1000}
        self.assertTrue(space['stalled'](good))
        self.assertFalse(space['stalled'](dict(good,health_playbackState=3)))
        self.assertFalse(space['stalled'](dict(good,health_playbackSource='MIM_DIRECT')))
        self.assertFalse(space['stalled'](dict(good,health_bufferedPositionMs=2000)))
        self.assertFalse(space['stalled']({}))

    def test_no_playback_settings_restart_or_unsafe_ssh_and_finite_budget(self):
        text=SCRIPT.read_text()
        for prohibited in ('force_stop(', 'adb.key(', 'seek_time(', 'watch_media(',
                           'checkpoint_settings(', 'configure_player(', 'AutoAddPolicy', 'docker restart'):
            self.assertNotIn(prohibited,text)
        for required in ('diagnostics.threads', 'RejectPolicy', 'ready_seen and stalled(state)',
                         'probes < 4', 'args.seconds <= 900', 'adb.close()', 'serverAddress'):
            self.assertIn(required,text)
        self.assertIn("core._request('capabilities')",text)
        self.assertIn('if thread_capability and ready_seen',text)
        self.assertIn('unsupported_plugin_version',text)


if __name__=='__main__': unittest.main()
