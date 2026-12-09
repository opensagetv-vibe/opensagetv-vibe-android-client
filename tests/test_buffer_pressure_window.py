from pathlib import Path
import unittest

JAVA = Path(__file__).resolve().parents[1] / 'source/dev/android-shared/src/main/java/opensagetv/vibe/miniclient/android/video'


class BufferPressureWindowContracts(unittest.TestCase):
    def test_backend_callbacks_forward_owned_observed_events(self):
        base = (JAVA / 'BaseMediaPlayerImpl.java').read_text()
        self.assertIn('mimDirectController().observeBuffering(this,buffering,', base)
        self.assertIn('mimQualityBuffering.adaptationReady(SystemClock.elapsedRealtime())', base)

    def test_hls_reports_events_not_ten_second_recency(self):
        owner = (JAVA / 'MimDirectSessionClient.java').read_text()
        self.assertIn('pressure=bufferPressure.report(eligible)', owner)
        self.assertIn('&buffering="+pressure+', owner)
        self.assertNotIn('&buffering="+recentlyBuffering+', owner)
        self.assertGreaterEqual(owner.count('bufferPressure.reset()'), 5)

    def test_push_keeps_event_until_accepted_window_and_resets_generation(self):
        push = (JAVA / 'ContinuousPushClient.java').read_text()
        observe = push.split('public void observe(', 1)[1]
        self.assertLess(observe.index('owner!=playbackOwner'), observe.index('pressure.report(eligible)'))
        self.assertLess(observe.index('token.isEmpty()||busy'), observe.index('pressure.report(eligible)'))
        self.assertIn('&buffering="+pressureObserved+', push)
        self.assertGreaterEqual(push.count('pressure.reset()'), 3)


if __name__ == '__main__':
    unittest.main()
