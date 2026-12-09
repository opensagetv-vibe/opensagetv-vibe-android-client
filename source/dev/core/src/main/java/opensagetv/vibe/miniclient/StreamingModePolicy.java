package opensagetv.vibe.miniclient;

/** Transport intent for MiniClient capability negotiation; persisted values stay compatible. */
public final class StreamingModePolicy
{
    /** Separate opt-in. Never migrate ordinary Push or existing Fixed/HLS. */
    public static final String TRANSCODED_PUSH = "transcoded_push";
    private StreamingModePolicy() { }

    public static boolean isTranscodedPush(String mode)
    {
        return TRANSCODED_PUSH.equalsIgnoreCase(mode);
    }

    public static boolean isFixed(String mode)
    {
        return "fixed".equalsIgnoreCase(mode) || isTranscodedPush(mode);
    }

    public static boolean isForcedPush(String mode)
    {
        // "dynamic" is the persisted value of the UI's Push selection. Merely
        // advertising Push alongside Pull lets Core prefer Pull and makes the
        // selected transport misleading (notably for Media3 MPEG-TS seeking).
        // Accept the explicit spelling too, without treating unknown/Fixed/SMB
        // values as Push or migrating existing user preferences.
        return "dynamic".equalsIgnoreCase(mode) || "push".equalsIgnoreCase(mode)
                || isTranscodedPush(mode);
    }

    public static boolean isForcedPull(String mode)
    {
        return "pull".equalsIgnoreCase(mode)
                || "smb_direct".equalsIgnoreCase(mode)
                || "smb_auto".equalsIgnoreCase(mode);
    }
}
