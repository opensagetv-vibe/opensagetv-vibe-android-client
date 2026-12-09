"""Offline exact AMD/native test scope; no device/network operations."""
import ast
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from transcoded_latency_evidence import qualified_target,qualified_other_target
source=(Path(__file__).resolve().parents[1]/'scripts/mcp_transcoded_latency_test.py').read_text()
tree=ast.parse(source)

class AmdScope(unittest.TestCase):
    def test_scaled_growing_is_only_exact_wsl_hls_with_real_recording(self):
        branch=next(n for n in ast.walk(tree) if isinstance(n,ast.If) and n.body and isinstance(n.body[0],ast.Assert) and getattr(n.body[0].msg,'value','')=='Exact scaled WSL040 growing case only')
        expression=compile(ast.Expression(branch.body[0].test),'<scaled-growing-scope>','eval')
        def accepted(job='a'*32,wsl=True,mode='hls',resolution='D1'):
            return bool(eval(expression,dict(GROWING_JOB=job,GPUAMDWSL=wsl,mode=mode,os=SimpleNamespace(environ={'LATENCY_GROWING_RESOLUTION':resolution}))))
        self.assertTrue(accepted())
        for changes in (dict(job=''),dict(wsl=False),dict(mode='transcoded_push'),dict(resolution='SOURCE')):
            self.assertFalse(accepted(**changes))

    def test_reduced_rate_physical_caption_capture_is_scoped(self):
        guard=next(n for n in tree.body if isinstance(n,ast.Assert) and 'Physical reduced-rate' in str(getattr(n.msg,'value','')))
        expr=compile(ast.Expression(guard.test),'<caption-scope>','eval')
        def accepted(wsl=True,remote='800',mode='hls'):
            return bool(eval(expr,dict(REMOTE_CAPTURE=True,GPUAMDLINUX=False,GPUAMDWSL=wsl,REMOTE=remote,os=SimpleNamespace(environ={'LATENCY_MODES':mode}))))
        self.assertTrue(accepted())
        for change in (dict(wsl=False),dict(remote='2000'),dict(mode='transcoded_push')):
            self.assertFalse(accepted(**change))
    def test_forced_resize_is_only_affected_wsl_modes(self):
        other=ast.parse((Path(__file__).resolve().parents[1]/'scripts/mcp_other_path_latency_test.py').read_text())
        guard=next(n for n in other.body if isinstance(n,ast.Assert) and 'Forced size' in str(getattr(n.msg,'value','')))
        expr=compile(ast.Expression(guard.test),'<resize-scope>','eval')
        def accepted(wsl=True,mode='fixed,direct,hls',provider=True,size='D1'):
            return bool(eval(expr,dict(FORCED_RESOLUTION=size,AMD_WSL=wsl,NO_PROVIDER=not provider,os=SimpleNamespace(environ={'PATH_LATENCY_MODES':mode}))))
        self.assertTrue(accepted())
        for change in (dict(wsl=False),dict(mode='push'),dict(provider=False),dict(size='OTHER')):
            self.assertFalse(accepted(**change))
    def test_ordinary_paths_keep_exact_amd_enrollment(self):
        self.assertTrue(qualified_other_target('192.168.10.176','TRANSPORT-040','push,pull,fixed,copy,direct,hls,smb'))
        for host,modes in [('192.168.10.185','fixed'),('192.168.10.226','push'),('192.168.10.175','copy'),('192.168.10.176','fixed,fixed'),('192.168.10.176','unknown')]:
            self.assertFalse(qualified_other_target(host,'TRANSPORT-040',modes))

    def test_ordinary_wsl_source_and_encoder_never_inherit_native_windows(self):
        other=(Path(__file__).resolve().parents[1]/'scripts/mcp_other_path_latency_test.py').read_text()
        self.assertIn("AMD_WSL=task=='TRANSPORT-040' and SERVER=='192.168.10.176'",other)
        self.assertIn("in ('windows_amd','windows_amd_wsl')",other)
        self.assertIn("and not AMD_WSL else '/var/media/",other)
        self.assertIn("mim_direct_hardware_backend='vaapi' if AMD_WSL else 'amf'",other)
        self.assertIn("if AMD_WSL:",other)
        self.assertIn("cfg['server_platform']=='linux-wsl2'",other)
        self.assertIn("assert not listeners,'Disabled Linux provider still listens'",other)
        self.assertIn("plugin_id='sagetvffmpegpluginlinux' if AMD_WSL else 'sagetvffmpegpluginwinx64'",other)
    def test_exact_address_device_task(self):
        self.assertTrue(qualified_target('firetv-non-pro','device','device','192.168.10.176','TRANSPORT-040'))
        for host in ('192.168.10.175','192.168.10.185','192.168.10.226','192.168.10.232'):
            self.assertFalse(qualified_target('firetv-non-pro','device','device',host,'TRANSPORT-040'))
        self.assertFalse(qualified_target('firetv-pro','device','device','192.168.10.176','TRANSPORT-040'))
        self.assertFalse(qualified_target('firetv-non-pro','other','device','192.168.10.176','TRANSPORT-040'))

    def test_alias_is_native_not_wsl(self):
        node=next(n for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='GPUAMD' for t in n.targets))
        expression=compile(ast.Expression(node.value),'<amd-enrollment>','eval')
        def run(host,task,alias):return eval(expression,{'SERVER':host,'TASK':task,'os':SimpleNamespace(environ={'SAGETV_TEST_SERVER_ALIAS':alias})})
        self.assertTrue(run('192.168.10.176','TRANSPORT-040','windows_amd'))
        for change in [('192.168.10.226','TRANSPORT-040','windows_amd'),('192.168.10.176','TRANSPORT-039','windows_amd'),('192.168.10.176','TRANSPORT-040','windows_amd_wsl')]:
            self.assertFalse(run(*change))

    def test_unsupported_inplace_cannot_be_qualified_by_switch(self):
        self.assertIn("assert not GPUAMD or AMF_RUNTIME or not any(os.environ.get(k)=='1'",source)
        self.assertIn("'LATENCY_RUNTIME','LATENCY_SITE_OFF','LATENCY_FILTER_MATRIX'",source)
        self.assertIn("if TASK=='TRANSPORT-040' and not (GPUAMD or GPUAMDWSL):raise SystemExit",source)
        self.assertIn("if GPUAMD:r['explicitHardwareBackend']=a.set_player_config(mim_direct_hardware_backend='amf')",source)

    def test_source_replacement_uses_native_fixture_only_for_native_scopes(self):
        call=next(n for n in ast.walk(tree) if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and n.func.attr=='resolve_exact_path' and n.args and isinstance(n.args[0],ast.IfExp) and isinstance(n.args[0].body,ast.Constant) and 'VibeCaptionTest-' in str(n.args[0].body.value))
        expression=compile(ast.Expression(call.args[0]),'<source-switch-fixture>','eval')
        for intel,amd in ((True,False),(False,True)):
            self.assertEqual(eval(expression,{'NATIVE_WINDOWS':intel or amd}),r'V:\OpenSageTV_Vibe_Tests\VibeCaptionTest-1080i-CEA608-90s-2s.ts')
        self.assertEqual(eval(expression,{'NATIVE_WINDOWS':False}),'/var/media/OpenSageTV_Vibe_Tests/VibeCaptionTest-1080i-CEA608-90s-2s.ts')

    def test_amd_push_keeps_same_clock_frame_measurement(self):
        self.assertIn('if FENCED_TRACE and (ownedDirect or NATIVE_WINDOWS or GPUAMDWSL or GPUAMDLINUX or GPUNV172WSL):',source)

    def test_wsl_amd_never_uses_the_native_observer_or_nvidia_default(self):
        node=next(n for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='GPUAMDWSL' for t in n.targets))
        expression=compile(ast.Expression(node.value),'<amd-wsl-enrollment>','eval')
        def run(host,task,alias):return eval(expression,{'SERVER':host,'TASK':task,'os':SimpleNamespace(environ={'SAGETV_TEST_SERVER_ALIAS':alias})})
        self.assertTrue(run('192.168.10.176','TRANSPORT-040','windows_amd_wsl'))
        for values in (('192.168.10.226','TRANSPORT-040','windows_amd_wsl'),('192.168.10.176','TRANSPORT-040','windows_amd'),('192.168.10.176','TRANSPORT-038','windows_amd_wsl')):
            self.assertFalse(run(*values))
        self.assertIn("if GPUAMDWSL:assert EXPECTED_BACKEND=='vaapi'",source)
        self.assertIn("assert not GPUAMDWSL or not any(os.environ.get(k)=='1'",source)
        self.assertIn("'windows_amd_wsl' if amd_wsl else 'windows_wsl' if wsl",source)

    def test_wsl_switch_is_not_inplace_and_keeps_frame_fence(self):
        self.assertIn("FENCED_TRACE=FILTER_MATRIX or NATIVE_WINDOWS or GPUAMDWSL",source)
        branch=next(n for n in ast.walk(tree) if isinstance(n,ast.If) and ast.unparse(n.test)=='HLS_SWITCH' and n.body and isinstance(n.body[0],ast.Assert))
        expression=compile(ast.Expression(branch.body[0].test),'<switch-scope>','eval')
        def accepted(wsl=True,mode='hls',adaptive='1',runtime='0'):
            return bool(eval(expression,dict(GPU225=False,GPUINTEL=False,GPUAMD=False,GPUAMDLINUX=False,GPUAMDWSL=wsl,mode=mode,os=SimpleNamespace(environ={'LATENCY_ADAPTIVE':adaptive,'LATENCY_RUNTIME':runtime}))))
        self.assertTrue(accepted())
        for changes in (dict(wsl=False),dict(mode='transcoded_push'),dict(adaptive='0'),dict(runtime='1')):
            self.assertFalse(accepted(**changes))

    def test_wsl_remote_pressure_requires_hls_and_adaptive(self):
        branch=next(n for n in ast.walk(tree) if isinstance(n,ast.If) and ast.unparse(n.test)=='REMOTE' and n.body and isinstance(n.body[0],ast.Assert))
        expression=compile(ast.Expression(branch.body[0].test),'<remote-scope>','eval')
        def accepted(wsl=True,mode='hls',adaptive='1'):
            return bool(eval(expression,dict(TASK='TRANSPORT-040',GPUAMD=False,GPUAMDLINUX=False,GPUAMDWSL=wsl,mode=mode,os=SimpleNamespace(environ={'LATENCY_ADAPTIVE':adaptive}))))
        self.assertTrue(accepted())
        for change in (dict(wsl=False),dict(mode='transcoded_push'),dict(adaptive='0')):
            self.assertFalse(accepted(**change))

    def test_wsl_push_eof_is_explicit_and_keeps_stock_pause_witness(self):
        branch=next(n for n in ast.walk(tree) if isinstance(n,ast.If) and ast.unparse(n.test)=="os.environ.get('LATENCY_EOF') == '1'")
        expression=compile(ast.Expression(branch.body[0].test),'<eof-scope>','eval')
        def accepted(wsl=True,mode='transcoded_push',flag='1',task='TRANSPORT-040'):
            return bool(eval(expression,dict(TASK=task,ownedDirect=False,GPUAMDLINUX=False,GPUAMDWSL=wsl,mode=mode,os=SimpleNamespace(environ={'LATENCY_PUSH_EOF':flag}))))
        self.assertTrue(accepted())
        for change in (dict(wsl=False),dict(mode='hls'),dict(flag='0'),dict(task='OTHER')):
            self.assertFalse(accepted(**change))
        self.assertIn('stock_terminal_pause_witness(held,file_ms,duration,events,eof_fence)',source)
        self.assertIn("assert not held.get('health_isPlaying'),'EOF replayed'",source)

if __name__=='__main__':unittest.main()
