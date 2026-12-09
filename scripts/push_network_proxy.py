"""Bounded external Non-Pro/stock232 Push-only rate shaper. No production code,
Core edits, qdisc, global device proxy, payload logging or arbitrary forwarding.
The eight-byte stock handshake identifies media separately from GFX/control."""
import json,socket,threading,time,sys
TARGET='192.168.10.232';DEVICE='192.168.10.25';PORT=31913
CLIENT=bytes.fromhex('444556303031')

def media_kind(header):
 if len(header)!=8 or header[0]!=1 or header[1:7]!=CLIENT or header[7] not in (0,1,5):
  raise ValueError('Only exact commissioned stock UI/media handshakes')
 return header[7]==1

class Budget:
 def __init__(self,rate):
  if rate not in (800,2000,12000):raise ValueError('Closed rates')
  self.rate=rate;self.next=0.;self.bytes={};self.lock=threading.Lock()
 def change(self,rate):
  if rate!=12000:raise ValueError('Only capacity restoration')
  with self.lock:self.rate=rate;self.next=time.monotonic()
 def delay(self,count):
  with self.lock:
   rate=self.rate;now=time.monotonic();self.next=max(now,self.next)+count*8/(rate*1000)
   self.bytes[rate]=self.bytes.get(rate,0)+count;delay=max(0,self.next-now)
  return delay

def run():
 rate=int(sys.argv[1]);assert rate in (800,2000)
 with socket.socket(socket.AF_INET,socket.SOCK_DGRAM) as route:
  route.connect((TARGET,31099));assert route.getsockname()[0]==TARGET,'Exact232 namespace only'
 budget=Budget(rate);stop=threading.Event();lock=threading.Lock();sockets=set();workers=[];slots=threading.BoundedSemaphore(4)
 counters={'mediaConnections':0,'gfxConnections':0,'mediaBytesDelivered':0}
 def track(s):
  with lock:sockets.add(s)
 def close(s):
  if s is None:return
  with lock:sockets.discard(s)
  try:s.shutdown(socket.SHUT_RDWR)
  except OSError:pass
  s.close()
 def handle(client,address):
  upstream=None
  try:
   if address[0]!=DEVICE:return
   client.settimeout(5);header=b''
   while len(header)<8:
    data=client.recv(8-len(header))
    if not data:return
    header+=data
   media=media_kind(header)
   upstream=socket.socket();upstream.setsockopt(socket.SOL_SOCKET,socket.SO_RCVBUF,16384);upstream.settimeout(15)
   upstream.connect(('127.0.0.1',31099));track(upstream);upstream.sendall(header)
   ack=upstream.recv(1);client.sendall(ack)
   if ack!=b'\x02':return
   client.settimeout(420);upstream.settimeout(420) # whole test has a420s owner deadline
   with lock:counters['mediaConnections' if media else 'gfxConnections']+=1
   def replies():
    try:
     while not stop.is_set():
      data=client.recv(4096)
      if not data:break
      upstream.sendall(data)
    except OSError:pass
    finally:
     try:upstream.shutdown(socket.SHUT_RDWR)
     except OSError:pass
   thread=threading.Thread(target=replies,daemon=True);thread.start()
   while not stop.is_set():
    data=upstream.recv(8192)
    if not data:break
    if media and stop.wait(budget.delay(len(data))):break
    client.sendall(data)
    if media:
     with lock:counters['mediaBytesDelivered']+=len(data)
  except (OSError,ValueError):pass
  finally:close(upstream);close(client);slots.release()
 listener=socket.socket();listener.bind((TARGET,PORT));listener.listen(4);listener.settimeout(.25)
 def commands():
  try:
   for line in sys.stdin:
    command=json.loads(line)
    if command=={'rate':12000}:budget.change(12000)
    elif command=={'stop':True}:break
    else:raise ValueError('Closed external test command')
  finally:stop.set()
 threading.Thread(target=commands,daemon=True).start()
 print(json.dumps({'ready':True,'port':PORT,'target':TARGET,'device':DEVICE,'rate':rate}),flush=True)
 try:
  deadline=time.monotonic()+420
  while not stop.is_set() and time.monotonic()<deadline:
   try:client,address=listener.accept()
   except socket.timeout:continue
   if not slots.acquire(False):client.close();continue
   track(client);thread=threading.Thread(target=handle,args=(client,address),daemon=True);workers.append(thread);thread.start()
 finally:
  stop.set();listener.close()
  with lock:remaining=list(sockets)
  for s in remaining:close(s)
  for thread in workers:thread.join(2)
  print(json.dumps({'closed':True,'bytesByKbps':budget.bytes,**counters}),flush=True)
if __name__=='__main__':run()
