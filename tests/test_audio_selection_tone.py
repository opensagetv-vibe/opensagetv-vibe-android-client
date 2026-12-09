import importlib.util
from pathlib import Path
import unittest
import numpy as np

spec=importlib.util.spec_from_file_location('tone',Path(__file__).resolve().parents[1]/'scripts/analyze_audio_selection_tone.py')
tone=importlib.util.module_from_spec(spec);spec.loader.exec_module(tone)


class AudioSelectionToneTests(unittest.TestCase):
    def test_tones_are_distinct_and_wrong_track_or_silence_fail(self):
        t=np.arange(96000)/48000
        for frequency in (440,1000):
            samples=.1*np.sin(2*np.pi*frequency*t)
            self.assertTrue(tone.measure(samples,frequency)['passed'])
            self.assertFalse(tone.measure(samples,1000 if frequency==440 else 440)['passed'])
        self.assertFalse(tone.measure(np.zeros(96000),440)['passed'])

    def test_mixed_tracks_and_unbounded_samples_cannot_pass(self):
        t=np.arange(96000)/48000
        both=.1*np.sin(2*np.pi*440*t)+.1*np.sin(2*np.pi*1000*t)
        self.assertFalse(tone.measure(both,440)['passed'])
        with self.assertRaises(ValueError):tone.measure(np.ones(10),440)


if __name__=='__main__':unittest.main()
