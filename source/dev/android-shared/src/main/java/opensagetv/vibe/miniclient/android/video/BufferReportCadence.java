package opensagetv.vibe.miniclient.android.video;

/** Scheduling only: keep ordinary receipt jitter clear of MIM's strict3000ms
 * policy-sample minimum. No timer, bandwidth estimate or bitrate choice. */
final class BufferReportCadence {
    private BufferReportCadence() {}
    static boolean due(long now,long previous) {
        return now>=0&&(previous<0||now>=previous&&now-previous>=3500);
    }
}
