import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from push_network_proxy import media_kind,Budget,CLIENT
class PushNetworkProxyTests(unittest.TestCase):
 def test_exact_media_is_shaped_but_ui_and_reconnect_are_not(self):
  self.assertTrue(media_kind(b'\x01'+CLIENT+b'\x01'))
  for kind in (0,5):self.assertFalse(media_kind(b'\x01'+CLIENT+bytes([kind])))
 def test_foreign_partial_or_other_protocol_is_refused(self):
  for header in (b'',b'\x01'+CLIENT,b'\x00'+CLIENT+b'\x01',b'\x01'+b'000000'+b'\x01',b'\x01'+CLIENT+b'\x02'):
   with self.assertRaises(ValueError):media_kind(header)
 def test_closed_budget_counts_real_bytes_and_only_restores_capacity(self):
  b=Budget(800);self.assertGreater(b.delay(10000),.09);self.assertEqual(10000,b.bytes[800])
  b.change(12000);self.assertLess(b.delay(1000),.01)
  with self.assertRaises(ValueError):b.change(1)
  with self.assertRaises(ValueError):Budget(1)
if __name__=='__main__':unittest.main()
