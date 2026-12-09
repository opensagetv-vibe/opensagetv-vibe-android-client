"""Independent continuous stock-transport opt-in; never a renamed HLS session."""
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
JAVA=ROOT/'source/dev/android-shared/src/main/java/opensagetv/vibe/miniclient/android'

class TranscodedPushBoundaries(unittest.TestCase):
    def test_server_flush_reopens_only_ordinary_push_eof_capacity(self):
        for backend, name in (('media3','Media3'),('exoplayer2','Exo2')):
            text=(JAVA/('video/'+backend+'/'+name+'MediaPlayerImpl.java')).read_text(encoding='utf-8')
            flush=text.split('public synchronized void flush()',1)[1].split('protected void setupPlayer',1)[0]
            reset=flush.split('if (!dvdPushMode && player != null && !errorState',1)[1]
            reset=reset.split('final PlaybackSessionController.Token session',1)[0]
            self.assertIn('(eos || state == EOS_STATE)',reset)
            self.assertIn('eos = false;',reset)
            self.assertIn('state = playRequested ? PLAY_STATE : PAUSE_STATE;',reset)
            self.assertIn('push_flush_reopen_ended_capacity',reset)
            self.assertLess(flush.index('if (!pushMode)'),flush.index('push_flush_reopen_ended_capacity'))
            self.assertLess(flush.index('push_flush_reopen_ended_capacity'),flush.index('super.flush();',flush.index('push_flush_reopen_ended_capacity')))

    def test_independent_preference_and_no_default_migration(self):
        arrays=ET.parse(ROOT/'source/dev/android-shared/src/main/res/values/arrays.xml').getroot()
        values=[n.text for n in arrays.find("string-array[@name='entryvalues_list_streaming_mode_preference']")]
        labels=[n.text for n in arrays.find("string-array[@name='entries_list_streaming_mode_preference']")]
        self.assertEqual(len(values),len(labels))
        self.assertEqual('Transcoded Push (Experimental)',labels[values.index('transcoded_push')])
        prefs=(JAVA/'prefs/AndroidPrefStore.java').read_text(encoding='utf-8')
        self.assertIn('STREAMING_MODE_DEFAULT = "dynamic"',prefs)
        self.assertEqual(3,prefs.count('isTranscodedPush(getStreamingMode())'))

    def test_owned_hls_session_is_bypassed_before_any_http_or_token(self):
        text=(JAVA/'video/MimDirectSessionClient.java').read_text(encoding='utf-8')
        branch=text.split('if (opensagetv.vibe.miniclient.StreamingModePolicy.isTranscodedPush',1)[1].split('final String selection',1)[0]
        self.assertIn('transcoded_push_stock_owned',branch)
        self.assertIn('return MimDirectTransportPolicy.OFF',branch)
        self.assertIn('requires an explicit audio codec',branch)
        self.assertNotIn('request("GET"',branch)

    def test_both_menus_explain_unqualified_adaptation_and_encoder_controls(self):
        catalog=(JAVA/'ui/settings/PlaybackSettingCatalog.java').read_text(encoding='utf-8')
        self.assertIn('pushAdjustmentValues()',catalog)
        self.assertIn('new String[]{"off","in_place"}',catalog)
        self.assertIn('Stock launcher selects the server encoder',catalog)
        for path in ('ui/settings/FixedTranscodingFragment.java','ActivePlayerAdjustmentsDialog.java'):
            self.assertIn('PlaybackSettingCatalog.fixedUnavailable(', (JAVA/path).read_text(encoding='utf-8'))

    def test_legacy_negotiation_cannot_reuse_owned_transcode(self):
        connection=(ROOT/'source/dev/core/src/main/java/opensagetv/vibe/miniclient/MiniClientConnection.java').read_text(encoding='utf-8')
        self.assertEqual(6,connection.count('StreamingModePolicy.isFixed(client.properties().getStreamingMode())'))
        policy=(ROOT/'source/dev/core/src/main/java/opensagetv/vibe/miniclient/video/PushBufferSeekPolicy.java').read_text(encoding='utf-8')
        self.assertIn('StreamingModePolicy.isFixed(mode)',policy)
        captions=(JAVA/'video/FixedCaptionSideChannelClient.java').read_text(encoding='utf-8')
        self.assertIn('StreamingModePolicy.isFixed(preferences.getStreamingMode())',captions)

if __name__=='__main__':unittest.main()
