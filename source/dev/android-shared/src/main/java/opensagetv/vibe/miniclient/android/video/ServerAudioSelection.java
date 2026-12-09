package opensagetv.vibe.miniclient.android.video;

import opensagetv.vibe.miniclient.MiniPlayerPlugin;
import opensagetv.vibe.miniclient.android.MiniclientApplication;

/** Keep stock source ordinals out of a single-track transcoded output selector. */
public final class ServerAudioSelection {
    private ServerAudioSelection() {}
    public static void select(MiniPlayerPlugin player, int ordinal) {
        MimDirectSessionClient direct = MiniclientApplication.get().getMimDirectSession();
        MimAudioTracks source = direct.sourceAudioTracks(player);
        if (source != null) {
            if (ordinal >= 0 && ordinal < source.ids.length)
                direct.queueSourceAudio(player, source.ids[ordinal]);
            return;
        }
        // Original stock inputs retain their decoder-domain ordinal contract.
        if (direct.usesDecoderAudioTracks(player)) player.setAudioTrack(ordinal);
    }
}
