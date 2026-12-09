package opensagetv.vibe.miniclient.android.video;
import org.junit.Test;
import static org.junit.Assert.*;
import java.net.ServerSocket;
import java.net.Socket;
import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.lang.reflect.Proxy;
import java.util.concurrent.atomic.AtomicInteger;
import opensagetv.vibe.miniclient.ServerInfo;
import opensagetv.vibe.miniclient.prefs.PrefStore;
public class ContinuousPushClientTest {
    @Test public void audioMenuRejectsMissingCapabilityAndRetiredOwnerWithoutIo()throws Exception {
        ContinuousPushClient client=new ContinuousPushClient();Object owner=new Object();
        java.util.concurrent.atomic.AtomicReference<ContinuousPushClient.AudioMenu> observed=new java.util.concurrent.atomic.AtomicReference<>();
        java.util.concurrent.atomic.AtomicInteger calls=new java.util.concurrent.atomic.AtomicInteger();
        client.requestAudioMenu(owner,menu->{observed.set(menu);calls.incrementAndGet();});
        assertNull(observed.get());assertEquals(1,calls.get());
        java.lang.reflect.Constructor<MimAudioTracks> tracksConstructor=MimAudioTracks.class.getDeclaredConstructor(int[].class,String[].class,int.class);
        tracksConstructor.setAccessible(true);
        MimAudioTracks tracks=tracksConstructor.newInstance(new int[]{0,1},new String[]{"eng","spa"},0);
        java.lang.reflect.Constructor<ContinuousPushClient.AudioMenu> menuConstructor=ContinuousPushClient.AudioMenu.class.getDeclaredConstructor(MimAudioTracks.class,Object.class,long.class,String.class,String.class);
        menuConstructor.setAccessible(true);
        ContinuousPushClient.AudioMenu old=menuConstructor.newInstance(tracks,owner,0L,"old","aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa");
        java.util.concurrent.atomic.AtomicReference<Boolean> accepted=new java.util.concurrent.atomic.AtomicReference<>();
        client.selectAudio(old,1,accepted::set);assertEquals(Boolean.FALSE,accepted.get());
        java.lang.reflect.Field token=ContinuousPushClient.class.getDeclaredField("token");token.setAccessible(true);token.set(client,"old");
        client.source(owner); // changes the source lifecycle; menu was created earlier
        accepted.set(null);client.selectAudio(old,1,accepted::set);assertEquals(Boolean.FALSE,accepted.get());
        token.set(client,"");client.stop();
    }
    @Test public void retiredPlayersCannotResetOrInjectAnotherSourcesShortPressure()throws Exception {
        ContinuousPushClient client=new ContinuousPushClient();Object old=new Object(),current=new Object();
        java.lang.reflect.Field token=ContinuousPushClient.class.getDeclaredField("token");token.setAccessible(true);token.set(client,"owned-test-only");
        java.lang.reflect.Field warm=ContinuousPushClient.class.getDeclaredField("warmUntil");warm.setAccessible(true);
        java.lang.reflect.Field window=ContinuousPushClient.class.getDeclaredField("pressure");window.setAccessible(true);
        BufferPressureWindow pressure=(BufferPressureWindow)window.get(client);
        client.source(old);warm.set(client,0L);client.buffering(old,true,true);
        client.source(current);warm.set(client,0L);
        client.buffering(old,true,true);assertFalse(pressure.report(true));
        client.buffering(current,true,true);client.buffering(current,false,true);
        client.presented(old);client.releaseOwner(old);
        assertTrue(pressure.report(true));assertFalse(pressure.report(true));
        client.observe(old,1000,true,true); // No worker/network or report lease.
        java.lang.reflect.Field busy=ContinuousPushClient.class.getDeclaredField("busy");busy.setAccessible(true);assertFalse(busy.getBoolean(client));
        client.releaseOwner(current);client.buffering(current,true,true);assertFalse(pressure.report(true));
        token.set(client,"");client.stop(); // Never send a request for the stand-in token.
    }
    @Test public void unqualifiedPlayerAndSwitchingNeverReserveOrCreateHls() {
        for(String selection:new String[]{"ijkplayer","switching","off"}){
            PrefStore prefs=(PrefStore)Proxy.newProxyInstance(getClass().getClassLoader(),new Class[]{PrefStore.class},(p,m,a)->{
                if(m.getName().equals("getBoolean")){
                    if(a[0].equals(PrefStore.Keys.mim_direct_adaptive_quality))return !selection.equals("off");
                    if(a[0].equals(PrefStore.Keys.mim_direct_runtime_rate))return !selection.equals("switching");
                    return a[1];
                }
                if(m.getName().equals("getString")){
                    if(a[0].equals(PrefStore.Keys.default_player))return selection.equals("ijkplayer")?"ijkplayer":"media3";
                    return a[1];
                }
                throw new AssertionError("Fallback must not query output/source or a provider");
            });
            ContinuousPushClient owner=new ContinuousPushClient();
            // No usable address: falling through to a network request would fail.
            owner.prepare(new ServerInfo(),prefs);
            assertFalse(owner.active());assertEquals("",owner.format());
            assertEquals(selection.equals("ijkplayer")?"fixed_rate_player_unqualified":
                         selection.equals("switching")?"fixed_rate_switching_unavailable":"off",owner.state());
        }
    }

    @Test public void controlNeverBecomesAHlsProducerAndStopRetiresOnlyItsProfile()throws Exception {
        verifyProfile(true);
    }
    @Test public void captionPipelineNegotiatesWithoutEnablingBitrateAdaptation()throws Exception {
        verifyProfile(false);
    }
    private void verifyProfile(boolean adaptive)throws Exception {
        verifyProfile(adaptive,false);
    }
    @Test public void startupPolicyRequiresExplicitAdaptiveCapability()throws Exception {verifyProfile(true,true);verifyProfile(false,true);}
    @Test public void coldMetadataRetriesOnlyGetAndReservesExactlyOnce()throws Exception {verifyProfile(true,true,true);}
    @Test public void slowReservationIsWaitedForButNeverReplayed()throws Exception {verifyProfile(true,true,false,true);}
    private void verifyProfile(boolean adaptive,boolean startup)throws Exception {
        verifyProfile(adaptive,startup,false);
    }
    private void verifyProfile(boolean adaptive,boolean startup,boolean cold)throws Exception {
        verifyProfile(adaptive,startup,cold,false);
    }
    private void verifyProfile(boolean adaptive,boolean startup,boolean cold,boolean slowReserve)throws Exception {
        ServerSocket server=new ServerSocket(0,8,java.net.InetAddress.getByName("127.0.0.1"));
        AtomicInteger reserve=new AtomicInteger(),reports=new AtomicInteger(),stops=new AtomicInteger(),caps=new AtomicInteger();
        java.util.concurrent.atomic.AtomicReference<String> reservation=new java.util.concurrent.atomic.AtomicReference<>("");
        String key="aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",profile="vibepush_bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb;container=mpegts;videobitrate=4000000;";
        Thread responder=new Thread(()->{while(!server.isClosed())try(Socket socket=server.accept()){
            BufferedReader input=new BufferedReader(new InputStreamReader(socket.getInputStream(),StandardCharsets.US_ASCII));
            String line=input.readLine();if(line==null)continue;
            String request=line.split(" ")[1];String path=request.split("\\?")[0],body;int code=200;
            while((line=input.readLine())!=null&&!line.isEmpty()){}
            if(path.equals("/v1/capabilities")){
                if(caps.incrementAndGet()==1&&cold)Thread.sleep(1100);
                body="{\"continuousPushRevision\":1,\"pushPipelineRevision\":1"+(startup?",\"continuousPushStartupRevision\":1":"")+"}";
            }
            else if(path.equals(adaptive?"/v1/push/reserve":"/v1/push/pipeline")){reservation.set(request);reserve.incrementAndGet();if(slowReserve)Thread.sleep(1800);body="{\"revision\":1,\"token\":\""+key+"\",\"fixedFormat\":\""+profile+"\"}";}
            else if(path.equals("/v1/push/buffer")){reports.incrementAndGet();body="{\"revision\":1,\"generation\":\"123-456\",\"state\":\"applied\",\"appliedKbps\":"+(adaptive?2000:4000)+"}";}
            else if(path.equals("/v1/push/teardown")){stops.incrementAndGet();body="{}";}
            else{code=404;body="{}";}
            byte[] bytes=body.getBytes(StandardCharsets.UTF_8);
            socket.getOutputStream().write(("HTTP/1.1 "+code+" OK\r\nContent-Length: "+bytes.length+"\r\nConnection: close\r\n\r\n").getBytes(StandardCharsets.US_ASCII));
            socket.getOutputStream().write(bytes);socket.getOutputStream().flush();
        }catch(Exception ignored){}});responder.setDaemon(true);responder.start();
        PrefStore prefs=(PrefStore)Proxy.newProxyInstance(getClass().getClassLoader(),new Class[]{PrefStore.class},(p,m,a)->{
            if(m.getName().equals("getBoolean"))return adaptive;
            if(m.getName().equals("getString")){
                if(a[0].equals(PrefStore.Keys.fixed_caption_side_channel_port))return ""+server.getLocalPort();
                return a[1];
            }
            if(m.getName().equals("getFixedEncodingVideoBitrateKBPS"))return 4000;
            if(m.getName().equals("getFixedEncodingAudioCodec"))return "aac";
            if(m.getName().equals("getFixedEncodingAudioChannels"))return "";
            if(m.getName().equals("getFixedRemuxingPreference"))return "needed";
            if(m.getName().equals("getFixedEncodingContainerFormat"))return "mpegts";
            if(m.getName().equals("getFixedEncodingFPS")||m.getName().equals("getFixedEncodingVideoResolution"))return "SOURCE";
            return null;
        });
        ContinuousPushClient owner=new ContinuousPushClient();
        try{
            ServerInfo info=new ServerInfo();info.address="127.0.0.1";owner.prepare(info,prefs);
            assertTrue(owner.active());assertEquals(profile,owner.format());assertEquals(1,reserve.get());
            assertEquals(cold?2:1,caps.get());
            assertTrue(reservation.get().contains("videoCodec=auto"));
            assertTrue(reservation.get().contains("container=mpegts"));
            assertFalse(reservation.get().contains("hardwareBackend"));
            assertEquals(adaptive&&startup,reservation.get().contains("startupPolicy=true"));
            Object playback=new Object();owner.source(playback);owner.presented(playback);owner.observe(playback,18000,false,true);
            long end=System.nanoTime()+3000000000L;
            while(reports.get()==0&&System.nanoTime()<end)Thread.sleep(10);
            while(adaptive&&owner.currentKbps()!=2000&&System.nanoTime()<end)Thread.sleep(10);
            assertEquals(adaptive?2000:4000,owner.currentKbps());assertEquals(1,reports.get());
            owner.stop();assertFalse(owner.active());assertEquals("",owner.format());
            while(stops.get()==0&&System.nanoTime()<end)Thread.sleep(10);
            assertEquals(1,stops.get());
        }finally{owner.stop();server.close();responder.join(2000);}
    }
}
