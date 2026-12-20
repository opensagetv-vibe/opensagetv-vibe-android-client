from pathlib import Path
import importlib.util
import unittest
import ast
from types import SimpleNamespace
import xml.etree.ElementTree as ET
import re
spec=importlib.util.spec_from_file_location('latency_evidence',Path(__file__).resolve().parents[1]/'scripts/transcoded_latency_evidence.py')
evidence=importlib.util.module_from_spec(spec);spec.loader.exec_module(evidence)


def event(kind, stamp, detail='', frames=1):
    return dict(event=kind,monotonicMs=stamp,detail=detail,videoRendered=frames,sequence=stamp,playerPositionMs=11816,
                connectionGeneration=1,playbackSessionGeneration=1)


class TranscodedLatencyEvidenceTests(unittest.TestCase):
    def test_amf_runtime_followup_is_native_non_pro_only(self):
        args=('firetv-non-pro','serial25','serial25')
        self.assertTrue(evidence.qualified_target(*args,'192.168.10.176','TRANSPORT-042'))
        for host in ('192.168.10.175','192.168.10.232','192.168.10.226','192.168.10.185'):
            self.assertFalse(evidence.qualified_target(*args,host,'TRANSPORT-042'))
        self.assertFalse(evidence.qualified_target('pro','serial25','serial25','192.168.10.176','TRANSPORT-042'))
        self.assertFalse(evidence.qualified_target('firetv-non-pro','serial50','serial25','192.168.10.176','TRANSPORT-042'))

    def test_stock_terminal_pause_is_distinct_from_decoder_eof(self):
        state=dict(health_playbackState=3,health_isPlaying=False,health_playWhenReady=False,
                   health_isLoading=False,health_playerPositionMs=6043,health_durationMs=6047,
                   health_videoRendered=179,health_audioRendered=284)
        frame=event('first_video_frame',1000)
        pause=event('server_pause_command',7000);pause['playerPositionMs']=6001
        witness=evidence.stock_terminal_pause_witness(state,900011,899968,[frame,pause],900)
        self.assertFalse(witness['decoderEnded']);self.assertEqual(witness['remainingDecoderMs'],4)
        amd=dict(state,health_playerPositionMs=5916)
        amd_pause=dict(pause,playerPositionMs=5877)
        witness=evidence.stock_terminal_pause_witness(amd,900011,899968,[frame,amd_pause],900)
        self.assertFalse(witness['decoderEnded']);self.assertEqual(witness['remainingDecoderMs'],131)
        with self.assertRaises(RuntimeError):
            evidence.stock_terminal_pause_witness(dict(state,health_playerPositionMs=5846),900011,899968,[frame,pause],900)
        for change in (dict(health_isPlaying=True),dict(health_playWhenReady=True),dict(health_isLoading=True),dict(health_durationMs=-1),dict(health_playerPositionMs=5000)):
            with self.assertRaises(RuntimeError):evidence.stock_terminal_pause_witness(dict(state,**change),900011,899968,[frame,pause],900)
        for rows,clock,fence in (([frame,pause],125000,900),([frame,pause],900011,8000),([frame],900011,900),([frame,dict(pause,connectionGeneration=2)],900011,900)):
            with self.assertRaises(RuntimeError):evidence.stock_terminal_pause_witness(state,clock,899968,rows,fence)

    def test_wsl_stock_runner_fences_persistent_history_and_leaves_capture_wizard(self):
        source=(Path(__file__).resolve().parents[1]/'scripts/mcp_other_path_latency_test.py').read_text()
        self.assertIn("row['homeForCommissionedTest']=core._request('ui.command',context=context,command='Home')",source)
        self.assertEqual(source.count('if fenced_trace:'),3)
        self.assertIn("if fenced_trace and not state.get('automationReady'):",source)
        self.assertIn("fenced_trace=task in ('TRANSPORT-027','TRANSPORT-032','TRANSPORT-037','TRANSPORT-038','TRANSPORT-039','TRANSPORT-040','TRANSPORT-044')",source)
        self.assertIn("SAGETV_TEST_SERVER_ALIAS')=='windows_rtx'",source)
        self.assertIn("SAGETV_TEST_SERVER_ALIAS')=='windows_fixed'",source)

    def test_release_smoke_with_recording_is_explicit_and_not_a_timing_claim(self):
        source=(Path(__file__).resolve().parents[1]/'scripts/mcp_other_path_latency_test.py').read_text()
        ast.parse(source)
        self.assertIn("PATH_LATENCY_RELEASE_WITH_RECORDING",source)
        self.assertIn("task == 'TRANSPORT-027' and e.active_server == 'vibe'",source)
        self.assertIn("SERVER == e.server_address('vibe')",source)
        self.assertIn("os.environ.get('PATH_LATENCY_MODES') == 'hls'",source)
        self.assertIn("activity.get('recordingCount') == 1 and activity.get('connectedClientCount') == 0",source)
        self.assertIn("report['timingsComparable'] = False",source)
        self.assertIn("from_beginning=release_with_recording",source)

    def test_native_intel185_scope_never_retargets_other_servers(self):
        for modes in ('push,pull,fixed,copy,direct,hls,smb','hls','pull,fixed','direct,copy'):
            self.assertTrue(evidence.qualified_other_target('192.168.10.185','TRANSPORT-039',modes))
        for modes in ('','fixed,fixed','unknown','hls,','transcoded_push'):
            self.assertFalse(evidence.qualified_other_target('192.168.10.185','TRANSPORT-039',modes))
        for address in ('192.168.10.175','192.168.10.232','192.168.10.225','192.168.10.226'):
            self.assertFalse(evidence.qualified_other_target(address,'TRANSPORT-039','hls'))
        self.assertFalse(evidence.qualified_other_target('192.168.10.185','TRANSPORT-027','hls'))

    def test_native_intel_primary_runner_is_explicit_and_no_unqualified_rate(self):
        source=(Path(__file__).resolve().parents[1]/'scripts/mcp_transcoded_latency_test.py').read_text()
        ast.parse(source)
        self.assertIn("TASK=='TRANSPORT-039' and os.environ.get('SAGETV_TEST_SERVER_ALIAS')=='windows_fixed'",source)
        self.assertIn("('LATENCY_RUNTIME','LATENCY_SITE_OFF','LATENCY_FILTER_MATRIX')",source)
        self.assertIn('FENCED_TRACE=FILTER_MATRIX or NATIVE_WINDOWS',source)
        self.assertIn('NATIVE_WINDOWS=GPUINTEL or GPUAMD or GPUNV172',source)
        self.assertIn("observer.runtime_status185()",source)
        self.assertIn("children[0]['command']",source)
        self.assertTrue(evidence.qualified_target('firetv-non-pro','n','n','192.168.10.185','TRANSPORT-039'))
        for address in ('192.168.10.175','192.168.10.232','192.168.10.225','192.168.10.226'):
            self.assertFalse(evidence.qualified_target('firetv-non-pro','n','n',address,'TRANSPORT-039'))
        self.assertFalse(evidence.qualified_target('firetv-pro','n','n','192.168.10.185','TRANSPORT-039'))

    def test_other_paths_keep_old_target_and_limit_nvidia_to_stock_fixed(self):
        self.assertTrue(evidence.qualified_other_target('192.168.10.225','TRANSPORT-032','fixed'))
        self.assertTrue(evidence.qualified_other_target('192.168.10.232','TRANSPORT-027','push,pull'))
        self.assertTrue(evidence.qualified_other_target('192.168.10.226','TRANSPORT-038','fixed'))
        self.assertTrue(evidence.qualified_other_target('192.168.10.226','TRANSPORT-038','pull,fixed'))
        self.assertTrue(evidence.qualified_other_target('192.168.10.226','TRANSPORT-038','push,pull,fixed'))
        self.assertTrue(evidence.qualified_other_target('192.168.10.226','TRANSPORT-037','fixed'))
        for server,task,modes in [('192.168.10.175','TRANSPORT-032','fixed'),('192.168.10.232','TRANSPORT-032','fixed'),
                                  ('192.168.10.225','TRANSPORT-027','fixed'),('192.168.10.225','TRANSPORT-032','fixed,push')]:
            self.assertFalse(evidence.qualified_other_target(server,task,modes))
        for server,modes in [('192.168.10.232','fixed'),('192.168.10.225','fixed'),('192.168.10.226','direct'),('192.168.10.226','fixed,push')]:
            self.assertFalse(evidence.qualified_other_target(server,'TRANSPORT-038',modes))
        for server,modes in [('192.168.10.232','fixed'),('192.168.10.225','fixed'),('192.168.10.226','push'),('192.168.10.226','fixed,pull')]:
            self.assertFalse(evidence.qualified_other_target(server,'TRANSPORT-037',modes))

    def test_legacy_direct_is_not_the_owned_responsive_hls_controller(self):
        state=dict(mimDirectNegotiatedMode='transcode',mimDirectSessionState='active_transcode',mimHlsProfile='off',mimHlsOwned=False)
        self.assertEqual('legacy_direct_not_owned_hls',evidence.hls_processing_witness('transcode',state))
        with self.assertRaises(RuntimeError):evidence.hls_processing_witness('hls',state)
        state.update(mimHlsProfile='responsive',mimHlsOwned=True)
        self.assertEqual('responsive_owned_hls',evidence.hls_processing_witness('hls',state))
        with self.assertRaises(RuntimeError):evidence.hls_processing_witness('transcode',state)

    def test_profile_off_without_active_provider_is_not_legacy_success(self):
        for state in ({},dict(mimHlsProfile='off',mimHlsOwned=False)):
            with self.assertRaises(RuntimeError):evidence.hls_processing_witness('transcode',state)

    def test_legacy_profile_is_scoped_to_new_selectable_nvidia_gate(self):
        self.assertTrue(evidence.qualified_processing('TRANSPORT-032','transcode'))
        self.assertTrue(evidence.qualified_processing('TRANSPORT-038','transcode'))
        self.assertTrue(evidence.qualified_processing('TRANSPORT-031','hls'))
        self.assertFalse(evidence.qualified_processing('TRANSPORT-031','transcode'))
        self.assertFalse(evidence.qualified_processing('TRANSPORT-032','copy'))

    def test_persistent_trace_checkpoint_excludes_previous_boot_without_deletion(self):
        old=event('server_openurl_command',3_900_000_000)
        marker=dict(event('trace_enabled',900),wallMs=123456789)
        fresh=[event('server_seek_command',1000),event('first_video_frame',1200)]
        self.assertEqual(fresh,evidence.events_after_checkpoint([old,marker]+fresh,marker))
        self.assertEqual(200,evidence.path_frame_phases(fresh,990,startup=False)['commandToFrameMs'])

    def test_missing_or_repeated_trace_checkpoint_is_not_retried_or_guessed(self):
        marker=event('trace_enabled',900)
        for rows in ([],[marker,marker]):
            with self.assertRaisesRegex(RuntimeError,'checkpoint'):
                evidence.events_after_checkpoint(rows,marker)

    def test_runtime_snapshot_keeps_accepted_not_only_requested_deinterlace(self):
        source=Path(__file__).resolve().parents[1]/'scripts/mcp_transcoded_latency_test.py'
        node=next(n for n in ast.parse(source.read_text()).body if isinstance(n,ast.FunctionDef) and n.name=='snap')
        namespace={'a':SimpleNamespace(player_state_snapshot=lambda:dict(raw='private',mimAcceptedDeinterlace='off',mimDirectDeinterlace='on'))}
        exec(compile(ast.Module(body=[node],type_ignores=[]),str(source),'exec'),namespace)
        self.assertEqual({'mimAcceptedDeinterlace':'off','mimDirectDeinterlace':'on'},namespace['snap']())

    def test_optional_buffered_seek_needs_no_new_decoder_callback(self):
        rows=[event('server_seek_command',1000),
              event('direct_hls_buffered_forward_seek',1001,'requestedMs=135000;presented=false'),
              event('direct_seek_first_frame_complete',1250)]
        result=evidence.optional_seek_frame_phases(rows,990,135000)
        self.assertTrue(result['buffered']);self.assertEqual(249,result['commandToFrameMs'])
        rows[-1]['playbackSessionGeneration']=2
        with self.assertRaisesRegex(RuntimeError,'ownership'):
            evidence.optional_seek_frame_phases(rows,990,135000)

    def test_later_buffered_seek_does_not_reclassify_earlier_replacement(self):
        rows=[event('server_seek_command',1000),event('first_video_frame',1300),
              event('server_seek_command',2000),
              event('direct_hls_buffered_forward_seek',2001,'requestedMs=135000;presented=false'),
              event('direct_seek_first_frame_complete',2200)]
        result=evidence.optional_seek_frame_phases(rows,990,120000)
        self.assertFalse(result['buffered']);self.assertEqual(300,result['commandToFrameMs'])

    def test_separate_ubuntu_gate_never_retargets_old_tools_or_production(self):
        def allowed(server,task,device='firetv-non-pro',serial='nonpro'):
            return evidence.qualified_target(device,serial,'nonpro',server,task)
        self.assertTrue(allowed('192.168.10.225','TRANSPORT-031'))
        self.assertTrue(allowed('192.168.10.225','TRANSPORT-032'))
        self.assertTrue(allowed('192.168.10.225','TRANSPORT-034'))
        self.assertFalse(allowed('192.168.10.232','TRANSPORT-034'))
        self.assertFalse(allowed('192.168.10.225','TRANSPORT-034',device='firetv-pro'))
        self.assertFalse(allowed('192.168.10.232','TRANSPORT-032'))
        self.assertTrue(allowed('192.168.10.232','TRANSPORT-002'))
        self.assertTrue(allowed('192.168.10.226','TRANSPORT-038'))
        self.assertFalse(allowed('192.168.10.232','TRANSPORT-038'))
        self.assertFalse(allowed('192.168.10.226','TRANSPORT-002'))
        self.assertFalse(allowed('192.168.10.226','TRANSPORT-038',device='firetv-pro'))
        for server,task in (('192.168.10.225','TRANSPORT-002'),('192.168.10.232','TRANSPORT-031'),('192.168.10.175','TRANSPORT-031')):
            self.assertFalse(allowed(server,task))
        self.assertFalse(allowed('192.168.10.225','TRANSPORT-031',device='firetv-pro'))
        self.assertFalse(allowed('192.168.10.225','TRANSPORT-031',serial='pro'))
    def test_other_paths_bind_new_startup_preparation_not_openurl_old_player(self):
        opened = event('server_openurl_command', 1100)
        opened['connectionGeneration'] = -1
        rows = [event('first_video_frame', 1500), opened,
                event('transcode_open_provider_begin', 1200)]
        value = evidence.path_frame_phases(rows, 1000, startup=True)
        self.assertEqual(400, value['commandToFrameMs'])
        self.assertEqual(100, value['requestBracketMs'])
        with self.assertRaises(RuntimeError):
            evidence.path_frame_phases([opened, rows[0]], 1000, startup=True)

    def test_other_paths_seek_requires_same_owner_and_actual_new_frame(self):
        rows = [event('server_seek_command', 1100), event('first_video_frame', 1500)]
        self.assertEqual(400, evidence.path_frame_phases(rows, 1000, startup=False)['commandToFrameMs'])
        rows[0]['event'] = 'server_flush_command'
        self.assertEqual('server_flush_command', evidence.path_frame_phases(rows, 1000, startup=False)['command'])
        rows[-1]['playbackSessionGeneration'] = 2
        with self.assertRaises(RuntimeError):
            evidence.path_frame_phases(rows, 1000, startup=False)
        with self.assertRaises(RuntimeError):
            evidence.path_frame_phases(rows, 0, startup=False)

    def test_startup_fence_uses_event_clock_even_without_a_player(self):
        root=Path(__file__).resolve().parents[1]
        source=(root/'source/dev/android-tv/src/debug/java/opensagetv/vibe/miniclient/android/tv/debug/PlaybackEventTraps.java').read_text()
        self.assertIn('";traceCapturedMonotonicMs=" + monotonicMs()',source)
        self.assertIn('System.nanoTime() / 1000000L',source)
        harness=(root/'scripts/mcp_transcoded_latency_test.py').read_text()
        self.assertIn("a.playback_trace_status().get('traceCapturedMonotonicMs',0)",harness)
        self.assertIn("assert row['beforeWatchClientMonotonicMs']>0",harness)

    def test_startup_uses_client_clock_and_new_payload_owner_not_old_open_player(self):
        opened=event('server_openurl_command',1100);opened['playbackSessionGeneration']=0
        rows=[event('first_video_frame',1900),opened,event('server_push_epoch_payload',1800)]
        result=evidence.push_startup_phases(rows,1000)
        self.assertEqual(100,result['snapshotToOpenUrlUpperBracketMs'])
        self.assertEqual(700,result['openUrlToPayloadMs'])
        self.assertEqual(100,result['payloadToFrameMs'])
        self.assertEqual(800,result['openUrlToFrameMs'])
        rows.append(event('server_flush_command',1200))
        self.assertEqual(600,evidence.push_startup_phases(rows,1000)['initialFlushToPayloadMs'])
        rows.append(event('audio_position_advancing',1950))
        self.assertEqual(850,evidence.push_startup_phases(rows,1000)['openUrlToAvCallbacksMs'])
        self.assertEqual(850,evidence.push_startup_phases(rows,1000)['openUrlToAudioAdvancingMs'])

    def test_startup_refuses_seek_old_frame_duplicate_or_cross_owner(self):
        with self.assertRaises(RuntimeError):evidence.push_startup_phases([],0)
        opened=event('server_openurl_command',1100);payload=event('server_push_epoch_payload',1800)
        changed=event('first_video_frame',1900);changed['connectionGeneration']=2
        for rows in ([opened,event('first_video_frame',1200)],
                     [opened,event('server_openurl_command',1200),payload,event('first_video_frame',1900)],
                     [opened,event('server_flush_command',1200),event('server_flush_command',1250),payload,event('first_video_frame',1900)],
                     [opened,event('server_seek_command',1200),payload,event('first_video_frame',1900)],
                     [opened,payload,changed],
                     [opened,payload,event('first_video_frame',1900,frames=0)]):
            with self.assertRaises(RuntimeError):evidence.push_startup_phases(rows,1000)

    def test_push_phases_separate_upstream_and_client_without_claiming_encoder_reuse(self):
        rows=[event('server_flush_command',1000),event('flush_reprepare_before',1010),
              event('flush_reprepare_after',1080),event('server_push_epoch_payload',2300),
              event('first_video_frame',2380)]
        result=evidence.push_seek_phases(rows,950)
        self.assertEqual(1300,result['flushToPayloadMs'])
        self.assertEqual(80,result['payloadToFrameMs'])
        self.assertEqual(70,result['preparationMs'])
        self.assertEqual([],result['videoDecoderInitializationEvents'])
        rows.insert(-1,event('video_decoder_initialized',2350,'initializationMs=22'))
        self.assertEqual(['initializationMs=22'],evidence.push_seek_phases(rows,950)['videoDecoderInitializationEvents'])

    def test_push_phase_cross_owner_or_duplicate_preparation_refused(self):
        rows=[event('server_flush_command',1000),event('server_push_epoch_payload',1200),
              event('first_video_frame',1300)]
        rows[-1]['connectionGeneration']=2
        with self.assertRaises(RuntimeError):evidence.push_seek_phases(rows,950)
        rows[-1]['connectionGeneration']=1
        rows[1:1]=[event('flush_reprepare_before',1010),event('flush_reprepare_before',1020)]
        with self.assertRaises(RuntimeError):evidence.push_seek_phases(rows,950)

    def test_push_phase_missing_owner_or_duplicate_payload_refused(self):
        rows=[event('server_flush_command',1000),event('server_push_epoch_payload',1200),
              event('first_video_frame',1300)]
        rows[0].pop('connectionGeneration')
        with self.assertRaises(RuntimeError):evidence.push_seek_phases(rows,950)
        rows[0]['connectionGeneration']=1
        rows.insert(-1,event('server_push_epoch_payload',1250))
        with self.assertRaises(RuntimeError):evidence.push_seek_phases(rows,950)

    def test_audio_menu_reveals_saved_scroll_or_collapsed_state_before_selection(self):
        source=Path(__file__).resolve().parents[1]/'scripts/mcp_transcoded_latency_test.py'
        tree=ast.parse(source.read_text())
        node=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='choose_second_audio_from_ui')
        stream='<hierarchy><node text="Audio Stream" bounds="[10,20][100,60]" /></hierarchy>'
        choice='<hierarchy><node text="Active audio track" /><node text="Selected · Track 1" /><node text="Track 2 · AAC" bounds="[10,80][100,120]" /></hierarchy>'
        for initial in (
            '<hierarchy><node scrollable="true" bounds="[10,10][200,200]" /></hierarchy>',
            '<hierarchy><node content-desc="Audio Settings, collapsed" bounds="[10,20][100,60]" /></hierarchy>',
        ):
            class Device:
                stage=0
                commands=[]
                def shell(self,command,**unused):
                    self.commands.append(command)
                    if command.startswith('if [ -e '):return 'absent'
                    if command.startswith('cat '):return '<?xml version="1.0"?>'+[initial,stream,choice][min(self.stage,2)]
                    if command.startswith(('input swipe ','input tap ')):self.stage+=1
                    return ''
                def screenshot(self,path):return path
                def show_active_player_adjustments(self,**unused):return {'shown':True}
            device=Device();device.commands=[]
            namespace=dict(a=device,ET=ET,re=re,stamp='unit',out=Path('/unused'),time=SimpleNamespace(sleep=lambda _:None))
            exec(compile(ast.Module(body=[node],type_ignores=[]),str(source),'exec'),namespace)
            row={};reply=namespace['choose_second_audio_from_ui'](row)
            self.assertEqual('source',reply['selectionDomain'])
            self.assertEqual('Track 2 · AAC',row['audioMenuChoices']['secondLabel'])
            self.assertEqual(3,device.stage)
            self.assertEqual('rm -f /data/local/tmp/vibe-audio-007-unit.xml',device.commands[-1])
            self.assertIn('input keyevent 4',device.commands)

    def test_push_requires_current_flush_fresh_payload_and_real_frame(self):
        rows=[event('first_video_frame',900),event('server_flush_command',1000),
              event('server_push_epoch_payload',1600),event('first_video_frame',1740)]
        value=evidence.push_seek_witness(rows,950)
        self.assertEqual(740,value['flushToFrameMs'])
        self.assertEqual(140,value['payloadToFrameMs'])
        self.assertEqual(value,evidence.push_seek_witness(list(reversed(rows)),950))
        with self.assertRaises(RuntimeError):evidence.push_seek_witness(rows,0)
        for bad in ([event('first_video_frame',1200)],
                    [event('server_flush_command',1000),event('first_video_frame',1200)],
                    [event('server_flush_command',1000),event('server_flush_command',1100),event('first_video_frame',1200)],
                    [event('server_flush_command',1000),event('server_push_epoch_payload',1100),event('first_video_frame',1200,frames=0)]):
            with self.assertRaises(RuntimeError):evidence.push_seek_witness(bad,950)

    def test_failed_cleanup_does_not_prevent_remaining_restore_steps(self):
        source=Path(__file__).resolve().parents[1]/'scripts/mcp_transcoded_latency_test.py'
        tree=ast.parse(source.read_text())
        node=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='restore_step')
        result={'passed':True};namespace={'r':result}
        exec(compile(ast.Module(body=[node],type_ignores=[]),str(source),'exec'),namespace)
        def failure():raise RuntimeError('simulated RPC failure')
        namespace['restore_step']('caption',failure)
        namespace['restore_step']('power',lambda:{'restored':True})
        self.assertFalse(result['passed'])
        self.assertEqual('RuntimeError',result['restorationErrors']['caption'])
        self.assertTrue(result['power']['restored'])
        self.assertIn("if owns_connection:restore_step('exit'",source.read_text())

    def test_real_frame_proof_survives_late_test_snapshot(self):
        rows=[event('first_video_frame',900),
              event('direct_hls_buffered_forward_seek',1000,'requestedMs=136816;presented=false'),
              event('direct_seek_first_frame_complete',1302)]
        self.assertEqual(302,evidence.buffered_seek_witness(rows,136816,950)['requestToFrameMs'])

    def test_old_frame_other_target_or_pending_intent_is_not_a_pass(self):
        for rows in ([event('direct_seek_first_frame_complete',1000)],
                     [event('direct_hls_buffered_forward_seek',1000,'requestedMs=42;presented=false'),event('direct_seek_first_frame_complete',1200)],
                     [event('direct_hls_buffered_forward_seek',1000,'requestedMs=136816;presented=false')]):
            with self.assertRaises(RuntimeError):evidence.buffered_seek_witness(rows,136816,950)

    def test_superseded_or_unrendered_frame_refused(self):
        request=event('direct_hls_buffered_forward_seek',1000,'requestedMs=136816;presented=false')
        for rows in ([request,event('direct_seek_provider_begin',1100),event('direct_seek_first_frame_complete',1200)],
                     [request,event('direct_seek_first_frame_complete',1200,frames=0)]):
            with self.assertRaises(RuntimeError):evidence.buffered_seek_witness(rows,136816,950)


class GrowingContinuationTests(unittest.TestCase):
    def test_public_file_clock_and_new_audio_video_are_both_required(self):
        before={'health_videoRendered':100,'health_audioRendered':100}
        after={'health_isPlaying':True,'health_videoRendered':160,'health_audioRendered':160,'mediaTimeMs':999999}
        stock={'media':{'mediaFileId':41},'rawMediaTimeMs':105000}
        witness=evidence.growing_continuation_witness(41,100000,stock,before,after)
        self.assertEqual(105000,witness['rawFilePositionMs'])
        self.assertIsNone(evidence.growing_continuation_witness(42,100000,stock,before,after))
        for raw in (None,0,100000,103000):
            self.assertIsNone(evidence.growing_continuation_witness(41,100000,dict(stock,rawMediaTimeMs=raw),before,after))
        for changes in ({'health_isPlaying':False},{'health_videoRendered':100},{'health_audioRendered':100},{'health_playerError':'failed'}):
            self.assertIsNone(evidence.growing_continuation_witness(41,100000,stock,before,dict(after,**changes)))

if __name__=='__main__':unittest.main()
