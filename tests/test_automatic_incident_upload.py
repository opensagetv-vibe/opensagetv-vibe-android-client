from pathlib import Path
import unittest
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
JAVA=ROOT/'source/dev/android-shared/src/main/java/opensagetv/vibe/miniclient/android'

class AutomaticIncidentUploadContracts(unittest.TestCase):
    def test_default_off_independent_setting_and_status(self):
        a='{http://schemas.android.com/apk/res/android}'
        entries={e.get(a+'key'):e for e in ET.parse(ROOT/'source/dev/android-shared/src/main/res/xml/prefs.xml').iter()}
        for key in ('server_diagnostics/enabled','server_diagnostics/automatic_incidents'):
            self.assertEqual('false',entries[key].get(a+'defaultValue'))
        self.assertIn('server_diagnostics/automatic_status',entries)

    def test_only_observed_incidents_queue_and_same_server_opt_in_receipt_fences(self):
        text=(JAVA/'diagnostics/ServerDiagnosticExporter.java').read_text()
        for required in ('AutomaticIncidentQueue.reason(reason)','owner.automatic()',
                         'record.server.equals(server)','record.port!=port','connection() == current',
                         'queue.received(record)','AutomaticIncidentQueue.sha256(record.file)',
                         'now-lastAutomaticCapture<30_000L','automaticDrain.compareAndSet(false,true)'):
            self.assertIn(required,text)
        self.assertIn('retryAutomatic();',text)
        for forbidden in ('player.seek(', 'player.play(', 'player.pause(', 'MCP_TOKEN', 'getUiContext('):
            self.assertNotIn(forbidden,text)

    def test_transport_requires_capability_and_safe_closed_metadata(self):
        text=(JAVA/'diagnostics/ServerDiagnosticTransport.java').read_text()
        for required in ('automaticIncidents','X-Vibe-Automatic-Reason','X-Vibe-Incident-ID',
                         'Automatic incident filename receipt unconfirmed','validReason(automaticReason)',
                         'discoveryDeadline.cancel(false)'):
            self.assertIn(required,text)
        bundle=(JAVA/'diagnostics/DiagnosticBundleManager.java').read_text()
        self.assertIn('DiagnosticTextLimit.tail(bytes,MAX_LOG_BYTES)',bundle)

    def test_existing_real_error_and_push_incident_hooks_reused(self):
        player=(JAVA/'video/PlaybackDebugTrap.java').read_text()
        stall=(JAVA/'diagnostics/PushStallDiagnosticRecorder.java').read_text()
        self.assertIn('DiagnosticSessionSpool.checkpoint("playback-" + event)',player)
        self.assertIn('DiagnosticSessionSpool.checkpoint("push-stall-incident")',stall)
        self.assertNotIn('server_diagnostics/automatic_incidents',player)

    def test_physical_gate_is_labelled_no_fault_and_restores_receiver(self):
        text=(ROOT/'scripts/commission_automatic_incident_upload.py').read_text()
        for required in ('--enable-on-pro','automatic_test',"receiver(receiver_original)",
                         "'automatic_incident_uploads':True",'unexpectedPreferenceChanges',
                         'time.monotonic()-first_requested<31'):
            self.assertIn(required,text)
        for forbidden in ('docker restart','player.seek(',"core._request('media.seek'",'AutoAddPolicy'):
            self.assertNotIn(forbidden,text)

if __name__=='__main__':unittest.main()
