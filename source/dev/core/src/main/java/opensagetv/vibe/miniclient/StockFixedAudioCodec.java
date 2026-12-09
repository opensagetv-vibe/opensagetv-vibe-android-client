package opensagetv.vibe.miniclient;

/** Encoder names sent only through the stock legacy Fixed format protocol. */
final class StockFixedAudioCodec
{
    private StockFixedAudioCodec() {}

    static String encoder(String selected)
    {
        // Stock SageTV's bundled FFmpeg requires its non-experimental AAC
        // encoder. Modern MIM already translates this legacy alias to aac.
        // Owned Direct/HLS/Transcoded Push use their own modern settings.
        return "aac".equalsIgnoreCase(selected) ? "libfaac" : selected;
    }
}
