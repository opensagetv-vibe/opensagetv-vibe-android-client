package opensagetv.vibe.miniclient.net;

import org.junit.Test;
import java.io.ByteArrayInputStream;
import java.io.ByteArrayOutputStream;
import java.io.DataInputStream;
import java.io.IOException;
import static org.junit.Assert.*;

public class MediaServerSizeSnapshotTest
{
    @Test public void stockCompletedAndActivePairsAreUnambiguous() throws Exception
    {
        MediaServerSizeSnapshot complete = MediaServerSizeSnapshot.parse("1124964176 1124964176");
        assertTrue(complete.hasGrowthDeclarationFor(1124964176L));
        assertFalse(complete.isGrowing());
        MediaServerSizeSnapshot active = MediaServerSizeSnapshot.parse("1024 900000000000");
        assertTrue(active.hasGrowthDeclarationFor(1024L));
        assertTrue(active.isGrowing());
        assertFalse(active.hasGrowthDeclarationFor(512L));
    }

    @Test public void unknownInvalidOrMismatchedTotalCannotProveCompletion() throws Exception
    {
        for (String text : new String[] {"1024", "1024 -1", "1024 512", "1024 x",
                "1024 9223372036854775808", "1024 1024 extra", "-1 -1"})
            assertFalse(text, MediaServerSizeSnapshot.parse(text).hasGrowthDeclarationFor(1024L));
        assertFalse(MediaServerSizeSnapshot.UNKNOWN.hasGrowthDeclarationFor(-1L));
        assertTrue(MediaServerSizeSnapshot.parse("  0\t0 \r\n").hasGrowthDeclarationFor(0L));
        try { MediaServerSizeSnapshot.parse("bad 1024"); fail(); }
        catch (IOException expected) { }
    }

    @Test public void refreshAndCloseReplaceDeclarationWithoutGetterIo() throws Exception
    {
        SimplePullDataSource source = new SimplePullDataSource();
        source.remoteReader = new DataInputStream(new ByteArrayInputStream(
                "100 100\r\n100 900000000000\r\n100\r\nbad reply\r\n".getBytes("ISO-8859-1")));
        source.remoteWriter = new ByteArrayOutputStream();
        source.opened = true;
        assertFalse(source.getMediaServerSizeSnapshot().hasGrowthDeclarationFor(100));
        assertEquals(100, source.refreshSize());
        assertFalse(source.getMediaServerSizeSnapshot().isGrowing());
        source.refreshSize();
        assertTrue(source.getMediaServerSizeSnapshot().isGrowing());
        source.refreshSize();
        assertFalse(source.getMediaServerSizeSnapshot().hasGrowthDeclarationFor(100));
        try { source.refreshSize(); fail(); }
        catch (IOException expected) { }
        assertSame(MediaServerSizeSnapshot.UNKNOWN, source.getMediaServerSizeSnapshot());
        source.close();
        assertSame(MediaServerSizeSnapshot.UNKNOWN, source.getMediaServerSizeSnapshot());
    }
}
