"""Returned GPU acceptance never retargets historical AMD or production rows."""
import ast,unittest,sys
from pathlib import Path
root=Path(__file__).resolve().parents[1];sys.path.insert(0,str(root/'scripts'))
from transcoded_latency_evidence import qualified_target
tree=ast.parse((root/'scripts/mcp_transcoded_latency_test.py').read_text())
class ReturnedNvidiaScope(unittest.TestCase):
 def test_wsl_nvenc_site_off_reads_actual_owned_encoder_command(self):
  text=(root/'scripts/mcp_transcoded_latency_test.py').read_text()
  self.assertIn("if os.environ.get('LATENCY_TASK')=='TRANSPORT-043' or amd_linux or nv_wsl:",text)
  self.assertIn("job['encoderCommand']=c.remote(ssh,prefix+'cat /proc/'+str(pid)+'/cmdline')",text)
  self.assertIn("assert '-sagetv_runtime_rate 1' not in row['gpuProducerAtStart']['encoderCommand']",text)
 def test_runtime_override_preflight_requires_adaptive_not_capability_only(self):
  node=next(n for n in tree.body if isinstance(n,ast.If) and any(isinstance(v,ast.Assert) and isinstance(v.msg,ast.Constant) and str(v.msg.value).startswith('In-place controller override gate requires') for v in n.body))
  code=compile(ast.Module(body=[node],type_ignores=[]),'<runtime-preflight>','exec')
  from types import SimpleNamespace
  def check(env):exec(code,dict(TASK='TRANSPORT-045',os=SimpleNamespace(environ=env)))
  with self.assertRaises(AssertionError):check({'LATENCY_RUNTIME':'1'})
  check({'LATENCY_RUNTIME':'1','LATENCY_ADAPTIVE':'1'})
  check({'LATENCY_RUNTIME':'1','LATENCY_SITE_OFF':'1'})
 def test_each_returned_host_mode_retires_owned_debug_activity(self):
  node=next(n for n in ast.walk(tree) if isinstance(n,ast.If) and isinstance(n.test,ast.BoolOp) and any(isinstance(v,ast.Name) and v.id=='GPUNV172WSL' for v in n.test.values) and any(isinstance(v,ast.Expr) and isinstance(v.value,ast.Call) and isinstance(v.value.func,ast.Attribute) and v.value.func.attr=='force_stop' for v in n.body))
  for native,wsl in ((True,False),(False,True)):
   self.assertTrue(eval(compile(ast.Expression(node.test),'<fresh-returned-start>','eval'),dict(TASK='TRANSPORT-045',GPUAMDLINUX=False,GPUNV172=native,GPUNV172WSL=wsl)))
 def test_only_exact_172_nonpro_device_and_task(self):
  self.assertTrue(qualified_target('firetv-non-pro','a','a','192.168.10.172','TRANSPORT-045'))
  for alias,serial,server,task in [('pro','a','192.168.10.172','TRANSPORT-045'),('firetv-non-pro','b','192.168.10.172','TRANSPORT-045'),('firetv-non-pro','a','192.168.10.232','TRANSPORT-045'),('firetv-non-pro','a','192.168.10.172','TRANSPORT-042')]:
   self.assertFalse(qualified_target(alias,serial,'a',server,task))
 def test_native_and_wsl_are_distinct_explicit_aliases(self):
  for name,alias in [('GPUNV172','windows_nv172'),('GPUNV172WSL','windows_nv172_wsl')]:
   node=next(n.value for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(v,ast.Name) and v.id==name for v in n.targets))
   def accepted(server='192.168.10.172',task='TRANSPORT-045',selected=alias):
    from types import SimpleNamespace
    return eval(compile(ast.Expression(node),'<returned-scope>','eval'),dict(SERVER=server,TASK=task,os=SimpleNamespace(environ={'SAGETV_TEST_SERVER_ALIAS':selected})))
   self.assertTrue(accepted())
   for kw in ({'server':'192.168.10.226'},{'task':'TRANSPORT-044'},{'selected':'windows_amd'},{'selected':'windows_nv172' if name.endswith('WSL') else 'windows_nv172_wsl'}):self.assertFalse(accepted(**kw))
if __name__=='__main__':unittest.main()
