from pathlib import Path
import unittest
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
MAIN=ROOT/'source/dev/android-shared/src/main'
JAVA=MAIN/'java/opensagetv/vibe/miniclient/android'
A='{http://schemas.android.com/apk/res/android}'

class BufferSettingsTests(unittest.TestCase):
    def test_owned_device_gate_requires_matching_power_scope_and_real_restore(self):
        source=(ROOT/'scripts/test-buffer-settings-device.py').read_text()
        self.assertIn("'automated').get('restored')",source)
        self.assertNotIn("not bool(awake.end",source)
        ramp=(ROOT/'scripts/mcp_adaptive_ramp_gate.py').read_text()
        self.assertIn("awake.end(a.serial,power,'automated')",ramp)
        self.assertIn("r.get('powerRestore',{}).get('restored')",ramp)
        paths=(ROOT/'scripts/mcp_other_path_latency_test.py').read_text()
        self.assertRegex(paths, r"task in \('TRANSPORT-027', 'SETTINGS-006'(?:, '[A-Z]+-\d+')*\)")
        self.assertIn("row['bufferSettings'] = configure_buffer_ui(mode)",paths)
        self.assertIn("report.get('powerRestore', {}).get('restored')",paths)
        self.assertNotIn("config.update(playback_buffer_target_seconds",paths)
    def test_missing_preferences_match_web_defaults_without_migration(self):
        rows={n.get(A+'key'):n for n in ET.parse(MAIN/'res/xml/prefs.xml').iter() if n.get(A+'key')}
        for key,value in [('playback_buffer_target_seconds','30'),('playback_startup_segments','0'),('unified_graphics_surfaces','true')]:
            self.assertEqual(value,rows[key].get(A+'defaultValue'))
        self.assertEqual('Buffer Profile',rows['playback_buffer_preset'].get(A+'title'))
        self.assertEqual('balanced',rows['playback_buffer_preset'].get(A+'defaultValue'))
        catalog=(JAVA/'ui/settings/PlaybackSettingCatalog.java').read_text()
        for token in ['BUFFER_TARGET','STARTUP_SEGMENTS']:
            definition=catalog.split('Definition '+token+'=',1)[1].split(';',1)[0]
            self.assertIn('Timing.NEXT,Capability.EXO,false',definition)
        binder=(JAVA/'ui/settings/PlaybackSettingPreferences.java').read_text()
        self.assertIn('value==null?definition.defaultValue:String.valueOf(value)',binder)

    def test_both_delegates_capture_and_apply_real_target(self):
        for folder,name in [('media3','Media3'),('exoplayer2','Exo2')]:
            source=(JAVA/f'video/{folder}/{name}MediaPlayerImpl.java').read_text()
            self.assertIn('bufferTargetMs = opensagetv.vibe.miniclient.android.video.PlaybackBufferPolicy.targetMs(',source)
            self.assertIn('Keys.playback_buffer_target_seconds, "30"',source)
            self.assertIn('Keys.playback_startup_segments, "0"',source)
            self.assertGreaterEqual(source.count('bufferTargetMs,'),3)
            helper=source.split('private int configuredStartBufferMs()',1)[1].split('\n    }',1)[0]
            self.assertIn('ownsResponsiveHls(this)',helper)
            self.assertIn('bufferProfile, startupSegments',helper)
            self.assertIn('DvdPushLoadControl.MAX_BUFFER_MS' if folder=='media3' else 'lastUri.startsWith("push:dvd")',source)

    def test_target_choices_are_shared_and_do_not_rename_profile_values(self):
        arrays={n.get('name'):[c.text for c in n] for n in ET.parse(MAIN/'res/values/playback_settings_arrays.xml').getroot()}
        self.assertEqual(['30','50','60','90','180','300','600'],arrays['values_playback_buffer_target'])
        self.assertEqual([str(n) for n in range(11)],arrays['values_playback_startup_segments'])
        self.assertEqual(['low_latency','balanced','resilient'],arrays['values_playback_buffer_preset'])
        menu=(JAVA/'ActivePlayerAdjustmentsDialog.java').read_text()
        for key in ['BUFFER_TARGET','STARTUP_SEGMENTS']:
            self.assertIn('chooseSavedPlaybackDefault(PlaybackSettingCatalog.'+key+')',menu)
        self.assertIn('continuous streams have no segments',menu)

if __name__=='__main__':unittest.main()
