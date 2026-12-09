"""Native transport wiring; byte/protocol behavior is covered by JVM socket tests."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
VIDEO = ROOT / 'source/dev/android-shared/src/main/java/opensagetv/vibe/miniclient/android/video'


class NativeContinuousTransportTests(unittest.TestCase):
    def test_each_decoder_family_wraps_existing_caption_and_body_observer(self):
        for folder, name in [('media3', 'Media3'), ('exoplayer2', 'Exo2')]:
            text = (VIDEO / folder / (name + 'MimDirectHttpDataSource.java')).read_text()
            self.assertIn(name + 'OwnedTsDataSource', text)
            self.assertIn('onContinuousTransport', text)
            self.assertIn('TeletextPesProbe', text)
            self.assertIn('HttpMediaCounters', text)
            wrapper = (VIDEO / folder / (name + 'OwnedTsDataSource.java')).read_text()
            self.assertIn('spec.position', wrapper)
            self.assertIn('remaining=spec.length', wrapper)
            self.assertIn('onTransferEnd', wrapper)
            self.assertIn('return delegate.open(spec)', wrapper)

    def test_protocol_has_no_webview_or_encoder_control(self):
        text = (VIDEO / 'OwnedTsInputStream.java').read_text()
        for prohibited in ('WebView', 'ProcessBuilder', '/v1/direct/start', '/v1/direct/rate', 'Authorization'):
            self.assertNotIn(prohibited, text)
        for witness in ('X-Vibe-Epoch', 'X-Vibe-Byte-Start', 'consumed+=n', 'if(httpTaken)throw lost',
                        'catch(ProtocolException strict)', 'setInstanceFollowRedirects(false)'):
            self.assertIn(witness, text)
        self.assertNotIn('java.util.Base64.', text)

    def test_both_progressive_routes_reuse_existing_hls_aac_configuration(self):
        for folder,name in [('media3','Media3'),('exoplayer2','Exo2')]:
            player=(VIDEO/folder/(name+'MediaPlayerImpl.java')).read_text(encoding='utf-8')
            self.assertIn('AacPceHlsExtractorFactory.progressive(httpExtractors,aacProgramConfigStore)',player)
            factory=(VIDEO/folder/'AacPceHlsExtractorFactory.java').read_text(encoding='utf-8')
            self.assertIn('source.init(wrapOutput(output,store))',factory)
            self.assertIn('return source.read(input,seek)',factory)
            self.assertIn('source.seek(position,time)',factory)

    def test_settings_use_one_catalog_and_restore_hls_default(self):
        shared = ROOT / 'source/dev/android-shared/src/main'
        catalog = (shared / 'java/opensagetv/vibe/miniclient/android/ui/settings/PlaybackSettingCatalog.java').read_text()
        self.assertIn('mim_direct_delivery', catalog)
        xml = (shared / 'res/xml/transcoding_prefs.xml').read_text()
        self.assertEqual(1, xml.count('android:key="mim_direct/delivery"'))
        defaults = (shared / 'java/opensagetv/vibe/miniclient/android/ui/settings/SettingsDefaults.java').read_text()
        self.assertIn('PlaybackSettingCatalog.DELIVERY', defaults)

    def test_no_playlist_clock_or_unqualified_handover_for_continuous_ts(self):
        text = (VIDEO / 'MimDirectSessionClient.java').read_text()
        self.assertIn('"hls".equals(delivery)&&hlsSelected', text)
        self.assertIn('"hls".equals(delivery)&&responsiveHlsActive', text)
        self.assertIn('if(!"hls".equals(delivery))return false', text)
        self.assertIn('activeMediaUrl.equals(mediaUrl)', text)
        self.assertIn('continuousTsRevision', text)
        self.assertIn('continuousTsPort', text)
        self.assertIn('state="unsupported_native_delivery"', text)
        self.assertLess(text.index('if(!supportsDelivery('),text.index('if (!supportsMode('))
        lifecycle=(ROOT/'source/dev/android-shared/src/main/java/opensagetv/vibe/miniclient/android/UIActivityLifeCycleHandler.java').read_text()
        self.assertIn('throw new IOException(outputError)',lifecycle)
        self.assertNotIn('throw new IllegalStateException(outputError)',lifecycle)
        self.assertIn('Playback configuration refused: {}',lifecycle)


if __name__ == '__main__':
    unittest.main()
