package opensagetv.vibe.miniclient;

import org.junit.Test;
import static org.junit.Assert.*;

public class OfflineImageCachePolicyTest
{
    @Test public void stockFontAtlasIdentityDoesNotProveRasterizerFreshness()
    {
        assertFalse(OfflineImageCachePolicy.mayPersist(
                "glyphmap-Lucida20Console-45-1-0-WIN11_VM-9.2.17.1056-128-128"));
        assertFalse(OfflineImageCachePolicy.mayPersist(
                "glyphmap-fonts5cDejaVuSansMono-40-0-2-server-9.2.17-128-128"));
    }

    @Test public void artworkAndFontStreamsRemainPersistent()
    {
        for (String id : new String[]{"file-C3a-artwork.png-123-64-64",
                "url-https3a-server-logo-128-128", "resource-guide-9.2.17-32-32",
                "LucidaConsole.ttf-WIN11_VM", "file-glyphmap-family.png-123-32-32"})
            assertTrue(id, OfflineImageCachePolicy.mayPersist(id));
    }

    @Test public void noResourceCannotBePersisted()
    {
        assertFalse(OfflineImageCachePolicy.mayPersist(null));
        assertFalse(OfflineImageCachePolicy.mayPersist(""));
    }
}
