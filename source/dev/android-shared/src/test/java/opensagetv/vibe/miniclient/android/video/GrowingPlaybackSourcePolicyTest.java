package opensagetv.vibe.miniclient.android.video;

import org.junit.Test;

import java.io.IOException;

import opensagetv.vibe.miniclient.net.GrowingDataSource;
import opensagetv.vibe.miniclient.net.ISageTVDataSource;
import opensagetv.vibe.miniclient.net.MediaServerSizeSource;
import opensagetv.vibe.miniclient.net.MediaServerSizeSnapshot;

import static org.junit.Assert.assertFalse;
import static org.junit.Assert.assertTrue;

public class GrowingPlaybackSourcePolicyTest
{
    @Test public void stockDeclaredCompletionAndGrowthDoNotProbe() throws Exception
    {
        assertFalse(new GrowingPlaybackSourcePolicy(true, false).resolve(new DeclaredSource("512 512"), 512));
        assertTrue(new GrowingPlaybackSourcePolicy(true, false).resolve(new DeclaredSource("512 900000000000"), 512));
        // Explicit protocol metadata still has precedence over optional SIZE.
        assertTrue(new GrowingPlaybackSourcePolicy(true, true).resolve(new DeclaredSource("512 512"), 512));
        assertFalse(new GrowingPlaybackSourcePolicy(false, true).resolve(new DeclaredSource("512 900000000000"), 512));
    }

    @Test public void unknownOrMismatchedDeclarationRetainsGrowthProbe() throws Exception
    {
        for (String value : new String[] {"512", "512 -1", "512 12", "1024 1024", "512 bad"})
        {
            DeclaredSource source = new DeclaredSource(value);
            source.allowProbe = true;
            assertTrue(new GrowingPlaybackSourcePolicy(true, false).resolve(source, 512));
            assertTrue(source.probed);
        }
    }

    private static final class DeclaredSource implements ISageTVDataSource, GrowingDataSource, MediaServerSizeSource
    {
        final MediaServerSizeSnapshot pair;
        boolean allowProbe;
        boolean probed;
        DeclaredSource(String reply) throws IOException { pair = MediaServerSizeSnapshot.parse(reply); }
        @Override public MediaServerSizeSnapshot getMediaServerSizeSnapshot() { return pair; }
        @Override public long waitForGrowth(long position, long timeoutMs)
        {
            if (!allowProbe) throw new AssertionError("Unnecessary timed growth probe");
            probed = true;
            return position + 1024;
        }
        @Override public long open(String uri) { return pair.availableBytes; }
        @Override public long size() { return pair.availableBytes; }
        @Override public void close() { }
        @Override public int read(long position, byte[] buffer, int offset, int len) { return -1; }
    }

    @Test public void explicitGrowingMetadataNeedsNoDataSourceProbe()
            throws Exception
    {
        GrowingPlaybackSourcePolicy policy =
                new GrowingPlaybackSourcePolicy(true, true);
        assertTrue(policy.resolve(null, -1L));
    }

    @Test public void explicitCompletedMetadataRemainsCompleted()
            throws Exception
    {
        GrowingPlaybackSourcePolicy policy =
                new GrowingPlaybackSourcePolicy(false, true);
        assertFalse(policy.resolve(null, -1L));
    }

    @Test public void legacyGrowingCandidatePreparesPlayerWithoutIo()
            throws Exception
    {
        GrowingPlaybackSourcePolicy policy =
                new GrowingPlaybackSourcePolicy(true, false);
        assertTrue(policy.shouldPreparePlayerForGrowth());
        assertTrue(policy.resolve(new GrowingSource(1024L), 512L));
    }

    @Test public void completedCandidateDoesNotRelaxPlayerPolicy()
    {
        GrowingPlaybackSourcePolicy policy =
                new GrowingPlaybackSourcePolicy(false, false);
        assertFalse(policy.shouldPreparePlayerForGrowth());
    }

    private static final class GrowingSource
            implements ISageTVDataSource, GrowingDataSource
    {
        private final long grownSize;

        GrowingSource(long grownSize)
        {
            this.grownSize = grownSize;
        }

        @Override public long waitForGrowth(long position, long timeoutMs)
        {
            return grownSize;
        }

        @Override public long open(String uri) { return grownSize; }
        @Override public void close() { }
        @Override public long size() { return grownSize; }
        @Override public int read(long position, byte[] buffer, int offset, int len)
                throws IOException
        {
            return -1;
        }
    }
}
