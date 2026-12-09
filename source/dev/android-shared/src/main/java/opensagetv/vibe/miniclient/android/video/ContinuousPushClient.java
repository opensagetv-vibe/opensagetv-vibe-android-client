package opensagetv.vibe.miniclient.android.video;

import opensagetv.vibe.miniclient.ServerInfo;
import opensagetv.vibe.miniclient.prefs.PrefStore;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import static opensagetv.vibe.miniclient.android.video.MimDirectSessionClient.*;

/** Optional control only. All media, seeks and file clocks remain stock Push.
 * No source URL, guessed encoder PID, replacement stream or playback polling. */
public final class ContinuousPushClient {
    private final ExecutorService worker=Executors.newSingleThreadExecutor(r->{Thread t=new Thread(r,"vibe-push-buffer-report");t.setDaemon(true);return t;});
    private String base="",token="",format="",generation="",controller="",state="off";
    private long lifecycle,report,lastReport=-1,warmUntil;
    private boolean busy,audioMenuSupported;
    private long audioRequest;
    private Object playbackOwner;
    private final BufferPressureWindow pressure=new BufferPressureWindow();
    private int applied,maximum;
    public synchronized String format(){return format;}
    public synchronized String state(){return state+(controller.isEmpty()?"":":controller="+controller);}
    public synchronized boolean active(){return !token.isEmpty();}
    public synchronized int currentKbps(){return active()?applied:0;}
    public synchronized int maximumKbps(){return active()?maximum:0;}
    public static final class AudioMenu {
        public final MimAudioTracks tracks;
        private final Object owner;
        private final long lifecycle;
        private final String token,generation;
        private AudioMenu(MimAudioTracks tracks,Object owner,long lifecycle,String token,String generation){
            this.tracks=tracks;this.owner=owner;this.lifecycle=lifecycle;this.token=token;this.generation=generation;
        }
    }
    private boolean audioOwner(Object owner){return owner!=null&&playbackOwner!=null&&(owner==playbackOwner||owner instanceof opensagetv.vibe.miniclient.android.video.gsy.GSYMediaPlayerImpl
        &&((opensagetv.vibe.miniclient.android.video.gsy.GSYMediaPlayerImpl)owner).isPlaybackOwner(playbackOwner));}
    /** On explicit menu open only; never a background source/track poll. */
    public void requestAudioMenu(Object owner,java.util.function.Consumer<AudioMenu> callback){
        final String url,key;final long fence;
        synchronized(this){
            if(!audioMenuSupported||!active()||!audioOwner(owner)){callback.accept(null);return;}
            url=base;key=token;fence=lifecycle;
        }
        worker.execute(()->{
            AudioMenu menu=null;
            try {
                Response response=request("GET",url,"/v1/push/audio-menu?token="+key,1000,1500);
                String generation=stringValue(response.body,"menuGeneration","");
                MimAudioTracks tracks=response.status==200?MimAudioTracks.parse(response.body):null;
                synchronized(this){if(fence==lifecycle&&key.equals(token)&&audioOwner(owner)&&tracks!=null&&generation.matches("[0-9a-f]{32}"))
                    menu=new AudioMenu(tracks,owner,fence,key,generation);}
            }catch(Exception unavailable){}
            callback.accept(menu);
        });
    }
    public void selectAudio(AudioMenu menu,int index,java.util.function.Consumer<Boolean> callback){
        final String url;final long id;
        synchronized(this){
            boolean present=false;if(menu!=null)for(int track:menu.tracks.ids)present|=track==index;
            if(!present||menu.lifecycle!=lifecycle||!menu.token.equals(token)||!audioOwner(menu.owner)){callback.accept(false);return;}
            url=base;id=++audioRequest;
        }
        worker.execute(()->{
            boolean accepted=false;
            try{
                synchronized(this){if(menu.lifecycle!=lifecycle||!menu.token.equals(token)||!audioOwner(menu.owner)){callback.accept(false);return;}}
                Response response=request("POST",url,"/v1/push/audio-select?token="+menu.token+"&menuGeneration="+menu.generation+
                    "&requestId="+id+"&index="+index,1000,4000);
                accepted=response.status==200&&new org.json.JSONObject(response.body).optBoolean("accepted",false);
            }catch(Exception unavailable){}
            callback.accept(accepted);
        });
    }
    public void prepare(ServerInfo server,PrefStore prefs) {
        boolean runtime=prefs.getBoolean(PrefStore.Keys.mim_direct_adaptive_quality,false);
        if(runtime&&!prefs.getBoolean(PrefStore.Keys.mim_direct_runtime_rate,false)){
            synchronized(this){state="fixed_rate_switching_unavailable";}runtime=false;
        }
        String backend=ActivePlayerSessionOverrides.resolveBackend(prefs.getString(PrefStore.Keys.default_player,"exoplayer"));
        String delegate=prefs.getString(PrefStore.Keys.gsy_player_engine,"auto");
        if(runtime&&!("media3".equals(backend)||"exoplayer".equals(backend)||"gsyplayer".equals(backend)&&
             ("media3".equals(delegate)||"legacy_exo".equals(delegate)))){
            synchronized(this){state="fixed_rate_player_unqualified";}runtime=false;
        }
        if(server==null||server.address==null||server.address.trim().isEmpty())return;
        String host=server.address.trim();if(host.indexOf(':')>=0&&!host.startsWith("["))host="["+host+"]";
        int port;try{port=Integer.parseInt(prefs.getString(PrefStore.Keys.fixed_caption_side_channel_port,"31910"));}
        catch(NumberFormatException invalid){return;}
        if(port<1024||port>65535)return;
        String candidate="http://"+host+":"+port;
        final long fence;synchronized(this){fence=lifecycle;}
        String phase="metadata";
        try {
            MimDirectSessionClient.Response cap=MimDirectSessionClient.readCapabilities((connectMs,readMs)->{
                Response response=request("GET",candidate,"/v1/capabilities",connectMs,readMs);
                return new MimDirectSessionClient.Response(response.status,response.body);
            });
            boolean control=cap.status==200&&java.util.regex.Pattern.compile("\"continuousPushRevision\"\\s*:\\s*1\\s*[,}]").matcher(cap.body).find();
            boolean pipeline=cap.status==200&&java.util.regex.Pattern.compile("\"pushPipelineRevision\"\\s*:\\s*1\\s*[,}]").matcher(cap.body).find();
            boolean startup=runtime&&cap.status==200&&java.util.regex.Pattern.compile("\"continuousPushStartupRevision\"\\s*:\\s*1\\s*[,}]").matcher(cap.body).find();
            boolean menu=cap.status==200&&java.util.regex.Pattern.compile("\"continuousPushAudioMenuRevision\"\\s*:\\s*1\\s*[,}]").matcher(cap.body).find();
            runtime=runtime&&control;
            if(!runtime&&!pipeline){
                synchronized(this){if(fence==lifecycle)state="fixed_rate_provider_unavailable";}return;
            }
            int min=runtime?Integer.parseInt(prefs.getString(PrefStore.Keys.mim_direct_minimum_kbps,"250")):250;
            int max=prefs.getFixedEncodingVideoBitrateKBPS();
            phase="reservation";
            Response reserved=request("POST",candidate,(runtime?"/v1/push/reserve":"/v1/push/pipeline")+"?minimumKbps="+min+"&videoKbps="+max+(startup?"&startupPolicy=true":"")+outputQuery(prefs),1000,4000);
            String key=stringValue(reserved.body,"token",""),profile=stringValue(reserved.body,"fixedFormat","");
            if(reserved.status!=200||!key.matches("[0-9a-f]{32}")||
               !profile.matches("vibepush_[0-9a-f]{32};[A-Za-z0-9_=;.]+")){
                synchronized(this){state="fixed_rate_output_unqualified";}return;
            }
            synchronized(this){
                if(fence!=lifecycle){worker.execute(()->{try{request("POST",candidate,"/v1/push/teardown?token="+key,750,1000);}catch(Exception ignored){}});return;}
                base=candidate;token=key;format=profile;maximum=applied=max;state="warming-up";audioMenuSupported=menu;
            }
        }catch(Exception unavailable){
            org.slf4j.LoggerFactory.getLogger(ContinuousPushClient.class).warn(
                    "Push control unavailable during {} ({})",phase,unavailable.getClass().getSimpleName());
            synchronized(this){state="fixed_rate_control_unavailable";}
        }
    }
    static String outputQuery(PrefStore prefs)throws java.io.UnsupportedEncodingException {
        // These selectors are inactive/retained Fixed defaults in Push. Never
        // apply a saved HLS VAAPI/HEVC/MKV choice to a qualified H.264 server profile.
        String query="&outputRevision=1&encoderPolicy=server&videoCodec=auto&container=mpegts&remux=needed";
        for(String[] value:new String[][]{{"resolution",prefs.getFixedEncodingVideoResolution()},
                {"frameRate",prefs.getFixedEncodingFPS()},{"audioCodec",prefs.getFixedEncodingAudioCodec()},
                {"audioKbps",prefs.getString("fixed_encoding/audio_bitrate_kbps","128")},
                {"audioChannels",prefs.getFixedEncodingAudioChannels()}})
            query+="&"+value[0]+"="+java.net.URLEncoder.encode(value[1],"UTF-8");
        return query;
    }
    /** Ordered OPENURL binds callbacks and retires in-flight reports, not media. */
    public synchronized void source(Object owner){
        if(!active())return;
        playbackOwner=owner;lifecycle++;generation=controller="";busy=false;
        lastReport=-1;warmUntil=System.nanoTime()/1000000L+8000;pressure.reset();state="warming-up";
        // Keep report IDs monotonic for this reserved profile across sources.
    }
    public synchronized void releaseOwner(Object owner){
        if(playbackOwner!=owner)return;
        playbackOwner=null;lifecycle++;generation=controller="";busy=false;
        lastReport=-1;pressure.reset();state=active()?"awaiting-source":"off";
    }
    public synchronized void presented(Object owner){
        if(owner==null||owner!=playbackOwner||!active())return;
        warmUntil=System.nanoTime()/1000000L+8000;pressure.reset();
    }
    public synchronized void buffering(Object owner,boolean value,boolean eligible){
        if(owner==null||owner!=playbackOwner)return;
        pressure.observe(value,active()&&eligible&&System.nanoTime()/1000000L>=warmUntil);
    }
    public void observe(Object owner,long bufferMs,boolean buffering,boolean eligible) {
        final String url,key,epoch;final long fence,id;
        synchronized(this){
            long now=System.nanoTime()/1000000L;
            if(owner==null||owner!=playbackOwner||token.isEmpty()||busy||!BufferReportCadence.due(now,lastReport))return;
            lastReport=now;busy=true;url=base;key=token;epoch=generation;fence=lifecycle;id=++report;
            eligible=eligible&&now>=warmUntil;
            pressure.observe(buffering,eligible);
            buffering=pressure.report(eligible);
        }
        final boolean ready=eligible;
        final boolean pressureObserved=buffering;
        worker.execute(()->{
            try {
                synchronized(this){if(fence!=lifecycle)return;}
                Response response=request("POST",url,"/v1/push/buffer?token="+key+"&generation="+epoch+"&reportId="+id+
                    "&bufferMs="+bufferMs+"&buffering="+pressureObserved+"&eligible="+ready,1000,1500);
                synchronized(this){
                    if(fence!=lifecycle||!key.equals(token))return;
                    if(response.status!=200){state="control_unavailable_bitrate_held";return;}
                    String next=stringValue(response.body,"generation","");
                    if(!next.isEmpty()&&!next.matches("[0-9]{1,12}-[0-9]{1,20}"))return;
                    if(!next.equals(generation)){generation=next;warmUntil=System.nanoTime()/1000000L+8000;pressure.reset();}
                    state=stringValue(response.body,"state","unknown");
                    String idValue=stringValue(response.body,"testSessionId","");
                    if(idValue.matches("[0-9a-f]{32}"))controller=idValue;
                    int current=(int)longValue(response.body,"appliedKbps",0);
                    if(current>=250&&current<=maximum)applied=current;
                }
            }catch(Exception unavailable){synchronized(this){if(fence==lifecycle)state="control_unavailable_bitrate_held";}}
            finally{synchronized(this){if(fence==lifecycle)busy=false;}}
        });
    }
    public void stop(){
        final String url,key;
        synchronized(this){url=base;key=token;lifecycle++;playbackOwner=null;token=base=format=generation=controller="";busy=false;audioMenuSupported=false;audioRequest=0;report=0;lastReport=-1;state="off";pressure.reset();}
        if(!key.isEmpty())worker.execute(()->{try{request("POST",url,"/v1/push/teardown?token="+key,750,1000);}catch(Exception ignored){}});
    }
}
