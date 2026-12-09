"""Native live-socket behavior plus privacy/ownership/source boundaries."""
import ctypes
from pathlib import Path
import shutil
import socket
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
NATIVE = ROOT/'source/dev/android-shared/src/main/cpp/vibe_socket_probe.c'
JAVA = ROOT/'source/dev/android-shared/src/main/java/opensagetv/vibe/miniclient/android/diagnostics'


class StallProbeContracts(unittest.TestCase):
    def test_native_is_read_only_and_checks_returned_tail_length(self):
        text=NATIVE.read_text()
        for forbidden in ('setsockopt(', 'send(', 'recv(', 'read(', 'write(', 'close(', 'connect('):
            # The exported probe name ends in _read, not a socket read operation.
            self.assertNotIn(forbidden, text.replace('vibe_socket_probe_read(', 'probe('))
        self.assertIn('size>length-offset', text)
        self.assertIn('TCP_INFO', text)
        self.assertIn('SIOCOUTQ', text)
        self.assertIn('FIONREAD', text)

    def test_safe_dup_and_generation_fences_and_no_identifying_network_data(self):
        text=(JAVA/'PushStallEnvironmentSnapshot.java').read_text()
        self.assertIn('Build.VERSION.SDK_INT < 29', text)
        self.assertIn('try (ParcelFileDescriptor duplicate', text)
        self.assertIn('transport.diagnosticSocket(generation) != socket', text)
        for forbidden in ('getSSID(', 'getBSSID(', 'getMacAddress(', 'getHostAddress(',
                          'getDeclaredField(', 'Runtime.getRuntime().exec', 'ProcessBuilder'):
            self.assertNotIn(forbidden, text)
        recorder=(JAVA/'PushStallDiagnosticRecorder.java').read_text()
        self.assertIn('evidence.environment.add', recorder)
        self.assertIn('IO.execute', recorder)
        self.assertIn('socketGeneration', recorder)
        self.assertIn('outputProgress', recorder)


@unittest.skipUnless(shutil.which('cc') and __import__('sys').platform.startswith('linux'),
                     'Live TCP_INFO harness requires the commissioned Linux dev container')
class NativeStallProbeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp=tempfile.TemporaryDirectory(prefix='vibe-stall-probe-')
        library=Path(cls.temp.name)/'probe.so'
        subprocess.run(['cc','-shared','-fPIC','-std=c11','-Wall','-Werror',
                        '-DVIBE_SOCKET_PROBE_TEST',str(NATIVE),'-o',str(library)],check=True)
        cls.library=ctypes.CDLL(str(library))
        cls.probe=cls.library.vibe_socket_probe_read
        cls.probe.argtypes=[ctypes.c_int,ctypes.POINTER(ctypes.c_int64)]
        cls.probe.restype=None

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def test_invalid_fd_is_unavailable_without_inventing_zeroes(self):
        values=(ctypes.c_int64*35)()
        self.probe(-1,values)
        self.assertNotEqual(0,values[0])
        self.assertEqual(-1,values[18])
        self.assertEqual(-1,values[29])

    def test_older_tcp_info_length_never_reads_a_missing_tail(self):
        data=(ctypes.c_ubyte*104)()
        field=self.library.vibe_socket_probe_test_field
        field.argtypes=[ctypes.POINTER(ctypes.c_ubyte),ctypes.c_size_t,ctypes.c_size_t,ctypes.c_size_t]
        field.restype=ctypes.c_int64
        self.assertEqual(-1,field(data,104,128,8))
        self.assertEqual(-1,field(data,104,102,4))
        self.assertEqual(0,field(data,104,100,4))

    def test_live_tcp_queue_and_counters_do_not_consume_bytes_or_close_socket(self):
        with socket.socket() as listener:
            listener.bind(('127.0.0.1',0)); listener.listen(1)
            with socket.create_connection(listener.getsockname(),timeout=3) as client:
                peer,_=listener.accept()
                with peer:
                    payload=b'vibe-stall-read-only'
                    client.sendall(payload)
                    values=(ctypes.c_int64*35)()
                    self.probe(peer.fileno(),values)
                    self.assertEqual(0,values[0]); self.assertEqual(1,values[1])
                    self.assertGreaterEqual(values[29],len(payload))
                    self.assertGreaterEqual(values[20],len(payload))
                    self.assertEqual(payload,peer.recv(len(payload)))
                    peer.sendall(b'still-open')
                    self.assertEqual(b'still-open',client.recv(10))
                    self.probe(peer.fileno(),values)
                    self.assertEqual(0,values[29])


if __name__=='__main__':
    unittest.main()
