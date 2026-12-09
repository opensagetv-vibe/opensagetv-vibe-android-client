package opensagetv.vibe.miniclient.video;

/** Bounded stock audio-cycle transaction, advanced only by server replies.
 * No guessed seek, timer, decoder override or command burst. */
public final class ServerAudioMenuRequest {
    private int target = -1, expected = -1, count;
    private long deadline;

    /** -1 refuses, 0 already selected, 1 sends one ordinary Audio Change. */
    public synchronized int begin(int current, int selected, int tracks, long nowMs) {
        if (target >= 0 && nowMs <= deadline) return -1;
        clear();
        if (tracks < 1 || tracks > 32 || current < -1 || current >= tracks
                || selected < 0 || selected >= tracks) return -1;
        if (current == selected || tracks == 1) return 0;
        // Stock Pull can omit the initial DVD_STREAM selector. Learn its real
        // state from one Audio Change reply instead of guessing decoder==Core.
        count = tracks; target = selected; expected = current < 0 ? -1 : (current + 1) % tracks;
        deadline = nowMs + 10000L;
        return 1;
    }

    /** An unexpected reply/user intervention cancels rather than fighting it. */
    public synchronized boolean observed(int current, long nowMs) {
        if (target < 0) return false;
        if (nowMs > deadline || current < 0 || current >= count
                || expected >= 0 && current != expected || current == target) {
            clear(); return false;
        }
        expected = (current + 1) % count;
        return true;
    }

    public synchronized void clear() { target = expected = -1; count = 0; deadline = 0; }
}
