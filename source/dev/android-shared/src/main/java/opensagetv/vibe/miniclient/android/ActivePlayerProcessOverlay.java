package opensagetv.vibe.miniclient.android;

import android.app.Activity;
import android.content.res.ColorStateList;
import android.graphics.Color;
import android.graphics.Typeface;
import android.graphics.drawable.GradientDrawable;
import android.os.Handler;
import android.os.Looper;
import android.os.SystemClock;
import android.text.SpannableStringBuilder;
import android.text.SpannableString;
import android.text.Spanned;
import android.text.TextUtils;
import android.text.style.ForegroundColorSpan;
import android.text.style.TypefaceSpan;
import android.view.Gravity;
import android.view.View;
import android.view.ViewGroup;
import android.widget.FrameLayout;
import android.widget.LinearLayout;
import android.widget.ProgressBar;
import android.widget.TextView;

import java.io.File;
import java.io.BufferedReader;
import java.io.FileReader;
import java.io.FileOutputStream;
import java.lang.ref.WeakReference;
import java.nio.charset.StandardCharsets;

import opensagetv.vibe.miniclient.MediaCmd;
import opensagetv.vibe.miniclient.MiniClient;
import opensagetv.vibe.miniclient.video.PlaybackStatsColumns;

/**
 * Opt-in, mode-aware playback statistics. Sampling exists only while the visible panel
 * is attached. MCP retains a bounded 30-second entry point; the user menu can keep the
 * panel visible until explicitly hidden.
 */
public final class ActivePlayerProcessOverlay
{
    static final long DISPLAY_MS = 30_000L;
    private static final long UPDATE_MS = 1_000L;
    private static final Handler MAIN = new Handler(Looper.getMainLooper());
    private static OverlayUpdate activeUpdate;

    private ActivePlayerProcessOverlay() { }

    public static synchronized boolean isVisible()
    {
        return activeUpdate != null && activeUpdate.isAttached();
    }

    public static synchronized String visibleMode()
    {
        if (!isVisible()) return "Off";
        return activeUpdate.panel.graphsOnly ? "Graphs" : activeUpdate.panel.infoOnly ? "Info only" : activeUpdate.detailed ? "Detailed" : "Compact";
    }

    public static synchronized boolean graphsVisible() { return isVisible() && !activeUpdate.panel.infoOnly; }
    public static synchronized boolean infoVisible() { return isVisible() && !activeUpdate.panel.graphsOnly; }
    public static synchronized void toggleGraphs(Activity activity, MediaCmd media) {
        showSelection(activity,media,!graphsVisible(),infoVisible());
    }
    public static synchronized void toggleInfo(Activity activity, MediaCmd media) {
        showSelection(activity,media,graphsVisible(),!infoVisible());
    }
    private static void showSelection(Activity activity, MediaCmd media, boolean graphs, boolean info) {
        if(!graphs && !info)hide();
        else showInternal(activity,media,true,Long.MAX_VALUE,!info,!graphs);
    }

    /** Compatibility toggle now opens a persistent compact panel. */
    public static void toggle(Activity activity, MediaCmd media)
    {
        if (isVisible()) hide();
        else showPersistent(activity, media, false);
    }

    /** Deterministic, bounded entry point for debug/MCP automation. */
    public static void setVisible(Activity activity, MediaCmd media, boolean visible)
    {
        if (visible) show(activity, media);
        else hide();
    }

    /**
     * Apply the same explicit modes exposed by the Playback Stats submenu.
     * Callers must invoke this on the main thread. The legacy setVisible entry
     * point remains bounded for backward-compatible MCP automation.
     */
    public static void setMode(Activity activity, MediaCmd media, String mode)
    {
        if ("toggle".equals(mode))
        {
            if (isVisible()) hide();
            else showPersistent(activity, media, true);
        }
        else if ("off".equals(mode)) hide();
        else if ("graphs".equals(mode)) showInternal(activity, media, false, Long.MAX_VALUE, true);
        else if ("info".equals(mode)) showSelection(activity, media, false, true);
        else if ("compact".equals(mode)) showPersistent(activity, media, false);
        else if ("detailed".equals(mode)) showPersistent(activity, media, true);
        else if ("detailed_30s".equals(mode)) showForThirtySeconds(activity, media, true);
        else throw new IllegalArgumentException("unsupported Playback Stats mode: " + mode);
    }

    /** Preserve the original bounded behavior for callers outside the user submenu. */
    public static void show(Activity activity, MediaCmd media)
    {
        showInternal(activity, media, true, SystemClock.elapsedRealtime() + DISPLAY_MS);
    }

    public static void showPersistent(Activity activity, MediaCmd media, boolean detailed)
    {
        showInternal(activity, media, detailed, Long.MAX_VALUE);
    }

    public static void showForThirtySeconds(Activity activity, MediaCmd media, boolean detailed)
    {
        showInternal(activity, media, detailed, SystemClock.elapsedRealtime() + DISPLAY_MS);
    }

    private static synchronized void showInternal(Activity activity, MediaCmd media,
            boolean detailed, long deadlineMs)
    {
        showInternal(activity,media,detailed,deadlineMs,false);
    }

    private static synchronized void showInternal(Activity activity, MediaCmd media,
            boolean detailed, long deadlineMs, boolean graphsOnly)
    {
        showInternal(activity,media,detailed,deadlineMs,graphsOnly,false);
    }

    private static synchronized void showInternal(Activity activity, MediaCmd media,
            boolean detailed, long deadlineMs, boolean graphsOnly, boolean infoOnly)
    {
        hide();
        if (activity == null || activity.isFinishing()) return;
        StatsPanel panel = new StatsPanel(activity, graphsOnly, infoOnly);
        ViewGroup root = activity.findViewById(android.R.id.content);
        if (root == null) return;
        int margin = panel.dp(10);
        FrameLayout.LayoutParams params = new FrameLayout.LayoutParams(
                panel.fixedWidthPx(), ViewGroup.LayoutParams.WRAP_CONTENT,
                Gravity.TOP | Gravity.START);
        params.leftMargin = margin;
        params.topMargin = margin;
        root.addView(panel.root, params);
        panel.root.bringToFront();
        activeUpdate = new OverlayUpdate(activity, panel, detailed, deadlineMs);
        MAIN.post(activeUpdate);
    }

    public static synchronized void hide()
    {
        OverlayUpdate update = activeUpdate;
        activeUpdate = null;
        if (update != null)
        {
            MAIN.removeCallbacks(update);
            update.removeView();
        }
    }

    /** Export the current redacted detailed snapshot; returns the written path or an error. */
    public static synchronized String exportCurrent(Activity activity)
    {
        try
        {
            ActivePlayerStatsSnapshot snapshot = activeUpdate == null
                    ? capture(activity) : activeUpdate.latest;
            long activityKbps = activeUpdate == null ? -1L : activeUpdate.activityKbps;
            if (snapshot == null) snapshot = capture(activity);
            File directory = activity.getExternalFilesDir("diagnostics");
            if (directory == null || (!directory.isDirectory() && !directory.mkdirs()))
                throw new IllegalStateException("diagnostics directory unavailable");
            File output = new File(directory,
                    "playback-stats-" + System.currentTimeMillis() + ".txt");
            FileOutputStream stream = new FileOutputStream(output);
            try
            {
                stream.write(snapshot.exportText(activityKbps).getBytes(StandardCharsets.UTF_8));
            }
            finally
            {
                stream.close();
            }
            return output.getAbsolutePath();
        }
        catch (Exception e)
        {
            return "ERROR: " + e.getMessage();
        }
    }

    private static ActivePlayerStatsSnapshot capture(Activity activity)
    {
        MiniClient client = MiniclientApplication.get().getClient();
        MediaCmd media = client == null || client.getCurrentConnection() == null
                ? null : client.getCurrentConnection().getMediaCmd();
        return ActivePlayerStatsSnapshot.capture(activity, client, media);
    }

    private static final class OverlayUpdate implements Runnable
    {
        private final WeakReference<Activity> activity;
        private final StatsPanel panel;
        private final boolean detailed;
        private final long deadlineMs;
        private final opensagetv.vibe.miniclient.video.NetworkActivityRate networkRate =
                new opensagetv.vibe.miniclient.video.NetworkActivityRate();
        private long peakActivityKbps;
        private final CpuSampler cpuSampler = new CpuSampler();
        private final opensagetv.vibe.miniclient.video.BufferFillRate bufferFill =
                new opensagetv.vibe.miniclient.video.BufferFillRate();
        private ActivePlayerStatsSnapshot latest;
        private long activityKbps = -1L;

        OverlayUpdate(Activity activity, StatsPanel panel, boolean detailed, long deadlineMs)
        {
            this.activity = new WeakReference<Activity>(activity);
            this.panel = panel;
            this.detailed = detailed;
            this.deadlineMs = deadlineMs;
        }

        boolean isAttached() { return panel.root.getParent() != null; }

        @Override public void run()
        {
            Activity owner = activity.get();
            if (owner == null || owner.isFinishing() || owner.isDestroyed()
                    || !isAttached() || SystemClock.elapsedRealtime() >= deadlineMs)
            {
                finish(this);
                return;
            }
            latest = capture(owner);
            latest.bufferFillRate=bufferFill.sample(latest.bufferEpoch,latest.capturedMs,
                    latest.positionMs,latest.bufferedAheadMs,latest.bufferDiscontinuity,latest.playbackRate);
            cpuSampler.sample(latest);
            activityKbps = rate(latest);
            peakActivityKbps = latest.mediaBytes >= 0 ? networkRate.peakKbps()
                    : Math.max(peakActivityKbps, Math.max(0L, activityKbps));
            panel.update(latest, detailed, activityKbps,
                    networkRate.averageKbps(), peakActivityKbps);
            MAIN.postDelayed(this, UPDATE_MS);
        }

        private long rate(ActivePlayerStatsSnapshot current)
        {
            long recent = networkRate.sample(current.bufferEpoch, current.capturedMs,
                    current.mediaBytes);
            // Prefer actual recent received bytes. Push's getReadRateKbps and
            // stock server stream statistics average since OPEN/FLUSH and can
            // take minutes to settle after a fast initial fill.
            return current.mediaBytes >= 0 ? recent : current.reportedActivityKbps;
        }

        void removeView()
        {
            if (panel.root.getParent() instanceof ViewGroup)
                ((ViewGroup) panel.root.getParent()).removeView(panel.root);
        }
    }

    /** Interval sampler; it performs no work unless the user-visible overlay is active. */
    private static final class CpuSampler
    {
        private long priorTotalTicks = -1L;
        private long priorBusyTicks = -1L;
        private long priorDeviceSource = -1L;
        private long priorAppCpuMs = -1L;
        private long priorWallMs = -1L;
        private File[] cpuIdleTimeFiles;
        private int cpuIdleCpuCount;

        void sample(ActivePlayerStatsSnapshot snapshot)
        {
            long[] device = readDeviceCpuTicks();
            long appCpuMs = android.os.Process.getElapsedCpuTime();
            long wallMs = SystemClock.elapsedRealtime();
            if (device != null && priorTotalTicks >= 0
                    && device[2] == priorDeviceSource && device[0] > priorTotalTicks)
            {
                long totalDelta = device[0] - priorTotalTicks;
                long busyDelta = Math.max(0L, device[1] - priorBusyTicks);
                snapshot.deviceCpuPercent = Math.min(100f,
                        busyDelta * 100f / Math.max(1L, totalDelta));
            }
            if (priorAppCpuMs >= 0 && wallMs > priorWallMs)
            {
                long cpuDelta = Math.max(0L, appCpuMs - priorAppCpuMs);
                int availableCpus = Math.max(1, Runtime.getRuntime().availableProcessors());
                // Process.getElapsedCpuTime() sums CPU time across all process threads, while
                // aggregate /proc/stat utilization is expressed as a percentage of the device's
                // total multi-core capacity. Normalize both to that same 0-100% device scale.
                snapshot.appCpuPercent = Math.min(100f, cpuDelta * 100f
                        / Math.max(1L, (wallMs - priorWallMs) * availableCpus));
                // The samplers are read a few microseconds apart, so contain harmless interval
                // jitter instead of ever displaying an impossible negative "Other" segment.
                if (snapshot.deviceCpuPercent >= 0f)
                    snapshot.appCpuPercent = Math.min(snapshot.appCpuPercent,
                            snapshot.deviceCpuPercent);
            }
            if (device != null)
            {
                priorTotalTicks = device[0];
                priorBusyTicks = device[1];
                priorDeviceSource = device[2];
            }
            priorAppCpuMs = appCpuMs;
            priorWallMs = wallMs;
        }

        private long[] readDeviceCpuTicks()
        {
            long[] procStat = readProcStatCpuTicks();
            if (procStat != null) return procStat;
            long[] procUptime = readProcUptimeCpuTicks();
            return procUptime != null ? procUptime : readSysfsCpuIdleTicks();
        }

        private long[] readProcStatCpuTicks()
        {
            try
            {
                BufferedReader reader = new BufferedReader(new FileReader("/proc/stat"));
                try
                {
                    String line = reader.readLine();
                    if (line == null || !line.startsWith("cpu ")) return null;
                    String[] values = line.trim().split("\\s+");
                    long total = 0L;
                    long idle = 0L;
                    for (int i = 1; i < values.length && i <= 8; i++)
                    {
                        long value = Long.parseLong(values[i]);
                        total += value;
                        if (i == 4 || i == 5) idle += value;
                    }
                    return new long[] { total, Math.max(0L, total - idle), 1L };
                }
                finally
                {
                    reader.close();
                }
            }
            catch (Throwable ignored)
            {
                return null;
            }
        }

        /**
         * Android 8 and newer may hide aggregate /proc/stat from an application
         * even though /proc/uptime remains readable. Its second value is cumulative
         * idle time across all CPUs, so uptime * online CPUs provides an equivalent
         * aggregate-capacity denominator without a permission or background service.
         */
        private long[] readProcUptimeCpuTicks()
        {
            try
            {
                BufferedReader reader = new BufferedReader(new FileReader("/proc/uptime"));
                try
                {
                    String line = reader.readLine();
                    if (line == null) return null;
                    String[] values = line.trim().split("\\s+");
                    if (values.length < 2) return null;
                    long uptimeMs = Math.max(0L,
                            Math.round(Double.parseDouble(values[0]) * 1000d));
                    long idleMs = Math.max(0L,
                            Math.round(Double.parseDouble(values[1]) * 1000d));
                    int availableCpus = Math.max(1,
                            Runtime.getRuntime().availableProcessors());
                    long totalMs = uptimeMs > Long.MAX_VALUE / availableCpus
                            ? Long.MAX_VALUE : uptimeMs * availableCpus;
                    idleMs = Math.min(totalMs, idleMs);
                    return new long[] {
                            totalMs, Math.max(0L, totalMs - idleMs), 2L
                    };
                }
                finally
                {
                    reader.close();
                }
            }
            catch (Throwable ignored)
            {
                return null;
            }
        }

        /**
         * Some Fire OS builds hide both aggregate proc files while leaving the
         * kernel's read-only cpuidle counters visible. Sum every idle-state time
         * for every online CPU and compare it with elapsed real time multiplied by
         * that CPU count. Counter paths are discovered once per visible overlay.
         */
        private long[] readSysfsCpuIdleTicks()
        {
            try
            {
                if (cpuIdleTimeFiles == null) discoverCpuIdleTimeFiles();
                if (cpuIdleTimeFiles == null || cpuIdleTimeFiles.length == 0
                        || cpuIdleCpuCount <= 0) return null;
                long idleUs = 0L;
                for (File timeFile : cpuIdleTimeFiles)
                {
                    BufferedReader reader = new BufferedReader(new FileReader(timeFile));
                    try
                    {
                        String value = reader.readLine();
                        if (value == null) return null;
                        long stateUs = Long.parseLong(value.trim());
                        if (stateUs < 0L || Long.MAX_VALUE - idleUs < stateUs) return null;
                        idleUs += stateUs;
                    }
                    finally
                    {
                        reader.close();
                    }
                }
                long elapsedMs = SystemClock.elapsedRealtime();
                long totalMs = elapsedMs > Long.MAX_VALUE / cpuIdleCpuCount
                        ? Long.MAX_VALUE : elapsedMs * cpuIdleCpuCount;
                long idleMs = Math.min(totalMs, idleUs / 1000L);
                return new long[] {
                        totalMs, Math.max(0L, totalMs - idleMs), 3L
                };
            }
            catch (Throwable ignored)
            {
                return null;
            }
        }

        private void discoverCpuIdleTimeFiles()
        {
            File cpuRoot = new File("/sys/devices/system/cpu");
            File[] cpuDirs = cpuRoot.listFiles();
            if (cpuDirs == null) return;
            java.util.ArrayList<File> times = new java.util.ArrayList<File>();
            int cpus = 0;
            for (File cpuDir : cpuDirs)
            {
                if (!isCpuDirectory(cpuDir)) continue;
                File online = new File(cpuDir, "online");
                if (online.isFile() && !readOne(online).equals("1")) continue;
                File[] states = new File(cpuDir, "cpuidle").listFiles();
                if (states == null) continue;
                int before = times.size();
                for (File state : states)
                {
                    File time = new File(state, "time");
                    if (time.isFile()) times.add(time);
                }
                if (times.size() > before) cpus++;
            }
            if (cpus > 0 && !times.isEmpty())
            {
                cpuIdleCpuCount = cpus;
                cpuIdleTimeFiles = times.toArray(new File[times.size()]);
            }
        }

        private boolean isCpuDirectory(File file)
        {
            if (file == null || !file.isDirectory()) return false;
            String name = file.getName();
            if (!name.startsWith("cpu") || name.length() <= 3) return false;
            for (int i = 3; i < name.length(); i++)
                if (!Character.isDigit(name.charAt(i))) return false;
            return true;
        }

        private String readOne(File file)
        {
            try
            {
                BufferedReader reader = new BufferedReader(new FileReader(file));
                try
                {
                    String value = reader.readLine();
                    return value == null ? "" : value.trim();
                }
                finally
                {
                    reader.close();
                }
            }
            catch (Throwable ignored)
            {
                return "";
            }
        }
    }

    private static final class StatsPanel
    {
        final LinearLayout root;
        final TextView title;
        final BarRow activity;
        final BarRow buffer;
        final BarRow cpu;
        final TextView details;
        private final Activity owner;

        final boolean graphsOnly;
        final boolean infoOnly;

        StatsPanel(Activity activity, boolean graphsOnly, boolean infoOnly)
        {
            owner = activity;
            this.graphsOnly = graphsOnly;
            this.infoOnly = infoOnly;
            root = new LinearLayout(activity);
            root.setOrientation(LinearLayout.VERTICAL);
            root.setPadding(dp(12), dp(9), dp(12), dp(10));
            root.setFocusable(false);
            root.setClickable(false);
            GradientDrawable background = new GradientDrawable();
            background.setColor(0xD9181818);
            background.setCornerRadius(dp(8));
            background.setStroke(dp(1), 0x80FFFFFF);
            root.setBackground(background);

            title = text(14f, Typeface.BOLD, 0xFFEEEEEE);
            root.addView(title, matchWrap());
            this.activity = new BarRow(activity);
            buffer = new BarRow(activity);
            cpu = new BarRow(activity);
            root.addView(this.activity.root, matchWrap());
            root.addView(buffer.root, matchWrap());
            root.addView(cpu.root, matchWrap());
            details = text(10.5f, Typeface.NORMAL, Color.WHITE);
            details.setLineSpacing(0f, 1.05f);
            LinearLayout.LayoutParams detailParams = matchWrap();
            detailParams.topMargin = dp(5);
            root.addView(details, detailParams);
            if(graphsOnly)details.setVisibility(View.GONE);
        }

        void update(ActivePlayerStatsSnapshot snapshot, boolean detailed,
                long activityKbps, long averageActivityKbps, long peakActivityKbps)
        {
            title.setText("OpenSageTV Vibe Playback Stats"
                    + (graphsOnly ? "" : " • "
                        + (infoOnly ? "Info only" : detailed ? "Detailed" : "Compact")));

            boolean activityAvailable = activityKbps >= 0;
            activity.setVisible(true);
            if (!activityAvailable)
            {
                SpannableStringBuilder value = new SpannableStringBuilder("ACT: ").append(
                        columnValue(null, 4));
                value.append(" • AVG: ").append(columnValue(null, 4));
                value.append(" • PEAK: ").append(columnValue(null, 4));
                activity.update("Network", value, 1_000, 0, 0xFF888888);
            }
            if (activityAvailable)
            {
                long scale = Math.max(1L, peakActivityKbps);
                int progress = (int) Math.min(1_000L, activityKbps * 1_000L / scale);
                SpannableStringBuilder value = new SpannableStringBuilder("ACT: ").append(
                        columnValue(ActivePlayerStatsSnapshot.rate(activityKbps), 4));
                value.append(" • AVG: ").append(columnValue(averageActivityKbps >= 0
                        ? ActivePlayerStatsSnapshot.rate(averageActivityKbps) : null, 4));
                value.append(" • PEAK: ").append(
                        columnValue(ActivePlayerStatsSnapshot.rate(peakActivityKbps), 4));
                activity.update("Network", value, 1_000, progress, 0xFF66BB6A);
            }

            boolean bufferAvailable = snapshot.bufferedAheadMs >= 0;
            buffer.setVisible(bufferAvailable);
            if (bufferAvailable)
            {
                long targetMs = snapshot.bufferTargetMs;
                int progress = targetMs > 0 ? (int) Math.min(1_000L,
                        snapshot.bufferedAheadMs * 1_000L / targetMs) : 0;
                int color = progress < 100 ? 0xFFEF5350
                        : progress < 300 ? 0xFFFFCA28 : 0xFF66BB6A;
                SpannableStringBuilder value = new SpannableStringBuilder("Health: ").append(
                        monospaceValue(targetMs>0?PlaybackStatsColumns.durationPair(snapshot.bufferedAheadMs,targetMs):
                                PlaybackStatsColumns.duration(snapshot.bufferedAheadMs)));
                if (snapshot.videoTargetKbps > 0)
                    value.append(" • Bitrate: ").append(monospaceValue(
                            PlaybackStatsColumns.bitrateRange(snapshot.videoTargetKbps, snapshot.videoCeilingKbps)));
                else if (snapshot.requestedVideoKbps > 0)
                    value.append(" • Bitrate: Set ").append(monospaceValue(
                            PlaybackStatsColumns.bitrateRange(snapshot.requestedVideoKbps, snapshot.requestedVideoKbps)));
                buffer.update("Buffer", value, 1_000, progress, color);
            }

            boolean cpuAvailable = snapshot.deviceCpuPercent >= 0f
                    || snapshot.appCpuPercent >= 0f;
            cpu.setVisible(cpuAvailable);
            if (cpuAvailable)
            {
                int total = Math.round(Math.max(0f,
                        Math.min(100f, snapshot.deviceCpuPercent)) * 10f);
                int vibe = Math.round(Math.max(0f,
                        Math.min(snapshot.appCpuPercent,
                                Math.max(0f, snapshot.deviceCpuPercent))) * 10f);
                cpu.updateCpu(snapshot.appCpuPercent,
                        Math.max(0f, snapshot.deviceCpuPercent
                                - Math.max(0f, snapshot.appCpuPercent)),
                        snapshot.deviceCpuPercent,
                        1_000, vibe, total, 0xFF42A5F5, 0xFFFFB74D);
            }

            String body = detailed ? snapshot.detailedText(activityKbps)
                    : snapshot.compactText(activityKbps);
            if(infoOnly){activity.setVisible(false);buffer.setVisible(false);cpu.setVisible(false);}
            if(!graphsOnly)details.setText(body);
            resizeForDisplay();
        }

        int fixedWidthPx()
        {
            int screenWidth = owner.getResources().getDisplayMetrics().widthPixels;
            // Monospace padded fields have invariant widths across readings.
            // Fit graph rows, expanding only for added/longer semantic fields.
            int desired = dp(900);
            if (graphsOnly)
            {
                float content = 0f;
                for (BarRow row : new BarRow[]{activity, buffer, cpu})
                    if (row.root.getVisibility() == View.VISIBLE)
                        content = Math.max(content, android.text.Layout.getDesiredWidth(
                                row.label.getText(), row.label.getPaint()));
                desired = Math.max(dp(240), (int) Math.ceil(content)
                        + root.getPaddingLeft() + root.getPaddingRight() + dp(24));
            }
            return Math.max(1, Math.min((int) (screenWidth * 0.65f), desired));
        }

        private CharSequence columnValue(String formatted, int unitColumns)
        {
            return monospaceValue(PlaybackStatsColumns.value(formatted, unitColumns));
        }

        private CharSequence monospaceValue(String formatted)
        {
            SpannableString value = new SpannableString(formatted);
            value.setSpan(new TypefaceSpan("monospace"), 0, value.length(),
                    Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
            return value;
        }

        private void resizeForDisplay()
        {
            int desired = fixedWidthPx();
            ViewGroup.LayoutParams params = root.getLayoutParams();
            if (params != null && params.width != desired)
            {
                params.width = desired;
                root.setLayoutParams(params);
            }
        }

        int dp(int value)
        {
            return Math.max(1, (int) (value * owner.getResources()
                    .getDisplayMetrics().density + 0.5f));
        }

        private TextView text(float sp, int style, int color)
        {
            TextView view = new TextView(owner);
            view.setTextColor(color);
            view.setTextSize(sp);
            view.setTypeface(Typeface.DEFAULT, style);
            view.setIncludeFontPadding(false);
            view.setGravity(Gravity.START | Gravity.TOP);
            view.setTextAlignment(View.TEXT_ALIGNMENT_VIEW_START);
            return view;
        }

        private static LinearLayout.LayoutParams matchWrap()
        {
            return new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT,
                    ViewGroup.LayoutParams.WRAP_CONTENT);
        }

        private final class BarRow
        {
            final LinearLayout root;
            final TextView label;
            final ProgressBar bar;

            BarRow(Activity activity)
            {
                root = new LinearLayout(activity);
                root.setOrientation(LinearLayout.VERTICAL);
                LinearLayout.LayoutParams rootParams = matchWrap();
                rootParams.topMargin = dp(4);
                root.setLayoutParams(rootParams);
                label = text(10.5f, Typeface.NORMAL, 0xFFE0E0E0);
                label.setTypeface(Typeface.MONOSPACE);
                label.setSingleLine(true);
                label.setEllipsize(TextUtils.TruncateAt.END);
                root.addView(label, matchWrap());
                bar = new ProgressBar(activity, null,
                        android.R.attr.progressBarStyleHorizontal);
                LinearLayout.LayoutParams barParams = matchWrap();
                barParams.height = dp(5);
                barParams.topMargin = dp(2);
                root.addView(bar, barParams);
            }

            void setVisible(boolean visible) { root.setVisibility(visible ? View.VISIBLE : View.GONE); }

            void update(String name, CharSequence value, int max, int progress, int color)
            {
                label.setText(new SpannableStringBuilder(name + " - ").append(value));
                bar.setMax(max);
                bar.setProgress(Math.max(0, Math.min(max, progress)));
                bar.setSecondaryProgress(0);
                bar.setProgressTintList(ColorStateList.valueOf(color));
                bar.setSecondaryProgressTintList(ColorStateList.valueOf(color));
                bar.setProgressBackgroundTintList(ColorStateList.valueOf(0xFF505050));
            }

            void updateCpu(float vibePercent, float otherPercent, float totalPercent,
                    int max, int vibeProgress, int totalProgress, int vibeColor,
                    int otherColor)
            {
                SpannableStringBuilder value = new SpannableStringBuilder("CPU - ");
                appendColored(value, new SpannableStringBuilder("Vibe: ").append(
                        columnValue(ActivePlayerStatsSnapshot.percent(vibePercent), 1)), vibeColor);
                value.append(" • ");
                appendColored(value, new SpannableStringBuilder("Other: ").append(
                        columnValue(ActivePlayerStatsSnapshot.percent(otherPercent), 1)), otherColor);
                value.append(" • Total: ").append(columnValue(ActivePlayerStatsSnapshot.percent(totalPercent), 1));
                label.setText(value);
                bar.setMax(max);
                bar.setSecondaryProgress(Math.max(0, Math.min(max, totalProgress)));
                bar.setProgress(Math.max(0, Math.min(totalProgress, vibeProgress)));
                bar.setProgressTintList(ColorStateList.valueOf(vibeColor));
                bar.setSecondaryProgressTintList(ColorStateList.valueOf(otherColor));
                bar.setProgressBackgroundTintList(ColorStateList.valueOf(0xFF505050));
            }

            private void appendColored(SpannableStringBuilder text, CharSequence value, int color)
            {
                int start = text.length();
                text.append(value);
                text.setSpan(new ForegroundColorSpan(color), start, text.length(),
                        Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
            }
        }
    }

    private static synchronized void finish(OverlayUpdate update)
    {
        if (activeUpdate == update) activeUpdate = null;
        MAIN.removeCallbacks(update);
        update.removeView();
    }
}
