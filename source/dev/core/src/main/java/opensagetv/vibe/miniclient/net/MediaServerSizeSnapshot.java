package opensagetv.vibe.miniclient.net;

import java.io.IOException;

/** One immutable stock MediaServer SIZE reply, scoped to the current OPEN.
 * Stock reports available==total for a finished file and a larger virtual
 * total for an active recording/download. A single/malformed total is unknown,
 * not proof of completion. This is neither a cached file length nor a clock. */
public final class MediaServerSizeSnapshot
{
    public static final MediaServerSizeSnapshot UNKNOWN = new MediaServerSizeSnapshot(-1L, -1L);
    public final long availableBytes;
    public final long totalBytes;

    private MediaServerSizeSnapshot(long availableBytes, long totalBytes)
    {
        this.availableBytes = availableBytes;
        this.totalBytes = totalBytes;
    }

    public static MediaServerSizeSnapshot parse(String reply) throws IOException
    {
        if (reply == null || reply.trim().isEmpty()) throw new IOException("Missing MediaServer SIZE reply");
        String[] words = reply.trim().split("\\s+");
        final long available;
        try { available = Long.parseLong(words[0]); }
        catch (NumberFormatException invalid) { throw new IOException("Invalid MediaServer available size", invalid); }
        long total = -1L;
        if (words.length == 2)
        {
            try { total = Long.parseLong(words[1]); }
            catch (NumberFormatException unknownTotal) { /* Preserve readable length; growth remains unknown. */ }
        }
        return new MediaServerSizeSnapshot(available, total);
    }

    public boolean hasGrowthDeclarationFor(long physicalSize)
    {
        return physicalSize >= 0L && physicalSize == availableBytes && totalBytes >= availableBytes;
    }

    public boolean isGrowing() { return totalBytes > availableBytes; }
}
