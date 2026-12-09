/* Copyright 2026 The OpenSageTV Vibe Authors. Licensed under Apache-2.0. */
package opensagetv.vibe.miniclient;

/** Stock glyphmap IDs omit the JVM/font rasterizer identity. Reusing their
 * pixels with new server glyph coordinates can clip or substitute characters.
 * Keep ordinary connection-local texture caching; only persistent reuse is
 * unsafe. Artwork and downloaded font files retain their established cache. */
final class OfflineImageCachePolicy
{
    private OfflineImageCachePolicy() {}

    static boolean mayPersist(String resourceId)
    {
        return resourceId != null && !resourceId.isEmpty()
                && !resourceId.startsWith("glyphmap-");
    }
}
