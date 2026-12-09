package opensagetv.vibe.miniclient.android.diagnostics;

import android.app.*;
import android.content.*;
import android.os.*;
import androidx.preference.PreferenceManager;
import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicBoolean;
import opensagetv.vibe.miniclient.*;
import opensagetv.vibe.miniclient.android.MiniclientApplication;
import opensagetv.vibe.miniclient.android.prefs.AndroidPrefStore;

/** Default-off server export owner, separate from playback and SMB spooling.
 * Periodic work only while the app has a foreground activity; background/exit
 * requests one final best-effort checkpoint, never a blocking player operation.
 */
public final class ServerDiagnosticExporter implements Application.ActivityLifecycleCallbacks,
        SharedPreferences.OnSharedPreferenceChangeListener {
    private static volatile ServerDiagnosticExporter instance;
    private final Application app;
    private final SharedPreferences prefs;
    private final Handler main = new Handler(Looper.getMainLooper());
    private final ExecutorService io = Executors.newSingleThreadExecutor();
    private final AtomicBoolean busy = new AtomicBoolean();
    private final AtomicBoolean automaticDrain = new AtomicBoolean();
    private long lastAutomaticCapture = -30_000L;
    private int foreground;
    private long lastAttempt;
    private final Runnable periodic = new Runnable() {
        @Override public void run() {
            checkpoint("periodic");
            retryAutomatic();
            if ((enabled() || automatic()) && foreground > 0) main.postDelayed(this, 60_000L);
        }
    };

    private ServerDiagnosticExporter(Application application) {
        app = application; prefs = PreferenceManager.getDefaultSharedPreferences(app);
    }
    public static synchronized void start(Application app) {
        if (instance != null) return;
        instance = new ServerDiagnosticExporter(app);
        app.registerActivityLifecycleCallbacks(instance);
        instance.prefs.registerOnSharedPreferenceChangeListener(instance);
    }
    public static void checkpoint(String reason) {
        ServerDiagnosticExporter owner = instance;
        if (owner != null) {
            String incident=AutomaticIncidentQueue.reason(reason);
            if(owner.automatic() && !incident.isEmpty())owner.enqueueAutomatic(reason,incident);
            else owner.enqueue(reason, false);
        }
    }
    public static void uploadNow() {
        ServerDiagnosticExporter owner = instance;
        if (owner != null) owner.enqueue("manual", true);
    }
    public interface Completion { void done(String status); }
    static MiniClientConnection exportSession() {
        ServerDiagnosticExporter owner=instance;
        MiniClientConnection current=owner==null?null:owner.connection();
        return current!=null && current.isConnected()?current:null;
    }
    static boolean receiverAvailable(MiniClientConnection expected) throws Exception {
        ServerDiagnosticExporter owner=instance;
        if(owner==null || expected==null || owner.connection()!=expected || !expected.isConnected())return false;
        int port=Integer.parseInt(owner.prefs.getString(AndroidPrefStore.SERVER_DIAGNOSTICS_PORT,"8272"));
        boolean available=ServerDiagnosticTransport.available(expected.getServerName(),port);
        return available && owner.connection()==expected && expected.isConnected();
    }
    /** Explicit, confirmed one-report opt-in; never enables periodic uploads. */
    static void uploadOnce(MiniClientConnection expected,String details,Completion completion) {
        ServerDiagnosticExporter owner=instance;
        if(owner==null){if(completion!=null)completion.done("Server export unavailable");return;}
        owner.enqueue("manual-once",true,details,true,expected,completion);
    }
    public static synchronized void shutdown() {
        ServerDiagnosticExporter owner = instance;
        if (owner == null) return;
        owner.enqueue("clean-exit", true);
        owner.main.removeCallbacks(owner.periodic);
        owner.prefs.unregisterOnSharedPreferenceChangeListener(owner);
        owner.app.unregisterActivityLifecycleCallbacks(owner);
        owner.io.shutdown(); instance = null;
    }
    private boolean enabled() { return prefs.getBoolean(AndroidPrefStore.SERVER_DIAGNOSTICS_ENABLED, false); }
    private boolean automatic() { return prefs.getBoolean(AndroidPrefStore.AUTOMATIC_INCIDENT_UPLOADS,false); }
    private AutomaticIncidentQueue outbox() throws java.io.IOException {
        return new AutomaticIncidentQueue(new java.io.File(app.getFilesDir(),"automatic-incident-outbox"));
    }
    private synchronized void enqueueAutomatic(String event,String reason) {
        if(!automatic())return;
        MiniClientConnection current=connection();
        if(current==null || current.getServerName()==null || current.getServerName().isEmpty()) {
            automaticStatus("Local evidence retained; no known server destination");return;
        }
        long now=SystemClock.elapsedRealtime();
        if(now-lastAutomaticCapture<30_000L)return; // Group repeated callbacks, never manufacture incidents.
        lastAutomaticCapture=now;
        final String server=current.getServerName();
        final String port=prefs.getString(AndroidPrefStore.SERVER_DIAGNOSTICS_PORT,"8272");
        io.execute(()->{
            try {
                if(!automatic())return;
                DiagnosticBundleManager.Result bundle=DiagnosticBundleManager.create(app,
                        snapshot(current,event)+"\nreportOrigin=automatic\nincidentReason="+reason);
                if(!automatic())return;
                outbox().add(server,Integer.parseInt(port),reason,bundle.file);
                automaticStatus("Automatic report saved locally; awaiting server receipt");
                drainAutomatic();
            } catch(Exception error){automaticFailure(error);}
        });
    }
    private void retryAutomatic() {
        if(!automatic() || !automaticDrain.compareAndSet(false,true))return;
        io.execute(()->{try{drainAutomatic();}catch(Exception error){automaticFailure(error);}
            finally{automaticDrain.set(false);}});
    }
    private void drainAutomatic() throws Exception {
        if(!automatic())return;
        MiniClientConnection current=connection();
        if(current==null || !current.isConnected())return;
        String server=current.getServerName();
        int port=Integer.parseInt(prefs.getString(AndroidPrefStore.SERVER_DIAGNOSTICS_PORT,"8272"));
        AutomaticIncidentQueue queue=outbox();
        for(AutomaticIncidentQueue.Record record:queue.records()) {
            // A previous server's evidence must never follow a reconnect to a new server.
            if(!record.server.equals(server)||record.port!=port)continue;
            if(!automatic()||connection()!=current||!current.isConnected())return;
            if(!AutomaticIncidentQueue.sha256(record.file).equals(record.sha256))
                throw new java.io.IOException("Queued automatic report checksum changed");
            String receipt=ServerDiagnosticTransport.upload(server,port,DiagnosticIdentity.token(app),record.file,
                    record.sha256,()->automatic() && connection() == current && current.isConnected(),record.reason,record.id);
            queue.received(record); // Only after checksum and AUTO filename receipt are confirmed.
            automaticStatus("Stored automatic report on server: "+receipt);
        }
    }
    private void automaticStatus(String status) {
        prefs.edit().putString(AndroidPrefStore.AUTOMATIC_INCIDENT_STATUS,DiagnosticRedactor.redact(status)).apply();
    }
    private void automaticFailure(Exception error) {
        automaticStatus("Automatic upload pending; local logs retained: "+
                (error.getMessage()==null?error.getClass().getSimpleName():error.getMessage()));
    }
    private MiniClientConnection connection() {
        MiniclientApplication application = MiniclientApplication.get();
        return application == null || application.getClient() == null ? null : application.getClient().getCurrentConnection();
    }
    private synchronized void enqueue(String reason, boolean immediate) {
        enqueue(reason,immediate,"",false,null,null);
    }
    private synchronized void enqueue(String reason, boolean immediate,String details,
            boolean oneReport,MiniClientConnection expected,Completion completion) {
        if (!oneReport && !enabled()) return;
        MiniClientConnection current = connection();
        if (current == null || !current.isConnected() || (oneReport && current!=expected)) {
            remember("Waiting for the same connected SageTV server");
            complete(completion,"Server session changed or disconnected; reopen Export Diagnostics");return;
        }
        long now = SystemClock.elapsedRealtime();
        if (!immediate && now - lastAttempt < 60_000L) return;
        if (!busy.compareAndSet(false, true)) {complete(completion,"An upload is already running; try again shortly");return;}
        lastAttempt = now;
        final String server = current.getServerName();
        // Capture identity now. Never send a previous server's report after
        // reconnect/switch, and recheck opt-in at each transfer boundary.
        io.execute(() -> {
            String result;
            try {
                remember("Uploading redacted report");
                DiagnosticBundleManager.Result bundle = DiagnosticBundleManager.create(app, snapshot(current, reason)+"\n"+details);
                int port = Integer.parseInt(prefs.getString(AndroidPrefStore.SERVER_DIAGNOSTICS_PORT, "8272"));
                ServerDiagnosticTransport.upload(server, port, DiagnosticIdentity.token(app), bundle.file,
                        bundle.sha256, () -> (oneReport || enabled()) && connection() == current && current.isConnected());
                // Keep the normal local bundle retention; upload failure never
                // destroys logs and success never changes SMB export state.
                result="Stored on server: " + bundle.bytes + " bytes; SHA-256 " + bundle.sha256;
                remember(result);
                prefs.edit().putLong(AndroidPrefStore.SERVER_DIAGNOSTICS_LAST_TIME, System.currentTimeMillis()).apply();
            } catch (Exception error) {
                result="Unavailable; local logs retained: " + DiagnosticRedactor.redact(
                        error.getMessage() == null ? error.getClass().getSimpleName() : error.getMessage());
                remember(result);
            } finally { busy.set(false); }
            complete(completion,result);
        });
    }
    private void complete(Completion completion,String status) {
        if(completion!=null)main.post(()->completion.done(status));
    }
    private String snapshot(MiniClientConnection current, String reason) {
        Runtime runtime = Runtime.getRuntime();
        StringBuilder out = new StringBuilder("[client-statistics]\ncheckpoint=").append(reason)
                .append("\nheapUsedBytes=").append(runtime.totalMemory() - runtime.freeMemory())
                .append("\nheapMaxBytes=").append(runtime.maxMemory())
                .append("\nconnection=").append(current.isConnected())
                .append("\n").append(ConnectionLifecycleDiagnostics.latestCompactWire());
        MiniPlayerPlugin player = current.getMediaCmd() == null ? null : current.getMediaCmd().getPlaya();
        if (player != null) out.append("\nbackend=").append(player.getClass().getSimpleName())
                .append("\nstate=").append(player.getState());
        out.append("\n").append(DiagnosticBundleManager.serverOutput());
        // No new decoder/clock polling, key injection or player mutation. The
        // existing logs/traces/current-video tests supply detailed media stats.
        return out.append("\nDetailed codec/timing statistics: see collected logs/traces/current-video tests.\n").toString();
    }
    private void remember(String status) { prefs.edit().putString(AndroidPrefStore.SERVER_DIAGNOSTICS_STATUS, status).apply(); }
    @Override public void onSharedPreferenceChanged(SharedPreferences shared, String key) {
        if (!AndroidPrefStore.SERVER_DIAGNOSTICS_ENABLED.equals(key)
                && !AndroidPrefStore.AUTOMATIC_INCIDENT_UPLOADS.equals(key)) return;
        main.removeCallbacks(periodic);
        if(AndroidPrefStore.AUTOMATIC_INCIDENT_UPLOADS.equals(key) && automatic())
            automaticStatus("Enabled; waiting for abnormal playback");
        if(AndroidPrefStore.SERVER_DIAGNOSTICS_ENABLED.equals(key) && enabled()) {
            lastAttempt = 0; enqueue("enabled", true);
        } else if(!enabled())remember("Off; no periodic uploads");
        if(automatic())retryAutomatic();else automaticStatus("Off; pending reports retained locally");
        if((enabled()||automatic()) && foreground>0)main.postDelayed(periodic,60_000L);
    }
    @Override public void onActivityCreated(Activity a, Bundle state) { }
    @Override public void onActivityStarted(Activity a) {
        if (++foreground == 1 && (enabled()||automatic())) { main.removeCallbacks(periodic); main.postDelayed(periodic, 5000L); }
    }
    @Override public void onActivityStopped(Activity a) {
        foreground = Math.max(0, foreground - 1);
        if (foreground == 0 && !a.isChangingConfigurations()) {
            main.removeCallbacks(periodic); enqueue("background-or-exit", true);
        }
    }
    @Override public void onActivityResumed(Activity a) { }
    @Override public void onActivityPaused(Activity a) { }
    @Override public void onActivitySaveInstanceState(Activity a, Bundle b) { }
    @Override public void onActivityDestroyed(Activity a) { }
}
