package opensagetv.vibe.miniclient.android.video.media3;

import androidx.media3.common.C;
import androidx.media3.datasource.HttpDataSource;
import androidx.media3.exoplayer.upstream.DefaultLoadErrorHandlingPolicy;
import opensagetv.vibe.miniclient.android.video.DirectHlsNetworkRetry;
import opensagetv.vibe.miniclient.android.video.MimDirectSessionClient;

/** Keep a transient outage inside the current HLS loader, with a finite cap. */
final class Media3DirectHlsRetryPolicy extends DefaultLoadErrorHandlingPolicy {
    private final DirectHlsNetworkRetry.Owner currentOwner;
    Media3DirectHlsRetryPolicy(DirectHlsNetworkRetry.Owner currentOwner) {
        super(DirectHlsNetworkRetry.MAX_ERRORS);
        this.currentOwner = currentOwner;
    }
    @Override public long getRetryDelayMsFor(LoadErrorInfo info) {
        boolean owned = currentOwner.test(info.loadEventInfo.uri.toString());
        int status = 0; boolean missing = false;
        Throwable e = info.exception;
        for (int depth = 0; e != null && depth < 12; depth++, e = e.getCause()) {
            if (e instanceof HttpDataSource.InvalidResponseCodeException) {
                HttpDataSource.InvalidResponseCodeException http = (HttpDataSource.InvalidResponseCodeException)e;
                status = http.responseCode;
                missing = MimDirectSessionClient.mediaResponseTagForDiagnostics(status, http.responseBody).endsWith("_unknown_media");
                break;
            }
        }
        long delay = DirectHlsNetworkRetry.delayMs(info.errorCount, status, missing,
                DirectHlsNetworkRetry.transportFailure(info.exception), owned);
        if (delay >= 0) return delay;
        // A higher library retry-count threshold must not lengthen auth,
        // missing/stale source, parser or other non-transient failures.
        return !owned || missing || info.errorCount > 3 ? C.TIME_UNSET : super.getRetryDelayMsFor(info);
    }
}
