package opensagetv.vibe.miniclient.android;

import android.app.Activity;
import android.app.Application;
import android.app.Service;
import android.content.Context;
import android.content.Intent;
import android.content.pm.PackageInfo;
import android.content.pm.PackageManager;
import android.os.Build;

//import org.slf4j.Logger;
//import org.slf4j.LoggerFactory;



import java.io.BufferedReader;
import java.io.File;
import java.io.FileReader;
import java.io.IOException;

import opensagetv.vibe.miniclient.MiniClient;
import opensagetv.vibe.miniclient.android.util.Logger;
import opensagetv.vibe.miniclient.prefs.PrefStore;
import opensagetv.vibe.miniclient.android.diagnostics.DiagnosticSessionSpool;
import opensagetv.vibe.miniclient.android.diagnostics.ServerDiagnosticExporter;
import opensagetv.vibe.miniclient.android.diagnostics.ClientDiagnosticWebService;
import opensagetv.vibe.miniclient.android.video.FixedCaptionSideChannelClient;
import opensagetv.vibe.miniclient.android.video.MimDirectSessionClient;

/**
 * Created by seans on 12/10/15.
 */
public class MiniclientApplication extends Application
{
    MiniClient client = null;
    //static final Logger log = LoggerFactory.getLogger(MiniclientApplication.class);
    static final Logger log = Logger.getLogger(MiniclientApplication.class);
    private static MiniclientApplication INSTANCE = null;
    private int versionCode;
    private String versionName;
    private final BackgroundSessionOwner backgroundSessionOwner = new BackgroundSessionOwner();
    private final FixedCaptionSideChannelClient fixedCaptionSideChannel =
            new FixedCaptionSideChannelClient();
    private final MimDirectSessionClient mimDirectSession = new MimDirectSessionClient();

    public static MiniclientApplication get() {
        return INSTANCE;
    }

    public static MiniclientApplication get(Context ctx)
    {
        if (ctx == null) return get();
        return (MiniclientApplication) ctx.getApplicationContext();
    }

    public MiniClient getClient()
    {
        return client;
    }

    public BackgroundSessionOwner getBackgroundSessionOwner()
    {
        return backgroundSessionOwner;
    }

    public FixedCaptionSideChannelClient getFixedCaptionSideChannel()
    {
        return fixedCaptionSideChannel;
    }

    public MimDirectSessionClient getMimDirectSession()
    {
        return mimDirectSession;
    }

    @Override
    public void onCreate()
    {
        super.onCreate();

        MiniclientApplication.INSTANCE = this;
        final android.content.SharedPreferences captionPending=getSharedPreferences("vibe_caption_pending",MODE_PRIVATE);
        fixedCaptionSideChannel.setPendingReservationStore(new opensagetv.vibe.miniclient.android.video.PendingCaptionReservationRecovery.Store(){
            public String read(){return captionPending.getString("pending","");}
            public void write(String value){captionPending.edit().putString("pending",value).commit();}
        });
        registerActivityLifecycleCallbacks(backgroundSessionOwner);
        DiagnosticSessionSpool.start(this);
        ServerDiagnosticExporter.start(this);
        ClientDiagnosticWebService.start(this);
        AndroidMiniClientOptions options = new AndroidMiniClientOptions(this);


        PackageManager manager = this.getPackageManager();

        try
        {
            PackageInfo info = manager.getPackageInfo(this.getPackageName(), PackageManager.GET_ACTIVITIES);
            versionCode = info.versionCode;
            versionName = info.versionName;
        }
        catch (PackageManager.NameNotFoundException e)
        {
            versionCode = -1;
            versionName = "";
            log.logWarning("Unable to get Version Code or Version Name: " + e.getMessage());
        }

        // by default don't use the sdcard
        try
        {
            AppUtil.initLogging(this, options.getPrefs().getBoolean(PrefStore.Keys.use_log_to_sdcard, false));
            AppUtil.setLogLevel(options.getPrefs().getString(PrefStore.Keys.log_level, "warn"));
        }
        catch (Throwable t)
        {
            log.logWarning("Failed to configureList logging", t);
        }

        // start the client instance
        client = new MiniClient(options, Logger.getLogger("MiniClient"));
        client.setPlaybackIntentListener(mimDirectSession::onUserPlaybackCommand);

        try
        {
            Intent i = new Intent(getBaseContext(), MiniclientService.class);
            startService(i);
        }
        catch (Throwable t)
        {
            log.logError("Failed to start MiniClient service", t);
        }

        log.logDebug("-------- LAYOUT: {"+ getResources().getString(R.string.layout) + "} ---------");
    }

    @Override
    public void onTerminate()
    {
        log.logDebug("Destroying MiniClient");
        fixedCaptionSideChannel.stop();
        mimDirectSession.stop();
        DiagnosticSessionSpool.shutdown();
        ServerDiagnosticExporter.shutdown();
        ClientDiagnosticWebService.shutdown();
        if (client != null)
        {
            client.shutdown();
            client = null;
        }
        Intent i = new Intent(getBaseContext(), MiniclientService.class);
        stopService(i);
        unregisterActivityLifecycleCallbacks(backgroundSessionOwner);
        super.onTerminate();
        MiniclientApplication.INSTANCE = null;
    }

    @Override
    public void onLowMemory()
    {
        super.onLowMemory();
    }

    public int getVersionCode()
    {
        return versionCode;
    }

    public String getVersionName()
    {
        return versionName;
    }

    private String getInfo()
    {
        StringBuffer sb = new StringBuffer();
        sb.append("abi: ").append(Build.CPU_ABI).append("\n");
        if (new File("/proc/cpuinfo").exists()) {
            try {
                BufferedReader br = new BufferedReader(new FileReader(new File("/proc/cpuinfo")));
                String aLine;
                while ((aLine = br.readLine()) != null) {
                    sb.append(aLine + "\n");
                }
                if (br != null) {
                    br.close();
                }
            } catch (IOException e) {
                log.logWarning("getInfo() failed", e);

            }
        }
        return sb.toString();
    }
}
