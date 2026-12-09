package opensagetv.vibe.miniclient.android.video;

import java.util.concurrent.atomic.AtomicInteger;
import java.util.function.LongSupplier;

/** First eight request callbacks per source only. No URLs, headers, timers or
 * extra reads. Distinguishes HTTP setup/first-byte delays from decoder startup. */
public final class HttpStartupTiming {
    private final AtomicInteger count = new AtomicInteger();
    private final LongSupplier clock;
    public HttpStartupTiming() { this(System::nanoTime); }
    HttpStartupTiming(LongSupplier clock) { this.clock = clock; }
    public Probe begin(String kind) {
        if (count.get() >= 8 || count.getAndIncrement() >= 8) return null;
        return new Probe("playlist".equals(kind) ? "playlist" : "segment".equals(kind) ? "segment" : "other");
    }
    public final class Probe {
        private final String kind;
        private final long began = clock.getAsLong();
        private long opened = -1, first = -1, bytes;
        private boolean finished;
        private Probe(String kind) { this.kind = kind; }
        public void opened() { opened = clock.getAsLong(); }
        public void read(int size) {
            if (size > 0) { if (first < 0) first = clock.getAsLong(); bytes += size; }
        }
        public String finish(String outcome) {
            if (finished) return null;
            finished = true;
            String closed = "open-error".equals(outcome) ? "open-error"
                    : "read-error".equals(outcome) ? "read-error" : "closed";
            return "kind=" + kind + ";openMs=" + elapsed(opened) + ";firstByteMs=" + elapsed(first)
                    + ";totalMs=" + elapsed(clock.getAsLong()) + ";bytes=" + bytes + ";outcome=" + closed;
        }
        private long elapsed(long stamp) { return stamp < 0 ? -1 : Math.max(0, (stamp - began) / 1000000L); }
    }
}
