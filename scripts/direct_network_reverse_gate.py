#!/usr/bin/env python3
"""Bounded exact232 reverse shaper using existing host Python in its network
namespace. No installs, Core edits, kernel modules, host network/traffic policy,
device global proxy, or third encoder. Remote code is stdin-controlled and
expires after420s (600s for remote parity); only Non-Pro25 can reach its
temporary31911 listener. Native RX5500 uses explicit044/AMD225 flags and
separate switching/native-runtime runs. Never invoke LATENCY_REMOTE alone:
this owner must witness proxy readiness before launching its device child."""
import argparse,hashlib,importlib.util,json,queue,shlex,subprocess,threading,time
from pathlib import Path
from direct_network_gate import docker_command,CONTAINER
ROOT=Path(__file__).resolve().parents[1]

def run():
    parser=argparse.ArgumentParser();parser.add_argument('--run-non-pro-stock232',action='store_true');parser.add_argument('--healthy-only',action='store_true');parser.add_argument('--experience',action='store_true');parser.add_argument('--player',choices=['media3','exoplayer','gsy-media3','gsy-exoplayer'],default='media3');parser.add_argument('--fault',choices=['none','prepare','candidate-media','seek','stop','old-quality','provider-missing'],default='none')
    parser.add_argument('--hls',action='store_true');parser.add_argument('--runtime-rate',action='store_true')
    parser.add_argument('--buffer-adaptive',action='store_true',help='HLS-005 actual shared MIM buffer-only automatic policy')
    parser.add_argument('--remote-parity',choices=['2000','800'],help='TRANSPORT-010 bounded cap/latency, safe seek and buffer-only recovery')
    parser.add_argument('--candidate-apk',choices=['/workspace/opensagetv-vibe-android-client/tmp/gradle-build/dev/android-tv/outputs/apk/debug/android-tv-debug.apk'],help='Exact container-native built debug APK; do not normalize it as a Windows host Path')
    parser.add_argument('--native-takeover',action='store_true',help='One bounded WS mid-body loss with exact-byte HTTP recovery')
    parser.add_argument('--remote-source',action='store_true',help='Keep Source dimensions in the explicit remote parity profile')
    parser.add_argument('--run-non-pro-ubuntu225',action='store_true',help='TRANSPORT-031 only: isolated host-network225, no host network-policy changes')
    parser.add_argument('--run-non-pro-amd-linux225',action='store_true',help='TRANSPORT-044 only: exact native RX5500 endpoint and unchanged host network policy')
    parser.add_argument('--native-runtime',action='store_true',help='Native044/800 only: qualify real in-place control, separately from stream switching')
    parser.add_argument('--task',choices=('TRANSPORT-010','TRANSPORT-029','TRANSPORT-030','TRANSPORT-031','TRANSPORT-034','TRANSPORT-044'),default='TRANSPORT-010')
    parser.add_argument('--outage-test',action='store_true')
    args=parser.parse_args()
    if args.task=='TRANSPORT-029' and not args.remote_parity:raise SystemExit('Receipt-cadence gate requires isolated remote parity')
    if args.task=='TRANSPORT-030' and args.remote_parity!='2000':raise SystemExit('Current switching-custody pressure gate requires isolated2000 parity')
    if args.native_takeover and (args.remote_parity or args.hls or args.fault!='none' or args.runtime_rate or args.buffer_adaptive or args.healthy_only):raise SystemExit('Isolated native takeover profile required')
    if args.remote_source and not args.remote_parity:raise SystemExit('Source resolution requires remote parity')
    if args.remote_parity and (args.fault!='none' or args.runtime_rate or args.buffer_adaptive or args.healthy_only):raise SystemExit('Remote parity is an isolated HLS profile')
    # Additive flags retain the existing exact-device/network/cleanup owner.
    # Runtime rate requires explicit HLS and its separate task output.
    if args.healthy_only and args.fault!='none':raise SystemExit('Choose one test profile')
    if args.runtime_rate and (not args.hls or args.fault!='none'):raise SystemExit('Runtime rate requires explicit HLS without handoff-only fault profiles')
    if args.buffer_adaptive and (not args.hls or args.runtime_rate or args.fault!='none' or args.healthy_only):raise SystemExit('Buffer-only gate requires isolated HLS without other profiles')
    if sum((args.run_non_pro_stock232,args.run_non_pro_ubuntu225,args.run_non_pro_amd_linux225))!=1:raise SystemExit('Choose one explicit commissioned target')
    amd=args.run_non_pro_amd_linux225
    ubuntu=args.run_non_pro_ubuntu225 or amd
    if args.native_runtime and not (amd and args.task=='TRANSPORT-044' and args.remote_parity=='800'):raise SystemExit('Native runtime requires exact044/AMD225/800 scope')
    if amd and (args.task!='TRANSPORT-044' or args.remote_parity!='800' or args.fault!='none' or args.native_takeover or args.runtime_rate or args.healthy_only or args.buffer_adaptive or args.outage_test or args.remote_source or args.player!='media3'):raise SystemExit('Native AMD requires isolated044/800/Media3 scope')
    if not amd and args.task=='TRANSPORT-044':raise SystemExit('Native044 requires its explicit AMD host flag')
    if args.run_non_pro_ubuntu225 and not args.outage_test and (args.task!='TRANSPORT-031' or not args.remote_parity or args.fault!='none' or args.native_takeover or args.runtime_rate or args.healthy_only or args.buffer_adaptive):raise SystemExit('Ubuntu225 qualification requires isolated NVIDIA remote parity')
    if args.outage_test and (not ubuntu or args.task!='TRANSPORT-034' or args.remote_parity or args.fault!='none' or args.native_takeover or args.runtime_rate or args.healthy_only or args.buffer_adaptive):raise SystemExit('Outage gate requires isolated034/225')
    if not ubuntu and args.task=='TRANSPORT-031':raise SystemExit('NVIDIA gate requires explicit225')
    web=ROOT.parent.parent / 'projects/opensagetv-vibe-WebClient-Plugin'
    if not web.is_dir():web=ROOT.parent/'web-client-plugin'
    spec=importlib.util.spec_from_file_location('stock_commission',web/'scripts/commission-mobile.py')
    C=importlib.util.module_from_spec(spec);spec.loader.exec_module(C);cfg=C.configuration('ubuntu_amd' if amd else 'ubuntu_gpu' if ubuntu else 'vibe')
    if amd and not (cfg.get('qualification_profile')=='amd-linux225' and cfg.get('server_platform')=='linux-native'):raise RuntimeError('Exact native AMD identity required')
    target='192.168.10.225' if ubuntu else '192.168.10.232'
    name='sagetvopen-sagetv-server-java11-gpu' if ubuntu else CONTAINER
    if cfg['address']!=target or cfg['unraid_container_name']!=name:raise RuntimeError('Wrong namespace')
    activity=C.activity(cfg)
    idle_deadline=time.monotonic()+90
    while not activity.get('safeToRestart') and activity.get('recordingCount')==0 and activity.get('connectedClientCount')==0:
        contexts=C.request(cfg,'/v1/control',{'action':'ui.list'},mcp=True).get('contexts',[])
        if not set(contexts).issubset({'444556303031'}) or time.monotonic()>=idle_deadline:break
        time.sleep(1);activity=C.activity(cfg)
    if activity.get('safeToRestart') is not True:raise RuntimeError('Independent initial idle required')
    task='HLS-003' if args.runtime_rate else ('HLS-001' if args.hls and args.fault!='none' else 'HLS-002') if args.hls else 'EXPERIENCE-002'
    if args.buffer_adaptive:task='HLS-005'
    if args.remote_parity:task=args.task
    if args.native_takeover:task='TRANSPORT-008'
    if args.outage_test:task=args.task
    output=(ROOT.parent.parent / 'workspace/opensagetv-vibe-android-client/tmp/active')/task;output.mkdir(parents=True,exist_ok=True)
    stamp=time.strftime('%Y%m%dT%H%M%SZ',time.gmtime());result={'passed':False,'rates':[],'server':target+' stock','device':'.25 Non-Pro','player':args.player,'fault':args.fault,'nativeRuntimeRequested':args.native_runtime,'amdLinux225':amd}
    child=None;control=None;remote=None;events=queue.Queue()
    with C.ssh(cfg) as ssh:
        d=json.loads(C.remote(ssh,'docker inspect '+name))[0]
        if d['Name']!='/'+name or (d['HostConfig']['NetworkMode']!='host' if ubuntu else d['HostConfig']['NetworkMode']=='host' or not any(n.get('IPAddress')==target for n in d['NetworkSettings']['Networks'].values())):raise RuntimeError('Container identity not verified')
        identity=d['Id'];pid=int(d['State']['Pid'])
        if pid<=1:raise RuntimeError('Missing network namespace')
        prefix='' if ubuntu else 'nsenter -t '+str(pid)+' -n '
        if C.remote(ssh,prefix+"ss -H -lnt 'sport = :31911'").strip():raise RuntimeError('Preserve occupied31911; no replacement')
        if args.native_takeover and C.remote(ssh,prefix+"ss -H -lnt 'sport = :31912'").strip():raise RuntimeError('Preserve occupied31912')
        protected='docker exec -w /opt/sagetv/server '+name+' sha256sum -c '+('.sagetv-gpu-stock/protected.sha256' if amd else '/usr/local/share/sagetv-stock/protected.sha256')
        if C.remote(ssh,protected).count(': OK')!=20:raise RuntimeError('Protected stock verification failed')
        policy='tc -j qdisc show' if ubuntu else 'tc -j qdisc show dev eth0'
        before_qdisc=C.remote(ssh,prefix+policy)
        def observe(stream,kind):
            for line in stream:events.put((kind,line.rstrip()))
            events.put((kind,None))
        try:
            source=(ROOT/'scripts/direct_network_proxy.py').read_text()
            injected='delay-prepare' if args.fault in ('seek','stop') else args.fault
            control,remote,errors=ssh.exec_command('exec '+prefix+'python3 -u -c '+shlex.quote(source)+(' --namespace-ubuntu225' if ubuntu else ' --namespace-stock232')+' --fault '+injected+(' --remote-parity '+args.remote_parity if args.remote_parity else '')+(' --native-takeover' if args.native_takeover else '')+(' --outage-test' if args.outage_test else ''),timeout=650 if args.remote_parity else 380)
            threading.Thread(target=observe,args=(remote,'proxy'),daemon=True).start()
            deadline=time.monotonic()+20
            while True:
                if time.monotonic()>deadline:raise TimeoutError('Namespace shaper readiness')
                try:kind,line=events.get(timeout=1)
                except queue.Empty:continue
                if line is None:raise RuntimeError('Namespace shaper exited before readiness')
                data=json.loads(line)
                if data.get('ready'):
                    if data.get('proxy')!=target+':31911':raise RuntimeError('Wrong listener witness')
                    break
            print('READY exact '+target+' reverse shaper; no host qdisc/modules/device proxy changes',flush=True)
            command=docker_command();command[-1]='--network-reverse'
            command[-2]=args.player
            if args.healthy_only:command.append('--healthy-only')
            if args.fault!='none':command+=['--quality-fault',args.fault]
            if args.experience:command.append('--experience')
            if args.hls:
                command.append('--hls')
                if args.fault=='none':command.append('--require-responsive-hls')
            if args.runtime_rate:command.append('--runtime-rate')
            if args.buffer_adaptive:command.append('--buffer-adaptive-network')
            if args.candidate_apk:command+=['--candidate-apk',str(args.candidate_apk)]
            if args.remote_parity:
                command=docker_command();command=command[:command.index('scripts/mcp_direct_quality_gate.py')]+['scripts/mcp_transcoded_latency_test.py']
                command[2:2]=['-e','LATENCY_TASK='+task,'-e','LATENCY_MODES=hls','-e','LATENCY_ADAPTIVE=1','-e','LATENCY_PLAYER='+('gsyplayer' if args.player.startswith('gsy-') else args.player),'-e','LATENCY_GSY_ENGINE='+('legacy_exo' if args.player=='gsy-exoplayer' else 'media3'),'-e','LATENCY_LABEL=remote-'+args.remote_parity+'-'+args.player,'-e','LATENCY_REMOTE='+args.remote_parity]
                if not ubuntu and (args.remote_parity=='800' or task=='TRANSPORT-029'):command[2:2]=['-e','LATENCY_RUNTIME=1']
                if args.remote_source:command[2:2]=['-e','LATENCY_REMOTE_RESOLUTION=SOURCE']
            if args.native_takeover:
                command=docker_command();command=command[:command.index('scripts/mcp_direct_quality_gate.py')]+['scripts/mcp_transcoded_latency_test.py']
                command[2:2]=['-e','LATENCY_TASK=TRANSPORT-008','-e','LATENCY_MODES=websocket_ts','-e','LATENCY_LABEL=actual-http-takeover','-e','LATENCY_TAKEOVER=1']
            if args.outage_test:
                command=docker_command();command=command[:command.index('scripts/mcp_direct_quality_gate.py')]+['scripts/mcp_transcoded_latency_test.py']
                command[2:2]=['-e','LATENCY_TASK=TRANSPORT-034','-e','LATENCY_MODES=hls','-e','LATENCY_PLAYER='+('gsyplayer' if args.player.startswith('gsy-') else args.player),'-e','LATENCY_GSY_ENGINE='+('legacy_exo' if args.player=='gsy-exoplayer' else 'media3'),'-e','LATENCY_RUNTIME=1','-e','LATENCY_ADAPTIVE=1','-e','LATENCY_SKIP_OVERRIDES=1','-e','LATENCY_START_ONLY=1','-e','LATENCY_HLS_OUTAGE=1','-e','LATENCY_LABEL=hls-actual-outage-'+args.player]
            command=[('SAGETV_ARTIFACT_DIR=/workspace/opensagetv-vibe-android-client/tmp/active/'+task) if value.startswith('SAGETV_ARTIFACT_DIR=') else value for value in command]
            if ubuntu:command=['SAGETV_TEST_SERVER_ALIAS=ubuntu_gpu' if value=='SAGETV_TEST_SERVER_ALIAS=vibe' else value for value in command]
            if amd:
                command=['SAGETV_TEST_SERVER_ALIAS=ubuntu_amd' if value=='SAGETV_TEST_SERVER_ALIAS=ubuntu_gpu' else value for value in command]
                command=['LATENCY_LABEL=native-amd-network-'+('native' if args.native_runtime else 'switch') if value.startswith('LATENCY_LABEL=') else value for value in command]
                command[2:2]=['-e','LATENCY_GPU_BACKEND=vaapi']
                if args.native_runtime:command[2:2]=['-e','LATENCY_RUNTIME=1']
            child=subprocess.Popen(command,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,encoding='utf-8',errors='replace')
            threading.Thread(target=observe,args=(child.stdout,'child'),daemon=True).start();deadline=time.monotonic()+(590 if args.remote_parity else 360)
            while True:
                if time.monotonic()>deadline:raise TimeoutError('Bounded network qualification deadline')
                try:kind,line=events.get(timeout=1)
                except queue.Empty:continue
                if kind=='proxy':
                    if line is None:raise RuntimeError('Namespace shaper stopped during physical gate')
                    continue
                if line is None:break
                result.setdefault('childOutputTail',[]).append(line[:500])
                del result['childOutputTail'][:-25]
                if amd and args.native_runtime and line.startswith('{'):
                    try:receipt=json.loads(line)
                    except ValueError:receipt={}
                    if receipt.get('passed') is True and receipt.get('file'):
                        prefix_path='/workspace/android-client/'
                        if not receipt['file'].startswith(prefix_path):raise RuntimeError('Unexpected native result path')
                        proof=(ROOT/receipt['file'][len(prefix_path):]).resolve()
                        if not proof.is_relative_to(((ROOT.parent.parent / 'workspace/opensagetv-vibe-android-client/tmp/active/TRANSPORT-044')).resolve()):raise RuntimeError('Native proof outside owning task')
                        raw=proof.read_bytes();data=json.loads(raw)
                        if not data.get('passed') or len(data['rows'])!=1:raise RuntimeError('Native result did not pass its isolated row')
                        native=data['rows'][0]['remote']
                        if native.get('inPlace') is not True:raise RuntimeError('Native result used switching')
                        for phase in ('Pressure','Recovery'):
                            before=native.get('nativeEncoderBefore'+phase);after_identity=native.get('nativeEncoderAfter'+phase)
                            if not isinstance(before,dict) or set(before)!={'pid','startTicks'} or int(before['pid'])<=0 or int(before['startTicks'])<=0 or before!=after_identity:raise RuntimeError('Missing/changed native encoder identity at '+phase)
                        result['nativeIdentityProof']={'source':str(proof),'sha256':hashlib.sha256(raw).hexdigest(),**{k:v for k,v in native.items() if k.startswith('nativeEncoder')},'safeKbps':native['safeSeekRateKbps'],'recoveredKbps':data['rows'][0]['final']['mimDirectVideoTargetKbps']}
                if line.startswith(('READY','PASS','WAIT','OBSERVED','PHASE')):print(line,flush=True)
                if args.outage_test and line.startswith(('READY start owned HLS outage','READY restore owned HLS delivery')):
                    enabled=line.startswith('READY start')
                    control.write(json.dumps({'mediaOutage':enabled})+'\n');control.flush()
                    result.setdefault('outageControls',[]).append({'enabled':enabled,'timestampMs':round(time.time()*1000)})
                rate=2400 if line.startswith('READY production automatic-quality') else 12000 if line.startswith('OBSERVED actual candidate rendered-frame commit;') else None
                if line.startswith('OBSERVED actual in-place bitrate applied;'):rate=12000
                if args.remote_parity and line.startswith('OBSERVED remote seek retained safe rate;'):rate=12000
                if rate:
                    control.write(json.dumps({'rateKbps':rate})+'\n');control.flush()
                    result['rates'].append({'kbps':rate,'timestampMs':round(time.time()*1000)})
                    print('SHAPED published TS bodies '+str(rate)+'kbps',flush=True)
            result['childExitCode']=child.wait(timeout=10)
            if result['childExitCode']:raise RuntimeError('Physical gate failed; retain its exact quality report')
            if amd and args.native_runtime and 'nativeIdentityProof' not in result:raise RuntimeError('Native identity proof was not observed')
            result['passed']=args.outage_test or args.native_takeover or args.healthy_only or args.fault!='none' or len(result['rates'])==(1 if args.remote_parity else 2)
        except BaseException as error:
            result['failure']=type(error).__name__+': '+str(error)[:250];raise
        finally:
            if child is not None and child.poll() is None:
                ps=subprocess.run(['docker','exec','opensagetv-vibe-dev','ps','-eo','pid,args'],capture_output=True,text=True,timeout=15)
                exact=' '.join(command[command.index('/opt/opensagetv-vibe/android-python/bin/python3'):])
                matches=[line.strip().split(None,1)[0] for line in ps.stdout.splitlines() if len(line.strip().split(None,1))==2 and line.strip().split(None,1)[1]==exact]
                if len(matches)==1:subprocess.run(['docker','exec','opensagetv-vibe-dev','kill','-TERM',matches[0]],check=True,timeout=15)
                try:child.wait(timeout=55)
                except subprocess.TimeoutExpired:result['driverCleanupError']='Owned device restoration remains incomplete'
            if control is not None:
                try:control.write('{"stop":true}\n');control.flush();control.close()
                except Exception:pass
                deadline=time.monotonic()+15
                while time.monotonic()<deadline:
                    try:kind,line=events.get(timeout=1)
                    except queue.Empty:continue
                    if kind!='proxy' or line is None:continue
                    data=json.loads(line)
                    if data.get('stopped'):result['proxyCounters']=data;break
            after=json.loads(C.remote(ssh,'docker inspect '+name))[0]
            if after['Id']!=identity or int(after['State']['Pid'])!=pid:raise RuntimeError('Namespace changed during cleanup; no stale probe')
            result['listenerRetired']=not bool(C.remote(ssh,prefix+"ss -H -lnt 'sport = :31911'").strip())
            result['networkPolicyUnchanged']=C.remote(ssh,prefix+policy)==before_qdisc
            result['protectedStockFilesVerified']=C.remote(ssh,protected).count(': OK')
            counters=result.get('proxyCounters',{}).get('bytesByRateKbps',{})
            valid_delivery=args.fault=='provider-missing' or bool(counters.get('12000'))
            if args.native_takeover:
                native=result.get('proxyCounters',{}).get('native',{})
                valid_delivery=native.get('faulted')==1 and native.get('httpConnections',0)>0 and native.get('bytes',0)>1048576
                result['listenerRetired']=result['listenerRetired'] and not bool(C.remote(ssh,prefix+"ss -H -lnt 'sport = :31912'").strip())
            if not args.native_takeover and not args.healthy_only and args.fault=='none' and not args.outage_test:valid_delivery=valid_delivery and bool(counters.get(args.remote_parity or '2400'))
            if args.outage_test:valid_delivery=valid_delivery and bool(result.get('proxyCounters',{}).get('faultedRequests')) and len(result.get('outageControls',[]))==2
            if args.fault in ('seek','stop'):
                # The child independently proves TWO real owned producers
                # before seek/STOP. Cancellation can correctly precede the
                # origin's first ready reply, so its optional reply delay may
                # never execute. Do not mislabel that as missing cancellation.
                valid_delivery=valid_delivery and bool(result.get('proxyCounters',{}).get('prepareRequests'))
            elif args.fault!='none':valid_delivery=valid_delivery and bool(result.get('proxyCounters',{}).get('faultedRequests'))
            if not result['listenerRetired'] or not result['networkPolicyUnchanged'] or result['protectedStockFilesVerified']!=20 or not valid_delivery:result['passed']=False
            (output/(stamp+'-reverse-network.json')).write_text(json.dumps(result,indent=2)+'\n')
            summary={key:result.get(key) for key in ('passed','listenerRetired','networkPolicyUnchanged','protectedStockFilesVerified')}
            summary['proxyCounters']={key:value for key,value in result.get('proxyCounters',{}).items() if key!='bufferReports'}
            summary['bufferReportCount']=len(result.get('proxyCounters',{}).get('bufferReports',[]))
            print(json.dumps(summary),flush=True)
    if not result['passed']:raise SystemExit(1)

if __name__=='__main__':run()
