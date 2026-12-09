package opensagetv.vibe.miniclient.android.video;

import java.io.ByteArrayOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.net.HttpURLConnection;
import java.net.ProtocolException;
import java.net.Socket;
import java.net.InetSocketAddress;
import java.net.URI;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.security.SecureRandom;
import java.util.HashMap;
import java.util.Map;

/** Optional native continuous TS input. Playback/clock/captions stay in the
 * existing player. HTTP takeover is exact-byte/same-epoch and happens at most
 * once per open; no source replay, encoder restart or decoder reset here. */
public final class OwnedTsInputStream extends InputStream {
    private final URI source;
    private final String epoch;
    private volatile Socket socket;
    private volatile HttpURLConnection connection;
    private volatile InputStream input;
    private volatile boolean closed;
    private long consumed,frameRemaining;
    private boolean ws,httpTaken,eof;
    private volatile String actualTransport="opening";
    private java.util.function.Consumer<String> transportObserver;
    public void observeTransport(java.util.function.Consumer<String> observer){transportObserver=observer;}
    public String actualTransport(){return actualTransport;}
    private void transport(String value){actualTransport=value;if(transportObserver!=null)try{transportObserver.accept(value);}catch(RuntimeException ignored){}}
    public static boolean applies(String url){
        try{URI u=URI.create(url);return valid(u)&&("vibe_http=1".equals(u.getRawQuery())||"vibe_ws=1".equals(u.getRawQuery()));}
        catch(RuntimeException invalid){return false;}
    }
    private static boolean valid(URI u){return "http".equals(u.getScheme())&&u.getHost()!=null&&u.getUserInfo()==null&&u.getFragment()==null
        &&u.getPort()>=1024&&u.getPort()<=65535&&u.getPath()!=null&&u.getPath().matches("/v1/direct/media/[0-9a-f]{64}/stream\\.ts");}
    public OwnedTsInputStream(String url,long offset)throws IOException{
        try{source=URI.create(url);}catch(RuntimeException invalid){throw new ProtocolException("invalid_owned_ts_url");}
        if(!applies(url)||offset<0)throw new ProtocolException("invalid_owned_ts_request");
        epoch=source.getPath().split("/")[4];consumed=offset;
    }
    /** Publish the object to the datasource before connecting so cancellation
     * may close a still-opening socket/HTTP request. */
    public void open()throws IOException{
        try{
            if("vibe_ws=1".equals(source.getRawQuery())){
                try{openWs();return;}catch(ProtocolException strict){throw strict;}
                catch(IOException unavailable){closeCurrent();checkOpen();httpTaken=true;}
            }
            openHttp();
        }catch(IOException failure){close();throw failure;}
    }
    private String path(String kind){return source.getPath().replace("/media/","/"+kind+"/")+"?offset="+consumed;}
    private java.net.URL url(String kind)throws IOException{
        try{return new URI("http",null,source.getHost(),source.getPort(),path(kind).split("\\?")[0],"offset="+consumed,null).toURL();}
        catch(java.net.URISyntaxException invalid){throw new ProtocolException("invalid_owned_ts_origin");}
    }
    private void checkOpen()throws IOException{if(closed)throw new IOException("owned_ts_closed");}
    private void openHttp()throws IOException{
        checkOpen();ws=false;HttpURLConnection c=(HttpURLConnection)url("media").openConnection();connection=c;
        c.setInstanceFollowRedirects(false);c.setConnectTimeout(8000);c.setReadTimeout(15000);
        if(c.getResponseCode()!=200||!epoch.equals(c.getHeaderField("X-Vibe-Epoch"))
            ||!Long.toString(consumed).equals(c.getHeaderField("X-Vibe-Byte-Start")))throw new ProtocolException("owned_ts_http_identity");
        input=c.getInputStream();checkOpen();transport(httpTaken?"http_ts_takeover":"http_ts");
    }
    private void openWs()throws IOException{
        checkOpen();Socket s=new Socket();socket=s;s.setTcpNoDelay(true);s.setSoTimeout(15000);
        s.connect(new InetSocketAddress(source.getHost(),source.getPort()),8000);checkOpen();input=s.getInputStream();
        byte[] nonce=new byte[16];new SecureRandom().nextBytes(nonce);String key=base64(nonce);
        s.getOutputStream().write(("GET "+path("media")+" HTTP/1.1\r\nHost: "+source.getRawAuthority()+
            "\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Version: 13\r\nSec-WebSocket-Key: "+key+"\r\n\r\n").getBytes(StandardCharsets.US_ASCII));
        String[] header=header(input).split("\r\n");Map<String,String> fields=new HashMap<String,String>();
        for(int i=1;i<header.length;i++){
            int colon=header[i].indexOf(':');if(colon<=0)throw new ProtocolException("owned_ts_ws_headers");
            if(fields.put(header[i].substring(0,colon).trim().toLowerCase(java.util.Locale.ROOT),header[i].substring(colon+1).trim())!=null)
                throw new ProtocolException("owned_ts_ws_duplicate_header");
        }
        String expected;
        try{expected=base64(MessageDigest.getInstance("SHA-1").digest((key+"258EAFA5-E914-47DA-95CA-C5AB0DC85B11").getBytes(StandardCharsets.US_ASCII)));}
        catch(java.security.NoSuchAlgorithmException unavailable){throw new IOException("ws_digest_unavailable",unavailable);}
        if(!header[0].startsWith("HTTP/1.1 101 ")||!expected.equals(fields.get("sec-websocket-accept"))
            ||!"websocket".equalsIgnoreCase(fields.get("upgrade"))||!"upgrade".equalsIgnoreCase(fields.get("connection")))
            throw new ProtocolException("owned_ts_ws_handshake");
        long length=frame(1);if(length<1||length>256)throw new ProtocolException("owned_ts_ws_metadata_limit");
        byte[] metadata=new byte[(int)length];fully(input,metadata);String witness=new String(metadata,StandardCharsets.US_ASCII);
        if(!witness.equals("{\"revision\":1,\"epoch\":\""+epoch+"\",\"offset\":"+consumed+"}"))throw new ProtocolException("owned_ts_ws_identity");
        ws=true;frameRemaining=0;checkOpen();transport("websocket_ts");
    }
    private static String header(InputStream input)throws IOException{
        StringBuilder out=new StringBuilder();while(out.length()<8192){int b=octet(input);if(b!=9&&b!=10&&b!=13&&(b<32||b>126))throw new ProtocolException("owned_ts_ws_header_char");
            out.append((char)b);if(out.length()>=4&&out.substring(out.length()-4).equals("\r\n\r\n"))return out.substring(0,out.length()-4);}
        throw new ProtocolException("owned_ts_ws_header_limit");
    }
    private static int octet(InputStream in)throws IOException{int b=in.read();if(b<0)throw new java.io.EOFException("owned_ts_unexpected_eof");return b;}
    /** java.util.Base64 is unavailable on the commissioned Android API25. */
    static String base64(byte[] bytes){
        String alphabet="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/";StringBuilder out=new StringBuilder();
        for(int i=0;i<bytes.length;i+=3){
            int n=((bytes[i]&255)<<16)|(i+1<bytes.length?(bytes[i+1]&255)<<8:0)|(i+2<bytes.length?bytes[i+2]&255:0);
            out.append(alphabet.charAt((n>>>18)&63)).append(alphabet.charAt((n>>>12)&63));
            out.append(i+1<bytes.length?alphabet.charAt((n>>>6)&63):'=').append(i+2<bytes.length?alphabet.charAt(n&63):'=');
        }return out.toString();
    }
    private static void fully(InputStream in,byte[] bytes)throws IOException{int at=0,n;while(at<bytes.length){n=in.read(bytes,at,bytes.length-at);if(n<0)throw new java.io.EOFException("owned_ts_truncated_frame");at+=n;}}
    private long frame(int required)throws IOException{
        while(true){
            int first=octet(input),second=octet(input),opcode=first&15;
            if((first&240)!=128||(second&128)!=0)throw new ProtocolException("owned_ts_ws_frame_flags");
            long n=second&127;if(n==126)n=(octet(input)<<8)|octet(input);else if(n==127)throw new ProtocolException("owned_ts_ws_frame_limit");
            if(n>32768||opcode>=8&&n>125)throw new ProtocolException("owned_ts_ws_frame_limit");
            if(opcode==9){byte[] ping=new byte[(int)n];fully(input,ping);pong(ping);continue;}
            if(opcode==10){fully(input,new byte[(int)n]);continue;}
            if(opcode==8){byte[] close=new byte[(int)n];fully(input,close);
                if(n!=2||close[0]!=3||(close[1]&255)!=232)throw new ProtocolException("owned_ts_ws_abnormal_close");
                eof=true;return -1;}
            if(opcode!=required)throw new ProtocolException("owned_ts_ws_frame_type");return n;
        }
    }
    private void pong(byte[] value)throws IOException{
        Socket current=socket;checkOpen();if(current==null)throw new IOException("owned_ts_closed_socket");
        byte[] mask=new byte[4];new SecureRandom().nextBytes(mask);OutputStream out=current.getOutputStream();
        out.write(new byte[]{(byte)138,(byte)(128|value.length)});out.write(mask);
        for(int i=0;i<value.length;i++)out.write(value[i]^mask[i%4]);out.flush();
    }
    public int read()throws IOException{byte[] one=new byte[1];int n=read(one,0,1);return n<0?-1:one[0]&255;}
    public int read(byte[] bytes,int offset,int length)throws IOException{
        if(bytes==null||offset<0||length<0||offset>bytes.length-length)throw new IndexOutOfBoundsException();
        if(length==0)return 0;checkOpen();if(eof)return -1;
        while(true)try{
            int n;
            if(ws){if(frameRemaining==0){frameRemaining=frame(2);if(eof)return -1;if(frameRemaining==0)continue;}
                n=input.read(bytes,offset,(int)Math.min(length,frameRemaining));if(n<0)throw new java.io.EOFException("owned_ts_truncated_frame");frameRemaining-=n;
            }else n=input.read(bytes,offset,length);
            if(n<0){if(complete()){eof=true;return -1;}throw new java.io.EOFException("owned_ts_early_http_eof");}
            consumed+=n;return n;
        }catch(ProtocolException strict){throw strict;}
        catch(IOException lost){
            checkOpen();if(httpTaken)throw lost;httpTaken=true;closeCurrent();openHttp();
        }
    }
    private boolean complete()throws IOException{
        checkOpen();
        HttpURLConnection c=(HttpURLConnection)url("tail").openConnection();
        connection=c;
        c.setInstanceFollowRedirects(false);c.setConnectTimeout(8000);c.setReadTimeout(5000);
        try{
            checkOpen();
            if(c.getResponseCode()!=200)throw new ProtocolException("owned_ts_tail_unavailable");
            ByteArrayOutputStream out=new ByteArrayOutputStream();try(InputStream in=c.getInputStream()){
                byte[] block=new byte[256];int n;while((n=in.read(block))!=-1){if(out.size()+n>512)throw new ProtocolException("owned_ts_tail_limit");out.write(block,0,n);}}
            String value=new String(out.toByteArray(),StandardCharsets.US_ASCII);
            return value.equals("{\"revision\":1,\"epoch\":\""+epoch+"\",\"bytes\":"+consumed+",\"complete\":true}");
        }finally{c.disconnect();if(connection==c)connection=null;}
    }
    private void closeCurrent(){
        HttpURLConnection c=connection;connection=null;if(c!=null)c.disconnect();
        Socket s=socket;socket=null;if(s!=null)try{s.close();}catch(IOException ignored){}
        // Keep the closed stream reference until its replacement is published.
        // A concurrent decoder read must receive IOException, never a null race.
        InputStream in=input;if(in!=null)try{in.close();}catch(IOException ignored){}
    }
    public void close(){closed=true;closeCurrent();}
}
