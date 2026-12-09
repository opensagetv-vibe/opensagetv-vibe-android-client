import unittest
from sagetv_dev_mcp.adb import normalize_streaming_config

class StreamingSelectionTests(unittest.TestCase):
    def test_new_route_is_not_an_alias_for_fixed_or_push(self):
        for value in ('transcoded_push','Transcoded Push',' TRANSCODED_PUSH '):
            self.assertEqual('transcoded_push',normalize_streaming_config(value))
        self.assertEqual('dynamic',normalize_streaming_config('push'))
        self.assertEqual('dynamic',normalize_streaming_config('dynamic'))
        self.assertEqual('fixed',normalize_streaming_config('fixed'))
        self.assertEqual('pull',normalize_streaming_config('pull'))

    def test_unknown_modes_are_still_rejected_before_mutation(self):
        with self.assertRaises(ValueError):normalize_streaming_config('transcoded_pull_guess')

if __name__=='__main__':unittest.main()
