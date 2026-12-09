"""Keep the stock wire alias outside saved settings and modern owned routes."""
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]/'source/dev'

class StockFixedAudioCodecBoundary(unittest.TestCase):
    def test_only_the_legacy_fixed_wire_request_maps_the_selected_codec(self):
        source=(ROOT/'core/src/main/java/opensagetv/vibe/miniclient/MiniClientConnection.java').read_text()
        call='StockFixedAudioCodec.encoder(client.properties().getFixedEncodingAudioCodec())'
        self.assertEqual(source.count(call),1)
        before=source[:source.index(call)]
        self.assertGreater(before.rfind('else if (StreamingModePolicy.isFixed('),before.rfind('else if (isMimDirectTransportActive())'))
        self.assertLess(before.rfind('propVal=client.getContinuousPushFormat();'),before.rfind('else if (StreamingModePolicy.isFixed('))

    def test_saved_default_and_modern_requests_keep_aac(self):
        prefs=(ROOT/'android-shared/src/main/java/opensagetv/vibe/miniclient/android/prefs/AndroidPrefStore.java').read_text()
        self.assertIn('FIXED_ENCODING_AUDIO_CODEC_DEFAULT = "aac"',prefs)
        for name in ('ContinuousPushClient.java','MimOutputSettings.java','MimDirectSessionClient.java'):
            source=(ROOT/'android-shared/src/main/java/opensagetv/vibe/miniclient/android/video'/name).read_text()
            self.assertNotIn('StockFixedAudioCodec',source)
            self.assertNotIn('libfaac',source)

if __name__=='__main__':unittest.main()
