package opensagetv.vibe.miniclient.android.video;

import org.junit.Test;
import static org.junit.Assert.*;
import java.io.*;
import java.net.*;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.util.*;
import java.util.concurrent.atomic.*;

public class OwnedTsInputStreamTest {
    static final String EPOCH=String.join("",Collections.nCopies(64,"a"));
    interface Script { void handle(Request request)throws Exception; }
    static class Request {
        final Socket socket;final String path;final Map<String,String> fields=new HashMap<>();
        Request(Socket socket)throws IOException{
            this.socket=socket;socket.setSoTimeout(3000);StringBuilder h=new StringBuilder();int n;
            while(h.length()<8192&&(n=socket.getInputStream().read())>=0){h.append((char)n);if(h.toString().endsWith("\r\n\r\n"))break;}
            String[] lines=h.toString().split("\r\n");path=lines[0].split(" ")[1];
            for(int i=1;i<lines.length;i++){int at=lines[i].indexOf(':');fields.put(lines[i].substring(0,at).toLowerCase(Locale.ROOT),lines[i].substring(at+1).trim());}
        }
        void write(String text)throws IOException{socket.getOutputStream().write(text.getBytes(StandardCharsets.US_ASCII));}
        void http(byte[] body,long offset,String epoch)throws IOException{
            write("HTTP/1.1 200 OK\r\nConnection: close\r\nContent-Length: "+body.length+"\r\nX-Vibe-Epoch: "+epoch+"\r\nX-Vibe-Byte-Start: "+offset+"\r\n\r\n");socket.getOutputStream().write(body);
        }
        void ws(String epoch,long offset)throws Exception{
            String key=fields.get("sec-websocket-key");String accept=Base64.getEncoder().encodeToString(MessageDigest.getInstance("SHA-1").digest((key+"258EAFA5-E914-47DA-95CA-C5AB0DC85B11").getBytes(StandardCharsets.US_ASCII)));
            write("HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Accept: "+accept+"\r\n\r\n");
            frame(1,("{\"revision\":1,\"epoch\":\""+epoch+"\",\"offset\":"+offset+"}").getBytes(StandardCharsets.US_ASCII));
        }
        void frame(int type,byte[] bytes)throws IOException{
            OutputStream out=socket.getOutputStream();out.write(128|type);
            if(bytes.length<126)out.write(bytes.length);else{out.write(126);out.write(bytes.length>>8);out.write(bytes.length);}
            out.write(bytes);out.flush();
        }
        void tail(int bytes,boolean complete)throws IOException{
            byte[] json=("{\"revision\":1,\"epoch\":\""+EPOCH+"\",\"bytes\":"+bytes+",\"complete\":"+complete+"}").getBytes(StandardCharsets.US_ASCII);
            http(json,0,EPOCH);
        }
    }
    static class Origin implements AutoCloseable {
        final ServerSocket server=new ServerSocket(0,8,InetAddress.getByName("127.0.0.1"));
        final Thread thread;volatile boolean closed;final AtomicReference<Throwable> error=new AtomicReference<>();
        Origin(Script script)throws IOException{
            thread=new Thread(()->{while(!closed)try(Socket socket=server.accept()){script.handle(new Request(socket));}
                catch(Throwable e){if(!closed){error.set(e);break;}}});thread.setDaemon(true);thread.start();
        }
        String url(boolean ws){return "http://127.0.0.1:"+server.getLocalPort()+"/v1/direct/media/"+EPOCH+"/stream.ts?"+(ws?"vibe_ws=1":"vibe_http=1");}
        public void close()throws Exception{closed=true;server.close();thread.join(4000);if(error.get()!=null)throw new AssertionError(error.get());}
    }
    static byte[] readAll(InputStream input)throws IOException{
        ByteArrayOutputStream out=new ByteArrayOutputStream();byte[] bytes=new byte[37];int n;
        while((n=input.read(bytes))!=-1)out.write(bytes,0,n);return out.toByteArray();
    }
    @Test public void api25SafeBase64MatchesTheStandard(){
        Random random=new Random(12);for(int n=0;n<100;n++){byte[] bytes=new byte[n];random.nextBytes(bytes);assertEquals(Base64.getEncoder().encodeToString(bytes),OwnedTsInputStream.base64(bytes));}
    }
    @Test public void onlyExplicitOwnedNativeUrisAreRouted(){
        String url="http://localhost:31910/v1/direct/media/"+EPOCH+"/stream.ts?vibe_http=1";assertTrue(OwnedTsInputStream.applies(url));
        for(String invalid:new String[]{url.replace("http:","https:"),url.replace("localhost:","user:pass@localhost:"),url.replace("vibe_http=1","vibe_http=2"),url+"#x",url.replace("stream.ts","seg_000000.ts")})assertFalse(invalid,OwnedTsInputStream.applies(invalid));
    }
    @Test public void httpResumesExactConsumedOffsetOnceWithoutDuplicatingBytes()throws Exception{
        byte[] source=new byte[1000];new Random(42).nextBytes(source);AtomicInteger media=new AtomicInteger();List<Long> offsets=new ArrayList<>();
        try(Origin origin=new Origin(r->{
            if(r.path.contains("/tail/")){r.tail(1000,media.get()>1);return;}
            long offset=Long.parseLong(r.path.split("offset=")[1]);offsets.add(offset);
            int end=media.incrementAndGet()==1?300:1000;r.http(Arrays.copyOfRange(source,(int)offset,end),offset,EPOCH);
        });OwnedTsInputStream input=new OwnedTsInputStream(origin.url(false),0)){
            input.open();assertArrayEquals(source,readAll(input));assertEquals(Arrays.asList(0L,300L),offsets);assertEquals("http_ts_takeover",input.actualTransport());
        }
    }
    @Test public void websocketInterruptedPayloadTakesOverHttpAtExactByte()throws Exception{
        byte[] source=new byte[1000];new Random(23).nextBytes(source);AtomicInteger http=new AtomicInteger();
        try(Origin origin=new Origin(r->{
            if(r.path.contains("/tail/")){r.tail(source.length,true);return;}
            long offset=Long.parseLong(r.path.split("offset=")[1]);
            if(r.fields.containsKey("upgrade")){
                r.ws(EPOCH,0);OutputStream out=r.socket.getOutputStream();out.write(new byte[]{(byte)130,126,3,(byte)232});out.write(source,0,73);out.flush();return;
            }
            assertEquals(73,offset);http.incrementAndGet();r.http(Arrays.copyOfRange(source,73,source.length),offset,EPOCH);
        });OwnedTsInputStream input=new OwnedTsInputStream(origin.url(true),0)){
            input.open();assertArrayEquals(source,readAll(input));assertEquals(1,http.get());assertEquals("http_ts_takeover",input.actualTransport());
        }
    }
    @Test public void websocketNormalCloseDoesNotBecomeAnHttpReplay()throws Exception{
        byte[] source={0x47,1,2,3};AtomicInteger requests=new AtomicInteger();
        try(Origin origin=new Origin(r->{requests.incrementAndGet();r.ws(EPOCH,0);r.frame(2,source);r.frame(8,new byte[]{3,(byte)232});});OwnedTsInputStream input=new OwnedTsInputStream(origin.url(true),0)){
            input.open();assertArrayEquals(source,readAll(input));assertEquals(1,requests.get());assertEquals("websocket_ts",input.actualTransport());
        }
    }
    @Test public void wrongWebsocketIdentityIsStrictNotHttpFallback()throws Exception{
        AtomicInteger requests=new AtomicInteger();
        try(Origin origin=new Origin(r->{requests.incrementAndGet();r.ws(EPOCH.replace('a','b'),0);});OwnedTsInputStream input=new OwnedTsInputStream(origin.url(true),0)){
            try{input.open();fail("Accepted wrong epoch");}catch(ProtocolException expected){}
            assertEquals(1,requests.get());
        }
    }
    @Test public void wrongHttpIdentityIsStrictAndNoSourceReplay()throws Exception{
        AtomicInteger requests=new AtomicInteger();
        try(Origin origin=new Origin(r->{requests.incrementAndGet();r.http(new byte[0],0,"wrong");});OwnedTsInputStream input=new OwnedTsInputStream(origin.url(false),0)){
            try{input.open();fail("Accepted wrong epoch");}catch(ProtocolException expected){}
            assertEquals(1,requests.get());
        }
    }
    @Test public void closedInputCannotReconnect()throws Exception{
        try(OwnedTsInputStream input=new OwnedTsInputStream("http://localhost:31910/v1/direct/media/"+EPOCH+"/stream.ts?vibe_http=1",0)){
            input.close();try{input.open();fail("reopened closed source");}catch(IOException expected){}
        }
    }
    @Test public void stopCancelsABlockedWebsocketReadWithoutHttpReplay()throws Exception{
        AtomicInteger requests=new AtomicInteger();
        java.util.concurrent.CountDownLatch release=new java.util.concurrent.CountDownLatch(1);
        AtomicReference<Throwable> result=new AtomicReference<>();
        try(Origin origin=new Origin(r->{requests.incrementAndGet();r.ws(EPOCH,0);release.await(4,java.util.concurrent.TimeUnit.SECONDS);});
            OwnedTsInputStream input=new OwnedTsInputStream(origin.url(true),0)){
            input.open();Thread decoder=new Thread(()->{try{input.read();result.set(new AssertionError("Read completed after Stop"));}catch(Throwable stopped){result.set(stopped);}});
            decoder.start();Thread.sleep(50);input.close();decoder.join(1500);release.countDown();
            assertFalse("Stop left a blocked decoder",decoder.isAlive());
            assertTrue(String.valueOf(result.get()),result.get() instanceof IOException);
            assertEquals(1,requests.get());
        }finally{release.countDown();}
    }
}
