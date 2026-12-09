import importlib.util
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('field_ids',ROOT/'scripts/analyze_field_id_capture.py')
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)


def frames(ids,woven=False):
    out=bytearray()
    for n in ids:
        for y in range(40):
            for x in range(64):
                value=n+(y%2 if woven else 0)
                out.append(255 if value&(1<<(x//8)) else 0)
    return bytes(out)


class FieldIds(unittest.TestCase):
    def test_pal_square_pixel_fixture_uses_its_own_measured_rectangle(self):
        self.assertEqual((842,40,219,40,[219,24,842,672]),module.PRESETS['720-pal'])
        self.assertNotEqual(module.PRESETS['720'],module.PRESETS['720-pal'])
    def test_each_original_field_including_wrap(self):
        ids=list(range(248,256))+list(range(12))
        result=module.field_id_metrics(frames(ids),64,40)
        self.assertEqual(ids,result['fieldIds']);self.assertEqual(1,result['successiveFieldFraction'])
        self.assertEqual(0,result['medianBitZeroVerticalIqr'])

    def test_frame_mode_repeated_by_sixty_hz_capture_is_not_full_field_output(self):
        ids=[v for n in range(12) for v in (n*2,n*2)]
        result=module.field_id_metrics(frames(ids),64,40)
        self.assertEqual(12,result['uniqueIds']);self.assertEqual(0,result['oddIds'])
        self.assertEqual(0,result['successiveFieldFraction'])
        self.assertEqual({'0','2'},set(result['transitionHistogram']))

    def test_off_negative_control_retains_vertical_band_contrast(self):
        result=module.field_id_metrics(frames(range(0,24,2),woven=True),64,40)
        self.assertGreater(result['medianBitZeroVerticalIqr'],64)

    def test_malformed_or_black_static_capture_does_not_imply_motion(self):
        with self.assertRaises(ValueError):module.field_id_metrics(b'incomplete',64,40)
        result=module.field_id_metrics(frames([0]*12),64,40)
        self.assertEqual(1,result['uniqueIds']);self.assertEqual(0,result['changedFraction'])


if __name__=='__main__':unittest.main()
