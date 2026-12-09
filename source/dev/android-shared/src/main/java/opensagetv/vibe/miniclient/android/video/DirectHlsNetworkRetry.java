package opensagetv.vibe.miniclient.android.video;

/** Bounded same-source delivery retries, never a producer/decoder restart.
 * Used only by the two owned Direct HLS factories (GSY inherits its delegate).
 * Cancellation/Stop remains the library loader's responsibility. */
public final class DirectHlsNetworkRetry {
    /** App-owned functional interface: java.util.function requires API24. */
    public interface Owner { boolean test(String uri); }
    public static final int MAX_ERRORS = 18;
    private DirectHlsNetworkRetry() {}

    /** -1 leaves non-transient errors to the ordinary short library policy. */
    public static long delayMs(int errorCount, int httpStatus, boolean missingMedia,
                               boolean transportFailure, boolean currentOwner) {
        if (!currentOwner || missingMedia || errorCount < 1 || errorCount > MAX_ERRORS)
            return -1;
        boolean transientHttp = httpStatus == 408 || httpStatus == 429
                || httpStatus == 500 || httpStatus == 502
                || httpStatus == 503 || httpStatus == 504;
        if (!transientHttp && !(httpStatus == 0 && transportFailure)) return -1;
        return Math.min(8000L, 1000L * errorCount);
    }

    public static boolean transportFailure(Throwable error) {
        for (int depth = 0; error != null && depth < 12; depth++, error = error.getCause()) {
            if (error instanceof java.net.SocketTimeoutException
                    || error instanceof java.net.ConnectException
                    || error instanceof java.net.UnknownHostException
                    || error instanceof java.net.SocketException
                    || error instanceof java.io.EOFException) return true;
        }
        return false;
    }
}
