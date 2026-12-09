"""Native RX5500 qualification has separate host/task/alias and GPU witnesses."""
import ast
import os
from pathlib import Path
import sys
import subprocess
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from transcoded_latency_evidence import qualified_target,qualified_other_target,qualified_processing
SOURCE=(ROOT/'scripts/mcp_transcoded_latency_test.py').read_text()
TREE=ast.parse(SOURCE)


class NativeAmdLinuxScope(unittest.TestCase):
    def test_network_driver_rejects_cross_host_task_and_policy_before_io(self):
        script=ROOT/'scripts/direct_network_reverse_gate.py'
        for arguments,message in (
            (['--run-non-pro-amd-linux225','--task','TRANSPORT-044','--remote-parity','2000'],'Native AMD requires isolated044'),
            (['--run-non-pro-amd-linux225','--task','TRANSPORT-031','--remote-parity','800'],'Native AMD requires isolated044'),
            (['--run-non-pro-ubuntu225','--task','TRANSPORT-044','--remote-parity','800'],'Native044 requires its explicit AMD'),
            (['--run-non-pro-stock232','--remote-parity','800','--native-runtime'],'Native runtime requires exact044'),
            (['--run-non-pro-amd-linux225','--task','TRANSPORT-044','--remote-parity','800','--player','exoplayer'],'Native AMD requires isolated044'),
            (['--run-non-pro-amd-linux225','--run-non-pro-stock232','--task','TRANSPORT-044','--remote-parity','800'],'Choose one explicit'),
        ):
            result=subprocess.run([sys.executable,str(script),*arguments],capture_output=True,text=True)
            self.assertNotEqual(result.returncode,0)
            self.assertIn(message,result.stderr)
        source=script.read_text()
        for marker in ("cfg.get('qualification_profile')=='amd-linux225'",'LATENCY_GPU_BACKEND=vaapi',
                       "if args.native_runtime:command[2:2]=['-e','LATENCY_RUNTIME=1']",
                       "'.sagetv-gpu-stock/protected.sha256' if amd", "result['networkPolicyUnchanged']", "result['listenerRetired']"):
            self.assertIn(marker,source)
        self.assertLess(source.index("if data.get('ready'):"),source.index('child=subprocess.Popen(command'))
        self.assertIn('LATENCY_REMOTE requires the already-ready bounded reverse shaper',SOURCE)
        self.assertIn("for phase in ('Pressure','Recovery'):",source)
        self.assertIn("if amd and args.native_runtime and 'nativeIdentityProof' not in result",source)

    def test_host_task_alias_all_required_before_device_access(self):
        node=next(n for n in TREE.body if isinstance(n,ast.Assign) and any(isinstance(v,ast.Name) and v.id=='GPUAMDLINUX' for v in n.targets))
        code=compile(ast.Expression(node.value),'<native-amd-scope>','eval')
        for host,task,alias,wanted in (
            ('192.168.10.225','TRANSPORT-044','ubuntu_amd',True),
            ('192.168.10.225','TRANSPORT-031','ubuntu_amd',False),
            ('192.168.10.225','TRANSPORT-044','ubuntu_gpu',False),
            ('192.168.10.232','TRANSPORT-044','ubuntu_amd',False),
            ('192.168.10.172','TRANSPORT-044','ubuntu_amd',False),
        ):
            with patch.dict(os.environ,{'SAGETV_TEST_SERVER_ALIAS':alias}):
                self.assertEqual(bool(eval(code,dict(os=os,SERVER=host,TASK=task))),wanted)
        self.assertLess(SOURCE.index("if TASK=='TRANSPORT-044' and not GPUAMDLINUX"),SOURCE.index('a.connect()'))

    def test_target_remains_exact_non_pro(self):
        self.assertTrue(qualified_target('firetv-non-pro','n','n','192.168.10.225','TRANSPORT-044'))
        for device,serial,host in (('firetv-pro','n','192.168.10.225'),('firetv-non-pro','other','192.168.10.225'),('firetv-non-pro','n','192.168.10.232')):
            self.assertFalse(qualified_target(device,serial,'n',host,'TRANSPORT-044'))
        self.assertTrue(qualified_other_target('192.168.10.225','TRANSPORT-044','push,pull,fixed,copy,direct,hls,smb'))
        self.assertFalse(qualified_other_target('192.168.10.232','TRANSPORT-044','push'))
        self.assertFalse(qualified_other_target('192.168.10.225','TRANSPORT-044','fixed,fixed'))
        self.assertTrue(qualified_processing('TRANSPORT-044','transcode'))

    def test_actual_device_encoder_and_rate_identity_are_not_defaulted(self):
        for witness in ("cfg.get('qualification_profile')=='amd-linux225'", "'/dev/dri/renderD129' in job.get('encoderCommand','')", "'-c:v h264_vaapi' in command", "'deinterlace_vaapi=' in command", "after['encoderProcessIdentity']==producer['encoderProcessIdentity']"):
            self.assertIn(witness,SOURCE)
        self.assertIn("else:assert 'yadif_cuda=' in command",SOURCE)
        self.assertIn("GPU225=SERVER=='192.168.10.225' and TASK in ('TRANSPORT-031','TRANSPORT-032','TRANSPORT-033','TRANSPORT-034')",SOURCE)

    def test_remote_native_identity_is_fenced_on_each_side_of_ordered_seek(self):
        self.assertIn("row['remote']['nativeEncoderAfterPressure']==row['remote']['nativeEncoderBeforePressure']",SOURCE)
        self.assertIn("row['remote']['nativeEncoderAfterRecovery']==row['remote']['nativeEncoderBeforeRecovery']",SOURCE)
        self.assertIn("assert '-sagetv_runtime_rate 1' in row['gpuProducerAtStart']['encoderCommand']",SOURCE)


if __name__=='__main__':unittest.main()
