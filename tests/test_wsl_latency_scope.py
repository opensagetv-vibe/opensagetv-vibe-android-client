"""WSL Android test custody must not reuse a native-Windows target/oracle."""
import ast
from pathlib import Path
import unittest
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from transcoded_latency_evidence import owned_growing_idle

source=(Path(__file__).resolve().parents[1]/'scripts/mcp_transcoded_latency_test.py').read_text()
tree=ast.parse(source)

class WslLatencyScope(unittest.TestCase):
 def test_portable_compiler_followup_is_exact_scope_and_retains_one_seek(self):
  anchor=source.index("if os.environ.get('LATENCY_PORTABLE_SMOKE')=='1':")
  branch=source[anchor:anchor+420]
  self.assertIn("TASK in ('TRANSPORT-043','TRANSPORT-044') and VAAPI_RUNTIME",branch)
  self.assertIn('targets=(120000,)',branch)
  self.assertIn('earlier full seeks retained',branch)
 def test_runtime_followup_isolates_only_owned_disconnected_startup(self):
  anchor=source.index("r.setdefault('isolatedProcessStartups',[])")
  self.assertIn("if TASK=='TRANSPORT-043' or GPUAMDLINUX or GPUNV172 or GPUNV172WSL:",source[anchor-180:anchor])
  self.assertIn("assert not snap().get('connected')",source[anchor-180:anchor])
  self.assertLess(source.index('a.force_stop()',anchor),source.index('a.launch()',anchor))
  self.assertIn('timeout=10 if VAAPI_RUNTIME else 4',source)
 def test_qualified_vaapi_runtime_is_new_exact_task_only(self):
  from transcoded_latency_evidence import qualified_target
  self.assertTrue(qualified_target('firetv-non-pro','serial','serial','192.168.10.176','TRANSPORT-043'))
  self.assertTrue(qualified_target('firetv-non-pro','serial','serial','192.168.10.172','TRANSPORT-043'))
  self.assertFalse(qualified_target('firetv-non-pro','serial','serial','192.168.10.172','TRANSPORT-042'))
  self.assertFalse(qualified_target('firetv-non-pro','serial','serial','192.168.10.172','TRANSPORT-040'))
  self.assertFalse(qualified_target('firetv-non-pro','serial','serial','192.168.10.232','TRANSPORT-043'))
  self.assertIn("VAAPI_RUNTIME=GPUAMDWSL and TASK=='TRANSPORT-043'",source)
  self.assertIn("TASK in ('TRANSPORT-040','TRANSPORT-043')",source)
  self.assertIn("os.environ.get('LATENCY_TASK') in ('TRANSPORT-040','TRANSPORT-043')",source)
 def test_growing_scope_requires_exact_native_or_wsl_job_before_mutation(self):
  branch=next(n for n in tree.body if isinstance(n,ast.If) and ast.unparse(n.test)=='GROWING_JOB or GROWING_MEDIA')
  check=compile(ast.Expression(branch.body[0].test),'<growing-scope>','eval')
  import re
  def accepted(native=False,wsl=False,job='a'*32,media=42):
   return bool(eval(check,dict(NATIVE_WINDOWS=native,GPUINTEL=native,GPUAMD=False,GPUAMDLINUX=False,GPUWSL=wsl,GROWING_JOB=job,GROWING_MEDIA=media,re=re)))
  self.assertTrue(accepted(native=True));self.assertTrue(accepted(wsl=True))
  for values in ({},{'native':True,'job':''},{'native':True,'job':'invalid'},{'native':True,'media':0}):
   self.assertFalse(accepted(**values))
  self.assertLess(branch.lineno,next(n.lineno for n in ast.walk(tree) if isinstance(n,ast.Call) and ast.unparse(n.func)=='a.connect'))

 def test_native_growing_source_uses_owned_job_and_current_media_not_fixture(self):
  function=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='gpu_producer')
  text=ast.get_source_segment(source,function)
  for witness in ("operation='status',job_id=GROWING_JOB", "owned.get('stopSubmitted') is False", "current.get('mediaFileId')==GROWING_MEDIA", "len(current.get('paths',[]))==1", "json.dumps(native_source.replace"):
   self.assertIn(witness,text)
  self.assertIn("STOCK_SERVER=e.server_address('vibe')",source)
  self.assertIn("r['tunerLoanGuard']=CoreMcpApiClient.discover(STOCK_SERVER)._request('server.activity')",source)
  self.assertIn("r['tunerLoanGuard'].get('safeToRestart') is True",source)

 def test_native_growing_probe_serializes_only_exact_current_source(self):
  import json,re
  from types import SimpleNamespace
  function=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='gpu_producer')
  code=compile(ast.Module(body=[function],type_ignores=[]),'<native-owned-source>','exec')
  def run(media=42,recording=True,stopped=False,path=r"V:\tv\test's recording.ts"):
   calls=[]
   def command(argv,**options):
    calls.append(argv[-1])
    return SimpleNamespace(stdout=json.dumps({'activeJobs':[dict(hardwareEncode=True,encoder='h264_qsv')]}))
   core=SimpleNamespace(_request=lambda *args,**kw:dict(recording=recording,stopSubmitted=stopped,mediaFileId=42),ui_state=lambda ctx:dict(media=dict(mediaFileId=media,paths=[path])))
   namespace=dict(NATIVE_WINDOWS=True,GPUNV172=False,GPUINTEL=True,GPUAMD=False,EXPECTED_BACKEND='qsv',NATIVE_AUDIO=False,GROWING_JOB='a'*32,GROWING_MEDIA=42,context='owned',core=core,json=json,re=re,subprocess=SimpleNamespace(run=command),r={})
   exec(code,namespace);namespace['gpu_producer']();return calls
  probe=run()[0];parsed=ast.parse(probe)
  compares=[n for n in ast.walk(parsed) if isinstance(n,ast.Compare) and any(isinstance(v,ast.Constant) and v.value=="v:/tv/test's recording.ts" for v in n.comparators)]
  self.assertEqual(len(compares),1)
  for changes in (dict(media=43),dict(recording=False),dict(stopped=True),dict(path='relative.ts')):
   with self.subTest(changes=changes),self.assertRaises(AssertionError):run(**changes)

 def test_absent_provider_gate_is_native_scoped_and_restores_before_exit(self):
  other=(Path(__file__).resolve().parents[1]/'scripts/mcp_other_path_latency_test.py').read_text()
  self.assertIn("assert not NO_PROVIDER or (task=='TRANSPORT-039' and SERVER=='192.168.10.185' or task=='TRANSPORT-040' and SERVER=='192.168.10.176')",other)
  self.assertIn("all(v in ('push','pull','copy')",other)
  self.assertIn("assert r['listeners']==[]",other)
  self.assertIn('observer.provider_listener185()',other)
  self.assertIn("expected=False,enabled=True,confirm=True",other)
  anchor=other.index("if NO_PROVIDER:row['providerRestore']=restore_provider()")
  self.assertLess(anchor,other.index('a.exit_session()',anchor))
  self.assertIn("if plugin_disabled:clean('providerRestore',restore_provider)",other)

 def test_stvi_uses_reviewed_normal_mcp_manager_not_ui_clicks(self):
  self.assertIn("assert not INSTALL_FFMPEG_STVI or GPUWSL",source)
  self.assertIn("info['version']=='0.1.37.20261206.1700'",source)
  self.assertIn("core._request('plugin.install_status',job_id=job['jobId'])",source)
  self.assertIn("result.get('uiReloaded') is True",source)

 def test_encode_only_is_explicit_and_cannot_weaken_default_nvdec_gate(self):
  self.assertIn("EXPECTED_BACKEND=os.environ.get('LATENCY_GPU_BACKEND','amf' if GPUAMD else 'qsv' if GPUINTEL else 'nvenc')",source)
  self.assertIn("assert not EXPECT_SOFTWARE_DECODE or (GPUWSL or GPUAMDLINUX) and EXPECTED_BACKEND=='vaapi'",source)
  self.assertIn("if EXPECT_SOFTWARE_DECODE:assert job.get('hardwareDecode') is False",source)
  self.assertIn("job.get('encoder')=='h264_'+EXPECTED_BACKEND",source)

 def test_filter_oracle_uses_explicit_wsl_platform_and_container(self):
  self.assertIn("FILTER_MATRIX=TASK=='TRANSPORT-032' or (GPUWSL or GPUAMDLINUX) and os.environ.get('LATENCY_FILTER_MATRIX')=='1'",source)
  function=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='filter_process_witness')
  text=ast.get_source_segment(source,function)
  self.assertIn("else 'windows_wsl' if os.environ.get('SAGETV_TEST_SERVER_ALIAS')=='windows_wsl'",text)
  self.assertIn("cfg['unraid_container_name']",text)
  self.assertNotIn('docker exec sagetvopen-sagetv-server-java11-gpu',text)

 def test_growing_custody_is_not_restart_idle(self):
  activity=dict(recordingCount=1,uiContextCount=0,connectedClientCount=0,safeToRestart=False)
  job=dict(recording=True,mediaFileId=42,stopSubmitted=False)
  self.assertTrue(owned_growing_idle(activity,job,42))
  for change in (dict(recordingCount=0),dict(recordingCount=2),dict(uiContextCount=1),dict(connectedClientCount=1)):
   self.assertFalse(owned_growing_idle(dict(activity,**change),job,42))
  for change in (dict(recording=False),dict(mediaFileId=43),dict(stopSubmitted=True)):
   self.assertFalse(owned_growing_idle(activity,dict(job,**change),42))
  self.assertFalse(owned_growing_idle(activity,job,0))

 def test_explicit_task_and_alias_precede_device_mutation(self):
  guard="if TASK=='TRANSPORT-038' and not GPUWSL:raise SystemExit"
  self.assertIn(guard,source)
  self.assertLess(source.index(guard),source.index('a.connect()'))
  self.assertIn("os.environ.get('SAGETV_TEST_SERVER_ALIAS')=='windows_wsl'",source)

 def test_native_intel_switching_is_explicit_not_in_place_or_other_host(self):
  self.assertIn("assert os.environ.get('LATENCY_HLS_SWITCH')!='1' or GPUINTEL",source)
  self.assertIn("if TASK=='TRANSPORT-039' and not GPUINTEL:raise SystemExit",source)
  self.assertIn("assert not GPUINTEL or not any(os.environ.get(k)=='1'",source)
  self.assertIn("row['bufferDrivenSwitching']=switching",source)
  self.assertIn("'inPlaceClaim':False,'backend':EXPECTED_BACKEND",source)
  self.assertIn("switching['gpuAfterSwitch']=gpu_producer()",source)
  self.assertIn("CAPTION_RENDERER in ('','opengl','gdx')",source)
  self.assertIn("not CAPTION_RENDERER or GPUINTEL and os.environ.get('LATENCY_START_ONLY')=='1'",source)

 def test_glyph_child_cannot_redirect_unrelated_task_evidence(self):
  self.assertIn("assert not GFX_CHILD or GPUINTEL and CAPTION_RENDERER",source)
  self.assertIn("'workspace/opensagetv-vibe-android-client/tmp/active'",source)
  self.assertIn("/('GFX-003' if GFX_CHILD else TASK)",source)
  self.assertIn("'activity':a.app_status()",source)
  self.assertIn("'parentTask':TASK if GFX_CHILD else None",source)

 def test_native_fixture_bookmark_reset_follows_exact_context_registration(self):
  anchor=source.index("row['fixtureBookmarkClearedBeforeWatch']=core.clear_watched(media['mediaFileId'])")
  self.assertIn('if (NATIVE_WINDOWS or GPUAMDLINUX or GPUNV172WSL) and not GROWING_JOB:',source[anchor-360:anchor])
  self.assertLess(source.index("print('PHASE exact UI connected '+context"),anchor)
  self.assertLess(anchor,source.index("start=time.monotonic();row['watch']="))

 def test_native_audio_requires_exact_fixture_and_physical_tone_stages(self):
  self.assertIn("NATIVE_AUDIO in ('','menu','stv')",source)
  self.assertIn("not NATIVE_AUDIO or (NATIVE_WINDOWS or GPUWSL or GPUAMDLINUX)",source)
  self.assertIn("if NATIVE_AUDIO:fixture='/var/media/OpenSageTV_Vibe_Tests/VibeAudioSelection-ATSC-EN1000-ES440.ts' if GPUWSL or GPUAMDLINUX else r'V:\\OpenSageTV_Vibe_Tests\\VibeAudioSelection-ATSC-EN1000-ES440.ts'",source)
  self.assertIn("if NATIVE_AUDIO:assert job.get('input')=='/var/media/OpenSageTV_Vibe_Tests/VibeAudioSelection-ATSC-EN1000-ES440.ts'",source)
  self.assertIn("expectedHz=1000",source)
  self.assertIn("expectedHz=440",source)
  self.assertIn("row['secondToneAfterSeeksCaptureStage']",source)

 def test_linux_oracle_uses_qualified_wsl_dispatch_not_windows_processes(self):
  function=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='gpu_producer')
  text=ast.get_source_segment(source,function)
  for value in ("else 'windows_amd_wsl' if amd_wsl else 'windows_wsl'", "cfg.get('server_platform')=='linux-wsl2'", "--mim-status", "encoderProcessIdentity", "'/stat'"):
   self.assertIn(value,text)
  self.assertNotIn('Get-CimInstance',text)
  self.assertNotIn('ffmpeg.real.exe',text)

 def test_slow_oracle_cannot_reuse_stale_override_eligibility(self):
  anchor=source.index('eligible_deadline=time.monotonic()+35')
  mutation=source.index("core._request('plugin.adaptive_test'",anchor)
  self.assertIn("selected.get('reportAgeMs',99999)<10000",source[anchor:mutation])
  self.assertIn("selected.get('eligible')",source[anchor:mutation])
  self.assertIn('time.monotonic()<eligible_deadline',source[anchor:mutation])

if __name__=='__main__':unittest.main()
