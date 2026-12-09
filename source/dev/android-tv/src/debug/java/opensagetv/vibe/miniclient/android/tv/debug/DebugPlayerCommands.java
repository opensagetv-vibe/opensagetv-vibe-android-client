package opensagetv.vibe.miniclient.android.tv.debug;

import static opensagetv.vibe.miniclient.android.tv.debug.DebugValueParser.clean;
import static opensagetv.vibe.miniclient.android.tv.debug.DebugValueParser.safe;
import static opensagetv.vibe.miniclient.android.tv.debug.DebugValueParser.text;

import android.content.Context;
import android.content.Intent;

import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.ThreadFactory;

import opensagetv.vibe.miniclient.MediaCmd;
import opensagetv.vibe.miniclient.MiniClient;
import opensagetv.vibe.miniclient.MiniPlayerPlugin;
import opensagetv.vibe.miniclient.SageCommand;
import opensagetv.vibe.miniclient.media.SubtitleTrack;
import opensagetv.vibe.miniclient.android.MiniclientApplication;
import opensagetv.vibe.miniclient.android.video.media3.Media3MediaPlayerImpl;
import opensagetv.vibe.miniclient.uibridge.EventRouter;

/** Synchronous debug-only player controls with the existing wire contract. */
final class DebugPlayerCommands
{
    private static final ExecutorService OWNED_SEEK_EXECUTOR =
            Executors.newSingleThreadExecutor(new ThreadFactory()
            {
                @Override public Thread newThread(Runnable task)
                {
                    Thread thread = new Thread(task,
                            "vibe-debug-owned-seek");
                    thread.setDaemon(true);
                    return thread;
                }
            });

    private DebugPlayerCommands()
    {
    }

    static String control(Context context, Intent intent)
    {
        MiniClient client = requireConnectedClient(context);
        MiniPlayerPlugin player = requirePlayer(requireMediaCmd(client));
        String action = clean(intent.getStringExtra("action"));
        int beforeState = player.getState();
        if ("play".equals(action))
            player.play();
        else if ("pause".equals(action))
            player.pause();
        else if ("stop".equals(action))
            player.stop();
        else if ("inject_push_parser_error".equals(action))
            PushParserRecoveryFault.inject(player);
        else if ("restart_audio".equals(action))
        {
            // Exercise the existing production menu operation without changing
            // encoded/decoded output, offset, stream ownership or server state.
            if (!player.supportsAudioOutputRestart() || !player.restartAudioOutput())
                throw new IllegalStateException("active backend rejected audio-output restart");
        }
        else
            throw new IllegalArgumentException("action must be play, pause, stop, restart_audio, or inject_push_parser_error");
        return "op=player_control;action=" + safe(action)
                + ";beforeState=" + beforeState
                + ";accepted=true;inputPath=android_debug_direct_player_api";
    }

    static String seekRelative(Context context, Intent intent)
    {
        MiniClient client = requireConnectedClient(context);
        MediaCmd mediaCmd = requireMediaCmd(client);
        MiniPlayerPlugin player = requirePlayer(mediaCmd);
        String deltaText = clean(intent.getStringExtra("delta_ms"));
        if (deltaText.isEmpty())
            throw new IllegalArgumentException("delta_ms is required");
        long deltaMs = Long.parseLong(deltaText);
        long beforePlayerMs = currentPlayerPositionMs(mediaCmd, player);
        long beforeTimelineMs = currentSageTimelineMs(mediaCmd, player);
        long targetPlayerMs = Math.max(0, beforePlayerMs + deltaMs);
        boolean queued = dispatchSeek(context, player, targetPlayerMs);
        return "op=seek_relative;deltaMs=" + deltaMs
                + ";beforePlayerMs=" + beforePlayerMs
                + ";beforeTimelineMs=" + beforeTimelineMs
                + ";targetPlayerMs=" + targetPlayerMs
                + ";accepted=true;queued=" + queued
                + ";inputPath=android_debug_direct_player_seek";
    }

    static String frameStep(Context context, Intent intent)
    {
        MiniClient client = requireConnectedClient(context);
        MediaCmd mediaCmd = requireMediaCmd(client);
        MiniPlayerPlugin player = requirePlayer(mediaCmd);
        String amountText = clean(intent.getStringExtra("amount"));
        if (amountText.isEmpty())
            throw new IllegalArgumentException("amount is required");
        int amount = Integer.parseInt(amountText);
        long beforePlayerMs = currentPlayerPositionMs(mediaCmd, player);
        byte[] command = new byte[4];
        byte[] reply = new byte[4];
        MediaCmd.writeInt(amount, command, 0);
        int replyLength = mediaCmd.ExecuteMediaCommand(
                MediaCmd.MEDIACMD_FRAMESTEP, command.length, command, reply);
        boolean accepted = replyLength == 4 && MediaCmd.readInt(0, reply) != 0;
        return "op=frame_step;amount=" + amount
                + ";beforePlayerMs=" + beforePlayerMs
                + ";accepted=" + accepted
                + ";replyLength=" + replyLength
                + ";inputPath=android_debug_media_command_28";
    }

    static String playbackRate(Context context, Intent intent)
    {
        MiniClient client = requireConnectedClient(context);
        MediaCmd mediaCmd = requireMediaCmd(client);
        MiniPlayerPlugin player = requirePlayer(mediaCmd);
        String rateText = clean(intent.getStringExtra("rate"));
        if (rateText.isEmpty())
            throw new IllegalArgumentException("rate is required");
        float requested = Float.parseFloat(rateText);
        byte[] command = new byte[4];
        byte[] reply = new byte[4];
        MediaCmd.writeInt(Float.floatToIntBits(requested), command, 0);
        int replyLength = mediaCmd.ExecuteMediaCommand(
                MediaCmd.MEDIACMD_SETRATE, command.length, command, reply);
        float accepted = replyLength == 4
                ? Float.intBitsToFloat(MediaCmd.readInt(0, reply)) : 1.0f;
        return "op=playback_rate;requestedRate=" + requested
                + ";acceptedRate=" + accepted
                + ";accepted=" + (requested == accepted)
                + ";replyLength=" + replyLength
                + ";inputPath=android_debug_media_command_30";
    }

    static String comskip(Context context, Intent intent)
    {
        MiniClient client = requireConnectedClient(context);
        String direction = normalizeArrowDirection(clean(intent.getStringExtra("direction")));
        SageCommand command = "right".equals(direction) ? SageCommand.RIGHT : SageCommand.LEFT;
        EventRouter.postCommand(client, command);
        return "op=comskip;direction=" + safe(direction)
                + ";sageCommand=" + safe(command.getKey())
                + ";accepted=true;inputPath=android_debug_direct_sage_event"
                + ";markerTargetSource=server_stv";
    }

    static String subtitle(Context context, Intent intent)
    {
        MiniClient client = requireConnectedClient(context);
        MiniPlayerPlugin player = requirePlayer(requireMediaCmd(client));
        String indexText = clean(intent.getStringExtra("index"));
        if (indexText.isEmpty())
            throw new IllegalArgumentException("index is required");
        int index = Integer.parseInt(indexText);
        SubtitleTrack[] tracks = player.getSubtitleTracks();
        int trackCount = tracks.length;
        if (index < -1 || index >= trackCount)
            throw new IllegalArgumentException("subtitle index must be -1 or a present track index");
        int playerIndex = index == -1 ? MiniPlayerPlugin.DISABLE_TRACK
                : tracks[index].getIndex();
        int before = player.getSelectedSubtitleTrack();
        player.setSubtitleTrack(playerIndex);
        return "op=subtitle_control;index=" + index
                + ";beforeIndex=" + before
                + ";trackCount=" + trackCount
                + ";playerIndex=" + playerIndex
                + ";accepted=true;inputPath=android_debug_direct_player_api";
    }

    static String audioTrack(Context context, Intent intent)
    {
        MiniClient client = requireConnectedClient(context);
        MiniPlayerPlugin player = requirePlayer(requireMediaCmd(client));
        String indexText = clean(intent.getStringExtra("index"));
        if (indexText.isEmpty())
            throw new IllegalArgumentException("index is required");
        int index = Integer.parseInt(indexText);
        opensagetv.vibe.miniclient.android.video.MimDirectSessionClient direct=opensagetv.vibe.miniclient.android.MiniclientApplication.get().getMimDirectSession();
        opensagetv.vibe.miniclient.android.video.MimAudioTracks source=direct.sourceAudioTracks(player);
        int[] trackIds = source==null?player.getAudioTrackIds():source.ids;
        MediaCmd media=requireMediaCmd(client);
        if(source==null&&!media.isDvdSessionPending()){
            String[] stockLabels=media.getServerAudioTrackLabels();
            if(stockLabels.length>0){trackIds=new int[stockLabels.length];for(int i=0;i<trackIds.length;i++)trackIds[i]=i;}
        }
        int trackCount = trackIds == null ? 0 : trackIds.length;
        if (index < 0 || index >= trackCount)
            throw new IllegalArgumentException("audio index must identify a present track");
        int playerIndex = trackIds[index];
        int before = source==null?player.getSelectedAudioTrack():source.selected;
        boolean accepted=true;
        if(media.isDvdSessionPending())player.setAudioTrack(playerIndex);
        else accepted=media.requestServerAudioTrack(player,index,trackCount);
        return "op=audio_track_control;index=" + index
                + ";beforeIndex=" + before
                + ";trackCount=" + trackCount
                + ";playerIndex=" + playerIndex
                + ";accepted="+accepted+";selectionDomain="+(source==null?"decoder":"source")+";inputPath=android_debug_direct_player_api";
    }

    /** Exercise the same caption-authority path used by the long-press menu. */
    static String captionMode(Context context, Intent intent)
    {
        MiniClient client = requireConnectedClient(context);
        MediaCmd mediaCmd = requireMediaCmd(client);
        requirePlayer(mediaCmd);
        String mode = clean(intent.getStringExtra("mode"));
        if (!("off".equals(mode) || "cc1".equals(mode) || "cc2".equals(mode)
                || "stv".equals(mode) || "dvb".equals(mode)))
            throw new IllegalArgumentException(
                    "caption mode must be off, cc1, cc2, stv, or dvb");
        String before = mediaCmd.getLegacyServerCaptionMode();
        mediaCmd.setLegacyServerCaptionMode(mode);
        return "op=caption_mode;mode=" + safe(mode)
                + ";beforeMode=" + safe(before)
                + ";accepted=true;inputPath=android_debug_media_cmd_caption_authority";
    }

    static String audioAdjustment(Context context, Intent intent)
    {
        MiniClient client = requireConnectedClient(context);
        MiniPlayerPlugin player = requirePlayer(requireMediaCmd(client));
        boolean requested = false;
        boolean accepted = true;
        StringBuilder result = new StringBuilder("op=audio_adjustment");

        if (intent.hasExtra("output"))
        {
            requested = true;
            String output = clean(intent.getStringExtra("output"));
            boolean passthrough;
            if ("decoded".equals(output) || "pcm".equals(output))
                passthrough = false;
            else if ("passthrough".equals(output) || "encoded".equals(output))
                passthrough = true;
            else
                throw new IllegalArgumentException(
                        "output must be decoded/pcm or passthrough/encoded");
            boolean changed = player.setAudioPassthroughEnabled(passthrough);
            accepted &= changed;
            result.append(";output=").append(passthrough ? "passthrough" : "decoded")
                    .append(";outputAccepted=").append(changed);
        }

        if (intent.hasExtra("passthrough_offset_enabled"))
        {
            requested = true;
            boolean enabled = Boolean.parseBoolean(clean(
                    intent.getStringExtra("passthrough_offset_enabled")));
            boolean changed = player.setPassthroughAudioOffsetEnabled(enabled);
            accepted &= changed;
            result.append(";passthroughOffsetEnabled=").append(enabled)
                    .append(";passthroughOffsetAccepted=").append(changed);
        }

        if (intent.hasExtra("offset_ms"))
        {
            requested = true;
            int offsetMs = Integer.parseInt(clean(intent.getStringExtra("offset_ms")));
            if (offsetMs < -4000 || offsetMs > 4000)
                throw new IllegalArgumentException("offset_ms must be between -4000 and 4000");
            boolean changed = player.setAudioOffsetMillis(offsetMs);
            accepted &= changed;
            result.append(";offsetMs=").append(offsetMs)
                    .append(";offsetAccepted=").append(changed);
        }

        if (!requested)
            throw new IllegalArgumentException(
                    "output, passthrough_offset_enabled, or offset_ms is required");
        return result.append(";accepted=").append(accepted)
                .append(";inputPath=android_debug_direct_player_api")
                .toString();
    }

    static String seekTime(Context context, Intent intent, String operation)
    {
        MiniClient client = requireConnectedClient(context);
        MediaCmd mediaCmd = requireMediaCmd(client);
        MiniPlayerPlugin player = requirePlayer(mediaCmd);
        String targetText = clean(intent.getStringExtra("target_ms"));
        if (targetText.isEmpty())
            throw new IllegalArgumentException("target_ms is required");
        long targetMs = Long.parseLong(targetText);
        if (targetMs < 0)
            throw new IllegalArgumentException("target_ms must be >= 0");
        long beforePlayerMs = currentPlayerPositionMs(mediaCmd, player);
        long beforeTimelineMs = currentSageTimelineMs(mediaCmd, player);
        // The existing ADB receiver interface sends extras as --es strings.
        if (Boolean.parseBoolean(clean(intent.getStringExtra("wire_command29"))))
        {
            byte[] command = new byte[8];
            byte[] reply = new byte[8];
            MediaCmd.writeInt((int)(targetMs >>> 32), command, 0);
            MediaCmd.writeInt((int)targetMs, command, 4);
            boolean supported = player.canHandleServerSeek();
            int length = mediaCmd.ExecuteMediaCommand(MediaCmd.MEDIACMD_SEEK,
                    command.length, command, reply);
            return "op=" + safe(operation) + ";accepted=" + supported
                    + ";replyLength=" + length + ";targetMs=" + targetMs
                    + ";inputPath=android_debug_media_command_29";
        }
        boolean queued = dispatchSeek(context, player, targetMs);
        return "op=" + safe(operation)
                + ";targetMs=" + targetMs
                + ";beforePlayerMs=" + beforePlayerMs
                + ";beforeTimelineMs=" + beforeTimelineMs
                + ";accepted=true"
                + ";queued=" + queued
                + ";note=debug_local_player_seek_time";
    }

    private static boolean dispatchSeek(Context context,
                                        final MiniPlayerPlugin player,
                                        final long targetMs)
    {
        // BroadcastReceiver callbacks run on Android's main thread. Ordinary
        // player seeks are safe there, but an owned MIM seek first performs a
        // bounded HTTP replacement request. Dispatch only that network-backed
        // path to the same ordered worker semantics as a real MiniClient media
        // command so the physical harness cannot create a false
        // NetworkOnMainThreadException.
        if (!MiniclientApplication.get(context).getMimDirectSession()
                .owns(player))
        {
            player.seek(targetMs);
            return false;
        }
        OWNED_SEEK_EXECUTOR.execute(new Runnable()
        {
            @Override public void run() { player.seek(targetMs); }
        });
        return true;
    }

    static String fastSwitchFile(Context context, Intent intent)
    {
        MiniClient client = requireConnectedClient(context);
        MiniPlayerPlugin player = requirePlayer(requireMediaCmd(client));
        if (!(player instanceof Media3MediaPlayerImpl))
            throw new IllegalStateException("fast switch requires an active Media3 player");
        // Server file paths are case-sensitive on Linux; clean() is only for
        // case-insensitive command tokens and must never normalize a path.
        String serverPath = text(intent.getStringExtra("server_path"));
        if (serverPath.isEmpty())
            throw new IllegalArgumentException("server_path is required");
        player.setPushMode(false);
        player.load((byte) 1, (byte) 32, "", serverPath,
                client.getConnectedServerInfo().address, false, 0);
        return "op=fast_switch_file;accepted=true;serverPath=" + safe(serverPath)
                + ";inputPath=android_debug_direct_media3_load"
                + ";note=physical_player_replacement_diagnostic_only";
    }

    private static String normalizeArrowDirection(String direction)
    {
        String value = clean(direction);
        if (value.isEmpty() || "right".equals(value) || "forward".equals(value) || "next".equals(value))
            return "right";
        if ("left".equals(value) || "backward".equals(value) || "previous".equals(value) || "prev".equals(value))
            return "left";
        throw new IllegalArgumentException("direction must be right/forward/next or left/backward/previous");
    }

    private static MediaCmd requireMediaCmd(MiniClient client)
    {
        if (client.getCurrentConnection() == null || client.getCurrentConnection().getMediaCmd() == null)
            throw new IllegalStateException("no active MediaCmd");
        return client.getCurrentConnection().getMediaCmd();
    }

    private static MiniPlayerPlugin requirePlayer(MediaCmd mediaCmd)
    {
        MiniPlayerPlugin player = mediaCmd.getPlaya();
        if (player == null)
            throw new IllegalStateException("no active player");
        return player;
    }

    private static long currentSageTimelineMs(MediaCmd mediaCmd, MiniPlayerPlugin player)
    {
        return mediaCmd.getMediaTimeMillis();
    }

    private static long currentPlayerPositionMs(MediaCmd mediaCmd, MiniPlayerPlugin player)
    {
        PlaybackHealthProbe.Snapshot health = PlaybackHealthProbe.capture(player);
        if (health.playerPositionMs >= 0)
            return health.playerPositionMs;
        long timelineMs = currentSageTimelineMs(mediaCmd, player);
        long anchorMs = mediaCmd.getLastServerStartPosition();
        if (timelineMs >= 0 && anchorMs >= 0)
            return Math.max(0, timelineMs - anchorMs);
        return Math.max(0, timelineMs);
    }

    private static MiniClient requireConnectedClient(Context context)
    {
        MiniclientApplication app = MiniclientApplication.get(context);
        if (app == null || app.getClient() == null)
            throw new IllegalStateException("MiniClient application is not initialized");
        MiniClient client = app.getClient();
        if (!client.isConnected())
            throw new IllegalStateException("MiniClient is not connected");
        return client;
    }
}
