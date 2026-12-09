package opensagetv.vibe.miniclient.android.diagnostics;

/** Fixed incident-only budget; no healthy-playback timer or transport mutation. */
public final class StallEvidenceSchedule
{
    private static final long[] MILESTONES_MS = {0L, 1500L, 4000L, 8000L, 16000L};
    public static final int MAX_CAPTURES = 6;
    private int milestone;
    private int captures;
    private boolean recoveryCaptured;

    public boolean take(long elapsedMs, boolean recovered)
    {
        if (captures >= MAX_CAPTURES) return false;
        if (recovered)
        {
            if (recoveryCaptured) return false;
            recoveryCaptured = true;
        }
        else
        {
            if (recoveryCaptured || milestone >= MILESTONES_MS.length
                    || elapsedMs < MILESTONES_MS[milestone]) return false;
            // Skip missed intervals rather than queue a burst after a UI pause.
            while (milestone < MILESTONES_MS.length && elapsedMs >= MILESTONES_MS[milestone]) milestone++;
        }
        captures++;
        return true;
    }
}
