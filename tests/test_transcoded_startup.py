from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
JAVA = ROOT / 'source/dev/android-shared/src/main/java/opensagetv/vibe/miniclient/android/video'

class TranscodedStartupTests(unittest.TestCase):
    def test_continuous_startup_is_separate_from_playlist_clock_and_seek(self):
        for folder, name in [('media3', 'Media3'), ('exoplayer2', 'Exo2')]:
            text = (JAVA / folder / (name + 'MediaPlayerImpl.java')).read_text()
            load = text.split('else if (MiniclientApplication.get().getMimDirectSession().ownsResponsiveDelivery(this)', 1)[1]
            self.assertIn('configuredStartBufferMs()', load)
            helper = text.split('private int configuredStartBufferMs()', 1)[1].split('\n    }', 1)[0]
            self.assertIn('HlsPlaybackPolicy.startBufferMs(', helper)
            self.assertIn('ownsResponsiveDelivery(this)', helper)
            self.assertIn('PlaybackBufferPolicy.startMs(', helper)
            self.assertIn('ownsResponsiveHls(this)', text)
        controller = (JAVA / 'MimDirectSessionClient.java').read_text()
        self.assertIn('return "hls".equals(delivery)&&responsiveHlsActive', controller)

    def test_both_hls_backends_use_actual_window_and_keep_replacement_fallback(self):
        for folder, name in [('media3', 'Media3'), ('exoplayer2', 'Exo2')]:
            text = (JAVA / folder / (name + 'MediaPlayerImpl.java')).read_text()
            self.assertIn('HlsBufferedSeekPolicy.localForwardTarget(', text)
            self.assertIn('expected.getCurrentPosition(), expected.getBufferedPosition()', text)
            self.assertIn('beginRetainedHlsSeek(timeInMS)', text)
            self.assertIn(name + 'MediaPlayerImpl.super.seek(timeInMS)', text)
        base = (JAVA / 'BaseMediaPlayerImpl.java').read_text()
        body = base.split('protected final boolean canRetainBufferedHlsSeek()', 1)[1].split('protected final long mimDirectSourceOriginMs()', 1)[0]
        for witness in ('!seekPending', 'TeletextSubtitleEngine.services().length == 0', 'ownsCompletedResponsiveHls', '!mimDirectController().qualityPending', '!mimDirectController().qualityClockHeld'):
            self.assertIn(witness, body)

    def test_both_supported_decoder_families_keep_buffer_ceiling(self):
        for folder, name in [('media3', 'Media3'), ('exoplayer2', 'Exo2')]:
            text = (JAVA / folder / (name + 'MediaPlayerImpl.java')).read_text()
            body = text.split('TranscodedStartupPolicy.applies(', 1)[1].split('else if', 1)[0]
            for expected in ('DefaultLoadControl.DEFAULT_MIN_BUFFER_MS',
                             'bufferTargetMs',
                             'TranscodedStartupPolicy.playbackMs()',
                             'TranscodedStartupPolicy.rebufferMs()'):
                self.assertIn(expected, body)

    def test_phase_markers_do_not_wait_or_poll(self):
        text = (JAVA / 'BaseMediaPlayerImpl.java').read_text()
        for phase in ('transcode_open_provider_begin', 'transcode_open_provider_return',
                      'direct_seek_provider_begin', 'direct_seek_provider_return',
                      'direct_seek_backend_begin', 'direct_seek_backend_return'):
            self.assertEqual(1, text.count('"' + phase + '"'))

    def test_http_startup_observation_is_bounded_and_does_not_tune_timeouts(self):
        policy = (JAVA / 'HttpStartupTiming.java').read_text()
        self.assertIn('count.get() >= 8', policy)
        for folder, name in [('media3', 'Media3'), ('exoplayer2', 'Exo2')]:
            source = (JAVA / folder / (name + 'MimDirectHttpDataSource.java')).read_text()
            self.assertIn('startupTiming=timing', source)
            self.assertIn('finishStartup("open-error")', source)
            self.assertNotIn('setReadTimeoutMs', source)
            self.assertNotIn('setConnectTimeoutMs', source)
            backend = (JAVA / folder / (name + 'MediaPlayerImpl.java')).read_text()
            self.assertIn('onStartupTransfer(String detail){context.runOnUiThread(', backend)

    def test_json_control_disconnects_on_error_without_forcing_connection_close(self):
        control = (JAVA / 'MimDirectSessionClient.java').read_text()
        self.assertNotIn('setRequestProperty("Connection", "close")', control)
        self.assertIn('finally { connection.disconnect(); }', control)
        for folder, name in [('media3', 'Media3'), ('exoplayer2', 'Exo2')]:
            media = (JAVA / folder / (name + 'MimDirectHttpDataSource.java')).read_text()
            self.assertNotIn('"Connection", "close"', media)

if __name__ == '__main__':
    unittest.main()
