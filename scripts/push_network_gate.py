"""Run the bounded Push shaper in the exact232 namespace, with existing MCP
activity/stock guards and one Non-Pro actor. External test-only control."""
import argparse,importlib.util,json,queue,shlex,subprocess,threading,time
from pathlib import Path
from direct_network_gate import docker_command,CONTAINER
ROOT=Path(__file__).resolve().parents[1]
def commission_path(parent=ROOT.parent):
 for name in ('opensagetv-vibe-WebClient-Plugin','web-client-plugin'):
  candidate=parent/name/'scripts/commission-mobile.py'
  if candidate.is_file():return candidate
 raise FileNotFoundError('Commissioned Web Client project is not mounted')

def run():
 parser=argparse.ArgumentParser();parser.add_argument('--run-non-pro-stock232',action='store_true');parser.add_argument('--kbps',choices=('800','2000'),required=True);parser.add_argument('--task',choices=('TRANSPORT-010','TRANSPORT-029'),default='TRANSPORT-010');args=parser.parse_args()
 assert args.run_non_pro_stock232,'Explicit commissioned test required'
 spec=importlib.util.spec_from_file_location('c',commission_path());c=importlib.util.module_from_spec(spec);spec.loader.exec_module(c);cfg=c.configuration()
 assert cfg['address']=='192.168.10.232' and cfg['unraid_container_name']==CONTAINER
 out=(ROOT.parent.parent / 'workspace/opensagetv-vibe-android-client/tmp/active')/args.task;out.mkdir(parents=True,exist_ok=True)
 result={'passed':False,'profileKbps':int(args.kbps),'physicalVpn':False};child=None;control=None
 try:
  with c.ssh(cfg) as ssh:
   assert c.activity(cfg).get('safeToRestart') is True,'Independent idle required'
   identity=json.loads(c.remote(ssh,'docker inspect '+CONTAINER))[0]
   assert identity['Name']=='/'+CONTAINER and identity['HostConfig']['NetworkMode']!='host'
   assert any(v.get('IPAddress')==cfg['address'] for v in identity['NetworkSettings']['Networks'].values())
   prefix='nsenter -t '+str(int(identity['State']['Pid']))+' -n '
   assert not c.remote(ssh,prefix+"ss -H -lnt 'sport = :31913'").strip(),'Preserve occupied listener'
   stock='docker exec -w /opt/sagetv/server '+CONTAINER+' sha256sum -c /usr/local/share/sagetv-stock/protected.sha256'
   assert c.remote(ssh,stock).count(': OK')==20
   before=c.remote(ssh,prefix+'tc -j qdisc show dev eth0')
   source=(ROOT/'scripts/push_network_proxy.py').read_text()
   control,remote,errors=ssh.exec_command('exec '+prefix+'python3 -u -c '+shlex.quote(source)+' '+args.kbps,timeout=440)
   ready=json.loads(remote.readline());assert ready.get('ready') and ready.get('port')==31913
   print('READY exact232 Non-Pro media-only Push shaping '+args.kbps,flush=True)
   command=docker_command();command=command[:command.index('scripts/mcp_direct_quality_gate.py')]+['scripts/mcp_transcoded_latency_test.py']
   command[2:2]=['-e','LATENCY_TASK='+args.task,'-e','LATENCY_MODES=transcoded_push','-e','LATENCY_ADAPTIVE=1','-e','LATENCY_RUNTIME=1','-e','LATENCY_PUSH_REMOTE='+args.kbps,'-e','LATENCY_LABEL=push-remote-'+args.kbps+'-cadence']
   child=subprocess.Popen(command,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,encoding='utf-8',errors='replace')
   events=queue.Queue()
   def collect():
    for line in child.stdout:events.put(line.rstrip())
    events.put(None)
   threading.Thread(target=collect,daemon=True).start();deadline=time.monotonic()+380
   try:
    while True:
     assert time.monotonic()<deadline,'Bounded Push gate expired'
     try:line=events.get(timeout=1)
     except queue.Empty:continue
     if line is None:break
     print(line,flush=True)
     result.setdefault('childOutput',[]).append(line[:500])
     if line.startswith('READY restore Push capacity'):
      assert not result.get('restoredCapacity'),'Only one ordered capacity restoration'
      control.write(json.dumps({'rate':12000})+'\n');control.flush();result['restoredCapacity']=True
    result['childExitCode']=child.wait(timeout=10);assert result['childExitCode']==0,'Affected consumer gate failed'
   finally:
    if child.poll() is None:child.terminate();child.wait(timeout=45)
    control.write(json.dumps({'stop':True})+'\n');control.flush()
    result['proxy']=json.loads(remote.readline())
    assert result['proxy'].get('closed') and result['proxy'].get('mediaConnections',0)>0
    assert not c.remote(ssh,prefix+"ss -H -lnt 'sport = :31913'").strip(),'Owned listener did not retire'
    assert c.remote(ssh,prefix+'tc -j qdisc show dev eth0')==before,'External network policy changed'
    assert c.remote(ssh,stock).count(': OK')==20
   assert result.get('restoredCapacity') and result['proxy']['bytesByKbps'].get(args.kbps,0)>0 and result['proxy']['bytesByKbps'].get('12000',0)>0
   result['passed']=True
 except BaseException as error:
  result['failure']={'type':type(error).__name__,'message':str(error)};raise
 finally:
  if child is not None and child.poll() is None:child.terminate();child.wait(timeout=45)
  path=out/(time.strftime('%Y%m%dT%H%M%SZ',time.gmtime())+'-push-network-'+args.kbps+'.json');path.write_text(json.dumps(result,indent=2)+'\n')
 print(json.dumps({'passed':True,'file':str(path)}))
if __name__=='__main__':run()
