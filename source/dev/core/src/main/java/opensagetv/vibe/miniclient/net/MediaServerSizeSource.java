package opensagetv.vibe.miniclient.net;

/** Optional already-received stock SIZE metadata. The getter never performs I/O. */
public interface MediaServerSizeSource
{
    MediaServerSizeSnapshot getMediaServerSizeSnapshot();
}
