import sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
import push_network_gate as gate

class PushGateMount(unittest.TestCase):
    def test_native_and_reusable_container_layout(self):
        for name in ('opensagetv-vibe-WebClient-Plugin','web-client-plugin'):
            with self.subTest(name=name),tempfile.TemporaryDirectory() as directory:
                parent=Path(directory);source=parent/name/'scripts/commission-mobile.py'
                source.parent.mkdir(parents=True);source.write_text('# fixture')
                self.assertEqual(gate.commission_path(parent),source)
    def test_missing_mount_is_not_a_guessed_installer(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(FileNotFoundError):gate.commission_path(Path(directory))

if __name__=='__main__':unittest.main()
