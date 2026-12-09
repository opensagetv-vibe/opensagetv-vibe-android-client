package opensagetv.vibe.miniclient.android.tv.debug;

import static opensagetv.vibe.miniclient.android.tv.debug.DebugValueParser.ageMs;
import static opensagetv.vibe.miniclient.android.tv.debug.DebugValueParser.clean;
import static opensagetv.vibe.miniclient.android.tv.debug.DebugValueParser.safe;
import static opensagetv.vibe.miniclient.android.tv.debug.DebugValueParser.text;

import android.content.Context;

import opensagetv.vibe.miniclient.MediaCmd;
import opensagetv.vibe.miniclient.LegacyPushBufferLimitPolicy;
import opensagetv.vibe.miniclient.ConnectionLifecycleDiagnostics;
import opensagetv.vibe.miniclient.GFXCMD2;
import opensagetv.vibe.miniclient.MenuHint;
import opensagetv.vibe.miniclient.MiniClient;
import opensagetv.vibe.miniclient.MiniPlayerPlugin;
import opensagetv.vibe.miniclient.ServerInfo;
import opensagetv.vibe.miniclient.dvd.DvdDiagnostics;
import opensagetv.vibe.miniclient.android.MiniclientApplication;
import opensagetv.vibe.miniclient.android.PredictiveBackController;
import opensagetv.vibe.miniclient.android.UIActivityLifeCycleHandler;
import opensagetv.vibe.miniclient.android.prefs.AndroidPrefStore;
import opensagetv.vibe.miniclient.android.video.ActivePlayerSessionOverrides;
import opensagetv.vibe.miniclient.android.video.BaseMediaPlayerImpl;
import opensagetv.vibe.miniclient.android.ActivePlayerProcessOverlay;
import opensagetv.vibe.miniclient.android.video.DecodingMethod;
import opensagetv.vibe.miniclient.android.video.DisplayRefreshController;
import opensagetv.vibe.miniclient.android.video.PlayerBackend;
import opensagetv.vibe.miniclient.android.video.PlayerRuntimeTuning;
import opensagetv.vibe.miniclient.android.video.gsy.GSYMediaPlayerImpl;
import opensagetv.vibe.miniclient.android.video.gsy.GSYPlayerEngine;
import opensagetv.vibe.miniclient.android.video.exoplayer2.Exo2MediaPlayerImpl;
import opensagetv.vibe.miniclient.android.video.media3.Media3MediaPlayerImpl;
import opensagetv.vibe.miniclient.android.ui.keymaps.KeyMapProcessor;
import opensagetv.vibe.miniclient.media.SubtitleTrack;
import opensagetv.vibe.miniclient.media.CaptionSlotPolicy;
import opensagetv.vibe.miniclient.media.TeletextSubtitleEngine;
import opensagetv.vibe.miniclient.prefs.PrefStore;
import opensagetv.vibe.miniclient.uibridge.Dimension;
import opensagetv.vibe.miniclient.uibridge.RectangleF;
import opensagetv.vibe.miniclient.video.HasVideoInfo;
import opensagetv.vibe.miniclient.video.DiscPlaybackPolicy;
import opensagetv.vibe.miniclient.video.VideoInfoResponse;

/** Builds bounded point-in-time debug state without subscribing to player callbacks. */
final class DebugStateProvider
{
    private DebugStateProvider()
    {
    }

    static String snapshot(Context context, int maxRecoveryWatchdogMs)
    {
        MiniClient client = requireClient(context);
        PrefStore prefs = client.properties();
        StringBuilder out = new StringBuilder("op=snapshot;");
        out.append(configuredValues(prefs));
        boolean connected = client.isConnected();
        out.append(";connected=").append(connected);
        out.append(";legacyCaptionCallbacksNegotiated=")
                .append(client.getCurrentConnection() != null
                        && client.getCurrentConnection().isSubtitleCallbackEnabled());
        out.append(";legacyCaptionWireEventCount=")
                .append(client.getCurrentConnection() == null ? 0
                        : client.getCurrentConnection().getSubtitleCallbackEventCount());
        out.append(";legacyCaptionWireBytes=")
                .append(client.getCurrentConnection() == null ? 0
                        : client.getCurrentConnection().getSubtitleCallbackByteCount());
        GFXCMD2 gfx = client.getCurrentConnection() == null ? null
                : client.getCurrentConnection().getGfxCmd();
        out.append(";imageAllocationRecoveryAttempts=")
                .append(gfx == null ? 0 : gfx.getImageAllocationRecoveryAttempts());
        out.append(";imageAllocationRecoveryEvictions=")
                .append(gfx == null ? 0 : gfx.getImageAllocationRecoveryEvictions());
        out.append(";imageAllocationRecoverySuccesses=")
                .append(gfx == null ? 0 : gfx.getImageAllocationRecoverySuccesses());
        out.append(";imageAllocationRecoveryFailures=")
                .append(gfx == null ? 0 : gfx.getImageAllocationRecoveryFailures());
        String configuredClientId = clean(prefs.getString(PrefStore.Keys.client_id));
        String activeClientId = configuredClientId;
        if (client.getCurrentConnection() != null)
            activeClientId = clean(client.getCurrentConnection().getClientID());
        out.append(";clientId=").append(safe(activeClientId));
        out.append(";configuredClientId=").append(safe(configuredClientId));
        out.append(";uiContextHint=").append(safe(activeClientId.replace(":", "")));
        ServerInfo connectedServer = client.getConnectedServerInfo();
        if (connectedServer != null)
        {
            out.append(";serverName=").append(safe(connectedServer.name));
            out.append(";serverAddress=").append(safe(connectedServer.address));
            out.append(";serverPort=").append(connectedServer.port);
        }
        Runtime runtime = Runtime.getRuntime();
        out.append(";clientHeapUsedBytes=")
                .append(runtime.totalMemory() - runtime.freeMemory());
        out.append(";clientHeapCommittedBytes=").append(runtime.totalMemory());
        out.append(";clientHeapMaxBytes=").append(runtime.maxMemory());
        out.append(";systemBackInvocationCount=")
                .append(PredictiveBackController.invocationCount());
        out.append(";systemBackLastActivity=")
                .append(safe(PredictiveBackController.lastActivity()));
        out.append(";systemBackLastHandled=")
                .append(PredictiveBackController.lastHandled());

        String menuName = "";
        String popupName = "";
        boolean hasTextInput = false;
        if (client.getCurrentConnection() != null)
        {
            MenuHint hint = client.getCurrentConnection().getMenuHint();
            if (hint != null)
            {
                menuName = text(hint.menuName);
                popupName = text(hint.popupName);
                hasTextInput = hint.hasTextInput;
                out.append(";menuName=").append(safe(menuName));
                out.append(";popupName=").append(safe(popupName));
                out.append(";hasTextInput=").append(hasTextInput);
            }
        }

        MediaCmd mediaCmd = null;
        MiniPlayerPlugin player = null;
        if (connected && client.getCurrentConnection() != null)
        {
            mediaCmd = client.getCurrentConnection().getMediaCmd();
            if (mediaCmd != null)
                player = mediaCmd.getPlaya();
        }
        boolean playerActive = player != null;
        out.append(";playerActive=").append(playerActive);

        String uiState;
        if (!connected)
            uiState = "disconnected";
        else if (playerActive)
            uiState = "playback";
        else if (hasTextInput)
            uiState = "text_input";
        else if ("Main Menu".equalsIgnoreCase(menuName) && popupName.isEmpty())
            uiState = "main_menu";
        else if (menuName.isEmpty())
            uiState = "loading";
        else
            uiState = "menu";
        boolean automationReady = connected
                && !playerActive
                && !hasTextInput
                && popupName.isEmpty()
                && "Main Menu".equalsIgnoreCase(menuName);
        int imeVisibility = UIActivityLifeCycleHandler.getImeVisibilityForDebug();
        out.append(";debugStatusVersion=22");
        out.append(";maxRecoveryWatchdogMs=").append(maxRecoveryWatchdogMs);
        out.append(";uiState=").append(uiState);
        out.append(";automationReady=").append(automationReady);
        out.append(";imeRequested=").append(UIActivityLifeCycleHandler.isKeyboardRequestedForDebug());
        out.append(";imeSuppressedForDebug=").append(UIActivityLifeCycleHandler.isKeyboardSuppressedForDebug());
        out.append(";imeVisibleKnown=").append(imeVisibility >= 0);
        out.append(";imeVisible=").append(imeVisibility > 0);
        out.append(";inputEventSequence=").append(KeyMapProcessor.getInputEventSequenceForDebug());
        out.append(";inputLastKeyCode=").append(KeyMapProcessor.getInputLastKeyCodeForDebug());
        out.append(";inputLastKeyName=").append(safe(KeyMapProcessor.getInputLastKeyNameForDebug()));
        out.append(";inputLastScanCode=").append(KeyMapProcessor.getInputLastScanCodeForDebug());
        out.append(";inputLastAction=").append(KeyMapProcessor.getInputLastActionForDebug());
        out.append(";inputLastRepeatCount=").append(KeyMapProcessor.getInputLastRepeatCountForDebug());
        out.append(";inputLastSource=").append(KeyMapProcessor.getInputLastSourceForDebug());
        out.append(";inputLastDeviceId=").append(KeyMapProcessor.getInputLastDeviceIdForDebug());
        out.append(";inputLastLongPress=").append(KeyMapProcessor.isInputLastLongPressForDebug());
        out.append(";inputLastMappedCommand=")
                .append(safe(KeyMapProcessor.getInputLastMappedCommandForDebug()));
        out.append(";dvdVirtualSkipActive=").append(KeyMapProcessor.isDvdVirtualSkipActiveForDebug());
        out.append(";dvdVirtualSkipTargetMs=").append(KeyMapProcessor.getDvdVirtualSkipTargetMsForDebug());
        out.append(";dvdVirtualSkipResult=").append(KeyMapProcessor.getDvdVirtualSkipResultForDebug());
        out.append(";dvdTimeScrollActive=").append(KeyMapProcessor.isDvdTimeScrollActiveForDebug());
        out.append(";dvdTimeScrollEntryPositionMs=").append(KeyMapProcessor.getDvdTimeScrollEntryPositionForDebug());
        out.append(";dvdTimeScrollSteps=").append(KeyMapProcessor.getDvdTimeScrollStepsForDebug());
        out.append(';').append(PlayerRuntimeTuning.compactWire());
        out.append(";activePlayerOverrides=")
                .append(safe(ActivePlayerSessionOverrides.compactSummary()));
        out.append(";activePlayerProcessOverlayVisible=")
                .append(ActivePlayerProcessOverlay.isVisible());
        out.append(";activePlayerRefreshSettleMs=").append(
                ActivePlayerSessionOverrides.resolveRefreshSettleMs(
                        prefs.getInt(PrefStore.Keys.playback_refresh_settle_ms, 0)));
        out.append(";activePlayerRefreshReloadPendingMs=")
                .append(DisplayRefreshController.getPendingRefreshMs());
        out.append(';').append(ConnectionLifecycleDiagnostics.latestCompactWire());
        out.append(';').append(MiniclientApplication.get().getBackgroundSessionOwner().compactWire());
        out.append(";fixedCaptionSideChannelState=").append(safe(
                MiniclientApplication.get().getFixedCaptionSideChannel()
                        .stateForDiagnostics()));
        out.append(";fixedCaptionReceivedPackets=").append(
                MiniclientApplication.get().getFixedCaptionSideChannel()
                        .receivedPacketCountForDiagnostics());
        out.append(";fixedCaptionLastPacketPtsMs=").append(
                MiniclientApplication.get().getFixedCaptionSideChannel()
                        .lastPacketPtsMsForDiagnostics());
        out.append(";fixedCaptionLastPollClockMs=").append(
                MiniclientApplication.get().getFixedCaptionSideChannel()
                        .lastPollClockMsForDiagnostics());
        out.append(";mimDirectRequestedMode=").append(safe(
                prefs.getString(PrefStore.Keys.mim_direct_mode, "off")));
        out.append(";mimHlsProfile=").append(safe(MiniclientApplication.get()
                .getMimDirectSession().hlsProfileForDiagnostics()));
        out.append(";mimDirectDeinterlace=").append(safe(
                prefs.getString(PrefStore.Keys.mim_direct_deinterlace, "auto")));
        out.append(";mimRuntimeRateEnabled=").append(prefs.getBoolean(PrefStore.Keys.mim_direct_runtime_rate,false));
        out.append(";ijkSoftwareDeinterlace=").append(safe(
                prefs.getString(PrefStore.Keys.ijk_software_deinterlace, "auto")));
        out.append(";videoDeinterlaceMode=").append(safe(
                prefs.getString(PrefStore.Keys.video_deinterlace_mode, "auto")));
        out.append(";ijkDeinterlaceFilter=").append(safe(
                opensagetv.vibe.miniclient.android.video.ActivePlayerSessionOverrides.resolveIjkDeinterlaceFilter(
                        prefs.getString(PrefStore.Keys.ijk_deinterlace_filter, "auto"))));
        out.append(";videoDeinterlaceFilter=").append(safe(
                opensagetv.vibe.miniclient.android.video.ClientDeinterlaceStatus.filter(player)));
        out.append(";videoDeinterlaceState=").append(safe(
                opensagetv.vibe.miniclient.android.video.ClientDeinterlaceStatus.current(player,
                        MiniclientApplication.get().getMimDirectSession())));
        out.append(";videoDeinterlaceImplementation=").append(safe(
                opensagetv.vibe.miniclient.android.video.ClientDeinterlaceStatus.implementation(player,
                        MiniclientApplication.get().getMimDirectSession())));
        out.append(";videoGpuReason=").append(safe(opensagetv.vibe.miniclient.android.video.ClientDeinterlaceStatus.gpuReason(player)));
        opensagetv.vibe.miniclient.android.video.GpuVideoOutputOwner gpuOwner =
                opensagetv.vibe.miniclient.android.video.ClientDeinterlaceStatus.gpuOwner(player);
        opensagetv.vibe.miniclient.android.video.GpuDeinterlaceOutput gpu = gpuOwner == null ? null : gpuOwner.gpuVideoOutput();
        out.append(";videoGpuFailureWitness=").append(gpuOwner==null ? "" : safe(gpuOwner.gpuFailureWitness()));
        out.append(";videoGpuInputFrames=").append(gpu == null ? 0 : gpu.inputFrames());
        out.append(";videoGpuOutputFrames=").append(gpu == null ? 0 : gpu.outputFrames());
        out.append(";videoGpuFilteredFrames=").append(gpu == null ? 0 : gpu.filteredFrames());
        out.append(";videoGpuSecondFields=").append(gpu == null ? 0 : gpu.secondFields());
        out.append(";videoGpuMetadataFrames=").append(gpu == null ? 0 : gpu.metadataFrames());
        out.append(";videoGpuMetadataStepUs=").append(gpu == null ? 0 : gpu.metadataStepUs());
        out.append(";videoGpuSurfaceStepNs=").append(gpu == null ? 0 : gpu.surfaceStepNs());
        out.append(";videoGpuCodedFps=").append(gpu == null ? 0 : gpu.codedFps());
        out.append(";videoGpuRenderer=").append(gpu == null ? "" : safe(gpu.renderer()));
        out.append(";videoGpuSwapInterval=").append(gpu == null ? -1 : gpu.swapInterval());
        out.append(";videoGpuProfile=").append(gpu == null ? "" : safe(gpu.profileSummary()));
        out.append(";mimAcceptedDeinterlace=").append(safe(
                MiniclientApplication.get().getMimDirectSession().acceptedDeinterlaceForDiagnostics()));
        out.append(";mimDirectNegotiatedMode=").append(safe(
                client == null ? "" : client.getMimDirectTransportMode()));
        out.append(";mimDirectSessionState=").append(safe(
                MiniclientApplication.get().getMimDirectSession()
                        .stateForDiagnostics()));
        out.append(";mimDirectStartupFailure=").append(safe(
                MiniclientApplication.get().getMimDirectSession().startupFailureForDiagnostics()));
        out.append(";captionPendingRecovery=").append(safe(
                MiniclientApplication.get().getFixedCaptionSideChannel().pendingRecoveryForDiagnostics()));
        out.append(";mimDirectQualityState=").append(safe(MiniclientApplication.get().getMimDirectSession().qualityStateForDiagnostics()));
        out.append(";mimDirectQualityFailure=").append(safe(MiniclientApplication.get().getMimDirectSession().qualityFailureForDiagnostics()));
        out.append(";mimDirectQualityObservation=").append(safe(MiniclientApplication.get().getMimDirectSession().qualityObservationForDiagnostics()));
        out.append(";mimDirectVideoTargetKbps=").append(MiniclientApplication.get().getMimDirectSession().qualityVideoTargetForDiagnostics());
        out.append(";mimDirectWatchRecoveryState=").append(safe(
                MiniclientApplication.get().getMimDirectSession().recoveryStateForDiagnostics()));

        // The DVD server VM can wait or loop before a player exists. Keep the
        // handshake visible in that exact failure state rather than hiding it
        // behind playerActive.
        if (mediaCmd != null)
        {
            out.append(";sageTvCaptionStateReceived=")
                    .append(mediaCmd.hasSageTvClosedCaptionState());
            out.append(";sageTvCaptionState=")
                    .append(mediaCmd.getSageTvClosedCaptionState());
            out.append(";legacyServerCaptionFallbackActive=")
                    .append(mediaCmd.isLegacyServerCaptionFallbackActive());
            out.append(";lastPushPayloadBytes=").append(mediaCmd.getLastPushPayloadBytes());
            out.append(";lastPushFlags=").append(mediaCmd.getLastPushFlags());
            out.append(";lastPushReply=").append(mediaCmd.getLastPushReply());
            out.append(";dvdSessionPending=").append(mediaCmd.isDvdSessionPending());
            out.append(";dvdPushedBytes=").append(mediaCmd.getDvdPushedBytes());
            out.append(";dvdEpochPushedBytes=").append(mediaCmd.getDvdEpochPushedBytes());
            out.append(";dvdLastReadBytes=").append(mediaCmd.getDvdLastReadBytes());
            out.append(";dvdDrainPollCount=").append(mediaCmd.getDvdDrainPollCount());
            out.append(";dvdDrainReadyCount=").append(mediaCmd.getDvdDrainReadyCount());
            out.append(";dvdDecoderBufferedAheadMs=").append(mediaCmd.getDvdDecoderBufferedAheadMs());
            out.append(";dvdInitCount=").append(mediaCmd.getDvdInitCount());
            out.append(";dvdPushCommandCount=").append(mediaCmd.getDvdPushCommandCount());
            out.append(";dvdPushMediaCount=").append(mediaCmd.getDvdPushMediaCount());
            out.append(";dvdNewCellCount=").append(mediaCmd.getDvdNewCellCount());
            out.append(";dvdClutCount=").append(mediaCmd.getDvdClutCount());
            out.append(";dvdSpuControlCount=").append(mediaCmd.getDvdSpuControlCount());
            out.append(";dvdStcCount=").append(mediaCmd.getDvdStcCount());
            out.append(";dvdStreamCount=").append(mediaCmd.getDvdStreamCount());
            out.append(";dvdLastStreamType=").append(mediaCmd.getDvdLastStreamType());
            out.append(";dvdLastStreamPosition=").append(mediaCmd.getDvdLastStreamPosition());
            out.append(";dvdLastAudioStreamPosition=")
                    .append(mediaCmd.getDvdLastAudioStreamPosition());
            out.append(";dvdLastSubtitleStreamPosition=")
                    .append(mediaCmd.getDvdLastSubtitleStreamPosition());
            out.append(";dvdFormatCount=").append(mediaCmd.getDvdFormatCount());
            out.append(";dvdTransientEosCount=").append(mediaCmd.getDvdTransientEosCount());
            MiniPlayerPlugin transportPlayer = player;
            if (transportPlayer instanceof GSYMediaPlayerImpl)
            {
                MiniPlayerPlugin delegate =
                        ((GSYMediaPlayerImpl) transportPlayer).getDelegateForDebug();
                if (delegate != null)
                    transportPlayer = delegate;
            }
            BaseMediaPlayerImpl<?, ?> dvdPlayer =
                    transportPlayer instanceof BaseMediaPlayerImpl
                            ? (BaseMediaPlayerImpl<?, ?>) transportPlayer : null;
            out.append(";mimHlsOwned=").append(MiniclientApplication.get()
                    .getMimDirectSession().ownsHls(transportPlayer));
            opensagetv.vibe.miniclient.android.video.MimAudioTracks sourceAudio=MiniclientApplication.get().getMimDirectSession().sourceAudioTracks(transportPlayer);
            out.append(";mimDirectSourceAudioSelected=").append(sourceAudio==null?-1:sourceAudio.selected);
            out.append(";mimDirectSourceAudioCount=").append(sourceAudio==null?0:sourceAudio.ids.length);
            out.append(";mimDirectSourceAudioPending=").append(MiniclientApplication.get().getMimDirectSession().audioSelectionPending(transportPlayer));
            boolean transformedTransport = dvdPlayer != null
                    && dvdPlayer.isDvdTransformedTransportForDebug();
            String ownedDvdMode = dvdPlayer == null ? ""
                    : dvdPlayer.getDvdOwnedTransportModeForDebug();
            out.append(";mimDvdOwnedState=").append(safe(ownedDvdMode.isEmpty()
                    ? "" : "active_" + ownedDvdMode));
            out.append(";mimDvdOwnedExecutionPath=").append(safe(
                    "copy".equals(ownedDvdMode) ? "copy"
                            : ownedDvdMode.isEmpty() ? "" : "pending"));
            out.append(";mimDvdOwnedBytesRelayed=").append(
                    ownedDvdMode.isEmpty() ? 0L : mediaCmd.getDvdPushedBytes());
            DiscPlaybackPolicy.Resolution disc = DiscPlaybackPolicy.resolve(
                    prefs.getString(PrefStore.Keys.disc_playback_policy, "auto"),
                    prefs.getBoolean(PrefStore.Keys.disc_compatibility_fallback, true),
                    transformedTransport);
            boolean oldServerNativeFallback = disc.effective
                    == DiscPlaybackPolicy.Effective.UNAVAILABLE
                    && (mediaCmd.getDvdPushMediaCount() > 0
                            || mediaCmd.getDvdNewCellCount() > 0);
            boolean transformRuntimeFallback = mediaCmd.isDvdTransformRuntimeFallback();
            out.append(";discTransformedTransport=").append(transformedTransport);
            out.append(";discOldServerNativeFallback=").append(oldServerNativeFallback);
            out.append(";discTransformRuntimeFallback=").append(transformRuntimeFallback);
            out.append(";discCompatibilityReason=").append(safe(
                    transformRuntimeFallback
                            ? "DVD transform provider failed after Hybrid startup; native playback was restored."
                            : oldServerNativeFallback ? disc.reason : ""));
        }

        if (!playerActive || mediaCmd == null)
            return out.toString();

        long serverSeekMonotonicMs = mediaCmd.getLastServerSeekMonotonicMs();
        long serverFlushMonotonicMs = mediaCmd.getLastServerFlushMonotonicMs();
        long serverAnchorMonotonicMs = mediaCmd.getLastServerAnchorMonotonicMs();
        long nowMonotonicMs = System.nanoTime() / 1000000L;
        long sageTimelineMs = mediaCmd.getMediaTimeMillis();
        out.append(";playerClass=").append(safe(player.getClass().getName()));
        out.append(";state=").append(player.getState());
        out.append(";mediaTimeMs=").append(sageTimelineMs);
        out.append(";sageTimelineMs=").append(sageTimelineMs);
        out.append(";playbackRate=").append(player.getPlaybackRate());
        out.append(";audioPassthroughControlSupported=")
                .append(player.supportsAudioPassthroughControl());
        out.append(";audioPassthroughEnabled=")
                .append(player.isAudioPassthroughEnabled());
        out.append(";audioOutputSummary=").append(safe(player.getAudioOutputSummary()));
        out.append(";ijkSoftwareDeinterlaceActive=").append(
                player instanceof opensagetv.vibe.miniclient.android.video.ijkplayer.IJKMediaPlayerImpl
                && ((opensagetv.vibe.miniclient.android.video.ijkplayer.IJKMediaPlayerImpl)player).isSoftwareDeinterlaceActive());
        out.append(";audioOffsetSupported=").append(player.supportsAudioOffset());
        out.append(";audioOffsetMs=").append(player.getAudioOffsetMillis());
        out.append(";passthroughAudioOffsetSupported=")
                .append(player.supportsPassthroughAudioOffset());
        out.append(";passthroughAudioOffsetEnabled=")
                .append(player.isPassthroughAudioOffsetEnabled());
        out.append(";audioOffsetPath=").append(player.getAudioOffsetSummary());
        Integer audioOffsetOverride = ActivePlayerSessionOverrides.getAudioOffsetMs();
        Boolean audioPassthroughOverride =
                ActivePlayerSessionOverrides.getAudioPassthroughEnabled();
        out.append(";audioOffsetSessionOverrideMs=").append(audioOffsetOverride == null
                ? "default" : audioOffsetOverride);
        out.append(";audioPassthroughSessionOverride=").append(
                audioPassthroughOverride == null ? "default" : audioPassthroughOverride);
        out.append(";textSubtitlePresentationSupported=")
                .append(player.supportsTextSubtitlePresentation());
        out.append(";textSubtitleSafeAreaPercent=")
                .append(player.getTextSubtitleSafeAreaPercent());
        out.append(";textSubtitleScalePercent=")
                .append(player.getTextSubtitleScalePercent());
        out.append(";textSubtitleStyle=").append(safe(player.getTextSubtitleStyle()));
        out.append(";timelineSource=MEDIACMD_GETMEDIATIME");
        out.append(";serverAnchorMs=").append(mediaCmd.getLastServerStartPosition());
        out.append(";pushEffectiveServerAnchorMs=").append(mediaCmd.getEffectiveServerStartPositionForDebug());
        out.append(";pushWirePtsOriginMs=").append(mediaCmd.getBasicPushPtsOriginMs());
        out.append(";pushLastWireMediaTimeMs=").append(mediaCmd.getLastWireMediaTimeMs());
        out.append(";serverRequestedSeekMs=").append(mediaCmd.getLastServerRequestedSeekMs());
        out.append(";serverSeekSequence=").append(mediaCmd.getLastServerSeekSequence());
        out.append(";serverSeekMonotonicMs=").append(serverSeekMonotonicMs);
        out.append(";serverSeekWallMs=").append(mediaCmd.getLastServerSeekWallMs());
        out.append(";serverSeekAgeMs=").append(ageMs(nowMonotonicMs, serverSeekMonotonicMs));
        out.append(";serverFlushSequence=").append(mediaCmd.getLastServerFlushSequence());
        out.append(";serverFlushMonotonicMs=").append(serverFlushMonotonicMs);
        out.append(";serverFlushAgeMs=").append(ageMs(nowMonotonicMs, serverFlushMonotonicMs));
        out.append(";serverAnchorSequence=").append(mediaCmd.getLastServerAnchorSequence());
        out.append(";serverAnchorMonotonicMs=").append(serverAnchorMonotonicMs);
        out.append(";serverAnchorAgeMs=").append(ageMs(nowMonotonicMs, serverAnchorMonotonicMs));
        long detailedPushMonotonicMs = mediaCmd.getDetailedPushSampleMonotonicMs();
        out.append(";serverChannelBandwidthKbps=").append(mediaCmd.getServerChannelBandwidthKbps());
        out.append(";serverStreamBandwidthKbps=").append(mediaCmd.getServerStreamBandwidthKbps());
        out.append(";serverTargetBandwidthKbps=").append(mediaCmd.getServerTargetBandwidthKbps());
        out.append(";serverMuxTimeMs=").append(mediaCmd.getServerMuxTimeMs());
        out.append(";clientBufferTimeMs=").append(mediaCmd.getClientBufferTimeMs());
        out.append(";clientBufferAvailableBytes=").append(mediaCmd.getClientBufferAvailableBytes());
        out.append(";lastPushPayloadBytes=").append(mediaCmd.getLastPushPayloadBytes());
        out.append(";lastPushFlags=").append(mediaCmd.getLastPushFlags());
        out.append(";lastPushReply=").append(mediaCmd.getLastPushReply());
        out.append(";dvdSessionPending=").append(mediaCmd.isDvdSessionPending());
        out.append(";dvdPushedBytes=").append(mediaCmd.getDvdPushedBytes());
        out.append(";dvdEpochPushedBytes=").append(mediaCmd.getDvdEpochPushedBytes());
        out.append(";dvdLastReadBytes=").append(mediaCmd.getDvdLastReadBytes());
        out.append(";dvdDrainPollCount=").append(mediaCmd.getDvdDrainPollCount());
        out.append(";dvdDrainReadyCount=").append(mediaCmd.getDvdDrainReadyCount());
        out.append(";dvdDecoderBufferedAheadMs=").append(mediaCmd.getDvdDecoderBufferedAheadMs());
        out.append(";dvdTransientEosCount=").append(mediaCmd.getDvdTransientEosCount());
        out.append(";detailedPushSampleSequence=").append(mediaCmd.getDetailedPushSampleSequence());
        out.append(";detailedPushSampleMonotonicMs=").append(detailedPushMonotonicMs);
        out.append(";detailedPushSampleWallMs=").append(mediaCmd.getDetailedPushSampleWallMs());
        out.append(";detailedPushSampleAgeMs=").append(ageMs(nowMonotonicMs, detailedPushMonotonicMs));
        out.append(";bufferLeft=").append(player.getBufferLeft());
        out.append(";lastFileReadPos=").append(player.getLastFileReadPos());
        out.append(";mediaUri=").append(safe(mediaCmd.getLastOpenUrlForDebug()));
        String mediaChannel = clean(mediaCmd.getLastOpenChannelForDebug());
        if (mediaChannel.isEmpty() && client.getCurrentConnection() != null)
            mediaChannel = clean(client.getCurrentConnection().getVibeCurrentChannel());
        out.append(";mediaChannel=").append(safe(mediaChannel));
        out.append(";vibeChannelAckSequence=").append(
                client.getCurrentConnection() == null ? 0L :
                        client.getCurrentConnection().getVibeChannelAckSequence());
        appendAudioState(out, player);
        appendSubtitleState(out, player);
        appendVideoLayoutState(out, player);
        appendFullscreenPromotionState(out, player);
        appendFastSwitchState(out, player);
        appendDvdTimestampState(out, player);
        appendDecoderAttemptState(out, player);
        if (player instanceof GSYMediaPlayerImpl)
        {
            GSYMediaPlayerImpl gsy = (GSYMediaPlayerImpl) player;
            out.append(";gsyResolvedEngine=").append(safe(gsy.getResolvedEngineForDebug()));
            out.append(";gsySystemFallbackCount=").append(
                    gsy.getSystemFallbackCountForDebug());
            out.append(";gsySystemFallbackReason=").append(
                    safe(gsy.getSystemFallbackReasonForDebug()));
        }

        Dimension video = player.getVideoDimensions();
        if (video != null)
        {
            out.append(";videoWidth=").append(video.width);
            out.append(";videoHeight=").append(video.height);
        }
        PlaybackHealthProbe.Snapshot health = PlaybackHealthProbe.capture(player);
        out.append(";playbackSource=").append(safe(health.playbackSource));
        out.append(";sageOriginalPath=").append(safe(health.sageOriginalPath));
        out.append(";smbMappedPath=").append(safe(health.smbMappedPath));
        out.append(";smbConnected=").append(health.smbConnected);
        out.append(";shadowMediaServerConnected=").append(health.shadowMediaServerConnected);
        out.append(";shadowOpenSent=").append(health.shadowOpenSent);
        out.append(";shadowSizeSent=").append(health.shadowSizeSent);
        out.append(";shadowReadBytes=").append(health.shadowReadBytes);
        out.append(";smbBytesRead=").append(health.smbBytesRead);
        out.append(";smbReadCount=").append(health.smbReadCount);
        out.append(";smbSeekCount=").append(health.smbSeekCount);
        out.append(";smbLastReadLatencyMs=").append(health.smbLastReadLatencyMs);
        out.append(";smbCacheHitBytes=").append(health.smbCacheHitBytes);
        out.append(";smbCacheMissCount=").append(health.smbCacheMissCount);
        out.append(";smbReadAheadBytes=").append(health.smbReadAheadBytes);
        out.append(";smbFallbackCount=").append(health.smbFallbackCount);
        out.append(";smbFallbackReason=").append(safe(health.smbFallbackReason));
        out.append(";sourceOpenMonotonicMs=").append(health.dataSourceLastOpenMonotonicMs);
        out.append(";sourceFirstReadMonotonicMs=").append(health.dataSourceFirstReadAfterOpenMonotonicMs);
        out.append(";sourceFirstReadPosition=").append(health.dataSourceFirstReadAfterOpenPosition);
        out.append(health.compactWire("health_"));
        out.append(';').append(PlaybackEventTraps.compactWire());
        return out.toString();
    }

    private static void appendVideoLayoutState(StringBuilder out, MiniPlayerPlugin player)
    {
        try
        {
            MiniPlayerPlugin layoutPlayer = player;
            if (player instanceof GSYMediaPlayerImpl)
            {
                MiniPlayerPlugin delegate = ((GSYMediaPlayerImpl) player).getDelegateForDebug();
                if (delegate != null)
                    layoutPlayer = delegate;
            }
            if (!(layoutPlayer instanceof HasVideoInfo))
                return;

            VideoInfoResponse response = ((HasVideoInfo) layoutPlayer).getVideoInfo();
            if (response == null || response.videoInfo == null)
                return;
            RectangleF dest = response.videoInfo.destRect;
            RectangleF screen = response.uiScreenSizePixels;
            if (dest != null)
            {
                out.append(";videoDestX=").append(Math.round(dest.x));
                out.append(";videoDestY=").append(Math.round(dest.y));
                out.append(";videoDestWidth=").append(Math.round(dest.width));
                out.append(";videoDestHeight=").append(Math.round(dest.height));
            }
            if (screen != null)
            {
                out.append(";videoUiWidth=").append(Math.round(screen.width));
                out.append(";videoUiHeight=").append(Math.round(screen.height));
            }
        }
        catch (Throwable t)
        {
            out.append(";videoLayoutStateError=").append(safe(t.getClass().getSimpleName()));
        }
    }

    private static void appendFullscreenPromotionState(StringBuilder out, MiniPlayerPlugin player)
    {
        MiniPlayerPlugin inspected = player;
        if (player instanceof GSYMediaPlayerImpl)
        {
            MiniPlayerPlugin delegate = ((GSYMediaPlayerImpl) player).getDelegateForDebug();
            if (delegate != null)
                inspected = delegate;
        }
        if (!(inspected instanceof BaseMediaPlayerImpl))
            return;
        BaseMediaPlayerImpl<?, ?> base = (BaseMediaPlayerImpl<?, ?>) inspected;
        out.append(";fullscreenPromotionSent=").append(base.isFullscreenPromotionSentForDebug());
        out.append(";fullscreenPromotionCheckScheduled=")
                .append(base.isFullscreenPromotionCheckScheduledForDebug());
        out.append(";fullscreenPromotionCheckCount=")
                .append(base.getFullscreenPromotionCheckCountForDebug());
        out.append(";fullscreenPromotionStablePreviewCount=")
                .append(base.getFullscreenPromotionStablePreviewCountForDebug());
        out.append(";fullscreenPromotionStableFullscreenCount=")
                .append(base.getFullscreenPromotionStableFullscreenCountForDebug());
        out.append(";fullscreenPromotionCommandCount=")
                .append(base.getFullscreenPromotionCommandCountForDebug());
        out.append(";fullscreenPromotionLastDecision=")
                .append(safe(base.getFullscreenPromotionLastDecisionForDebug()));
    }

    private static void appendDecoderAttemptState(StringBuilder out, MiniPlayerPlugin player)
    {
        MiniPlayerPlugin telemetryPlayer = player;
        if (player instanceof GSYMediaPlayerImpl)
        {
            MiniPlayerPlugin delegate = ((GSYMediaPlayerImpl) player).getDelegateForDebug();
            if (delegate != null) telemetryPlayer = delegate;
        }
        if (telemetryPlayer instanceof Media3MediaPlayerImpl)
        {
            Media3MediaPlayerImpl media3 = (Media3MediaPlayerImpl) telemetryPlayer;
            appendDecoderAttemptState(out, media3.getDecoderCandidatesForDebug(),
                    media3.getDecoderEventsForDebug(),
                    media3.getSelectedVideoDecoderForDebug(),
                    media3.getSelectedAudioDecoderForDebug(),
                    media3.getSessionDecoderExclusionsForDebug(),
                    media3.getDecoderFallbackReasonForDebug(),
                    media3.getDecoderRecoveryResultForDebug(),
                    media3.getDecoderCodecErrorCountForDebug(),
                    media3.getAudioUnderrunCountForDebug(),
                    media3.getAudioOutputErrorCountForDebug(),
                    media3.getDecoderFormatChangeCountForDebug(),
                    media3.getDecoderTrackChangeCountForDebug());
        }
        else if (telemetryPlayer instanceof Exo2MediaPlayerImpl)
        {
            Exo2MediaPlayerImpl exo = (Exo2MediaPlayerImpl) telemetryPlayer;
            appendDecoderAttemptState(out, exo.getDecoderCandidatesForDebug(),
                    exo.getDecoderEventsForDebug(),
                    exo.getSelectedVideoDecoderForDebug(),
                    exo.getSelectedAudioDecoderForDebug(),
                    exo.getSessionDecoderExclusionsForDebug(),
                    exo.getDecoderFallbackReasonForDebug(),
                    exo.getDecoderRecoveryResultForDebug(),
                    exo.getDecoderCodecErrorCountForDebug(),
                    exo.getAudioUnderrunCountForDebug(),
                    exo.getAudioOutputErrorCountForDebug(),
                    exo.getDecoderFormatChangeCountForDebug(),
                    exo.getDecoderTrackChangeCountForDebug());
        }
    }

    private static void appendDecoderAttemptState(StringBuilder out, String candidates,
            String events, String selectedVideo, String selectedAudio, String exclusions,
            String fallbackReason, String recoveryResult, int codecErrors,
            int audioUnderruns, int audioOutputErrors, int formatChanges,
            int trackChanges)
    {
        out.append(";decoderCandidates=").append(safe(candidates));
        out.append(";decoderEvents=").append(safe(events));
        out.append(";selectedVideoDecoder=").append(safe(selectedVideo));
        out.append(";selectedAudioDecoder=").append(safe(selectedAudio));
        out.append(";sessionDecoderExclusions=").append(safe(exclusions));
        out.append(";decoderFallbackReason=").append(safe(fallbackReason));
        out.append(";decoderRecoveryResult=").append(safe(recoveryResult));
        out.append(";decoderCodecErrorCount=").append(codecErrors);
        out.append(";audioUnderrunCount=").append(audioUnderruns);
        out.append(";audioOutputErrorCount=").append(audioOutputErrors);
        out.append(";decoderFormatChangeCount=").append(formatChanges);
        out.append(";decoderTrackChangeCount=").append(trackChanges);
    }

    private static void appendFastSwitchState(StringBuilder out, MiniPlayerPlugin player)
    {
        MiniPlayerPlugin telemetryPlayer = player;
        if (player instanceof GSYMediaPlayerImpl)
        {
            MiniPlayerPlugin delegate = ((GSYMediaPlayerImpl) player).getDelegateForDebug();
            if (delegate != null)
                telemetryPlayer = delegate;
        }
        if (!(telemetryPlayer instanceof Media3MediaPlayerImpl))
            return;
        Media3MediaPlayerImpl media3 = (Media3MediaPlayerImpl) telemetryPlayer;
        out.append(";fastSwitchAttemptCount=")
                .append(media3.getFastSwitchAttemptCountForDebug());
        out.append(";fastSwitchSuccessCount=")
                .append(media3.getFastSwitchSuccessCountForDebug());
        out.append(";fastSwitchFallbackCount=")
                .append(media3.getFastSwitchFallbackCountForDebug());
        out.append(";fastSwitchAwaitingFirstFrame=")
                .append(media3.isFastSwitchAwaitingFirstFrameForDebug());
        out.append(";fastSwitchLastReason=")
                .append(safe(media3.getFastSwitchLastReasonForDebug()));
        out.append(";fastSwitchTargetUrl=")
                .append(safe(media3.getFastSwitchTargetUrlForDebug()));
    }

    private static void appendDvdTimestampState(StringBuilder out, MiniPlayerPlugin player)
    {
        MiniPlayerPlugin telemetryPlayer = player;
        if (player instanceof GSYMediaPlayerImpl)
        {
            MiniPlayerPlugin delegate = ((GSYMediaPlayerImpl) player).getDelegateForDebug();
            if (delegate != null)
                telemetryPlayer = delegate;
        }
        if (!(telemetryPlayer instanceof Media3MediaPlayerImpl))
            return;
        Media3MediaPlayerImpl media3 = (Media3MediaPlayerImpl) telemetryPlayer;
        out.append(";dvdLatestVideoSampleUs=")
                .append(media3.getDvdLatestVideoSampleUsForDebug());
        out.append(";dvdLatestAudioSampleUs=")
                .append(media3.getDvdLatestAudioSampleUsForDebug());
        out.append(";dvdAvSampleDeltaUs=")
                .append(media3.getDvdAvSampleDeltaUsForDebug());
        out.append(";dvdVideoTimestampCorrectionCount=")
                .append(media3.getDvdVideoTimestampCorrectionCountForDebug());
        out.append(";dvdMpeg2TimestampRepairEnabled=")
                .append(media3.isDvdMpeg2TimestampRepairEnabledForDebug());
        out.append(";dvdMpeg2ReportedFrameRateHz=")
                .append(media3.getDvdMpeg2ReportedFrameRateHzForDebug());
        out.append(";dvdMpeg2SequenceFrameRateHz=")
                .append(media3.getDvdMpeg2SequenceFrameRateHzForDebug());
        out.append(";dvdMpeg2EffectiveFieldDurationUs=")
                .append(media3.getDvdMpeg2EffectiveFieldDurationUsForDebug());
        out.append(";dvdMpeg2TelecineCadenceSeen=")
                .append(media3.isDvdMpeg2TelecineCadenceSeenForDebug());
        out.append(";dvdMpeg2SoftTelecineConfirmed=")
                .append(media3.isDvdMpeg2SoftTelecineConfirmedForDebug());
        out.append(";dvdMpeg2SoftTelecinePictureRewriteCount=")
                .append(media3.getDvdMpeg2SoftTelecinePictureRewriteCountForDebug());
        out.append(";dvdDiscontinuityRebaseCount=")
                .append(media3.getDvdDiscontinuityRebaseCountForDebug());
        out.append(";dvdPtsTrace=").append(safe(media3.getDvdPtsTraceForDebug()));
        out.append(";dvdScanTiming=").append(safe(media3.getDvdScanTimingForDebug()));
        out.append(";dvdFrameMetadataCount=")
                .append(media3.getDvdFrameMetadataCountForDebug());
        out.append(";dvdStc45Khz=").append(media3.getDvdStcForDebug());
        out.append(";dvdLogicalClockBaseMs=")
                .append(media3.getDvdLogicalClockBaseMsForDebug());
        out.append(";dvdNormalSourceClock=")
                .append(safe(media3.getDvdNormalSourceClockForDebug()));
        out.append(";dvdRenderedVideoClockDeltaUs=")
                .append(media3.getDvdRenderedVideoClockDeltaUsForDebug());
        out.append(";dvdLastFramePresentationDeltaUs=")
                .append(media3.getDvdLastFramePresentationDeltaUsForDebug());
        out.append(";dvdLastFrameReleaseDeltaUs=")
                .append(media3.getDvdLastFrameReleaseDeltaUsForDebug());
        out.append(";dvdMaxFrameReleaseDeltaUs=")
                .append(media3.getDvdMaxFrameReleaseDeltaUsForDebug());
        out.append(";dvdFrameReleaseGapCount=")
                .append(media3.getDvdFrameReleaseGapCountForDebug());
        out.append(";dvdFrameReleaseNonPositiveCount=")
                .append(media3.getDvdFrameReleaseNonPositiveCountForDebug());
        out.append(";dvdFrameReleaseUnder10MsCount=")
                .append(media3.getDvdFrameReleaseUnder10MsCountForDebug());
        out.append(";dvdFrameRelease10To25MsCount=")
                .append(media3.getDvdFrameRelease10To25MsCountForDebug());
        out.append(";dvdFrameRelease25To45MsCount=")
                .append(media3.getDvdFrameRelease25To45MsCountForDebug());
        out.append(";dvdFrameRelease45To75MsCount=")
                .append(media3.getDvdFrameRelease45To75MsCountForDebug());
        out.append(";dvdFrameRelease75To100MsCount=")
                .append(media3.getDvdFrameRelease75To100MsCountForDebug());
        out.append(";dvdFrameCadenceTrace=")
                .append(media3.getDvdFrameCadenceTraceForDebug());
        out.append(";dvdRequestedAudioStream=")
                .append(media3.getRequestedDvdAudioStreamForDebug());
        out.append(";dvdAppliedAudioStream=")
                .append(media3.getAppliedDvdAudioStreamForDebug());
        out.append(";dvdSelectedAudioFormatId=")
                .append(safe(media3.getSelectedDvdAudioFormatIdForDebug()));
        out.append(";dvdAvailableAudioFormatIds=")
                .append(safe(media3.getAvailableDvdAudioFormatIdsForDebug()));
        DvdDiagnostics spu = media3.getDvdSubpictureDiagnosticsForDebug();
        out.append(";dvdSpuFragments=").append(spu.spuFragments);
        out.append(";dvdCompletedSpuPackets=").append(spu.completedSpuPackets);
        out.append(";dvdMalformedSpuPackets=").append(spu.malformedSpuPackets);
        out.append(";dvdDecodedSpuEvents=").append(spu.decodedSpuEvents);
        out.append(";dvdDroppedSpuEvents=").append(spu.droppedSpuEvents);
        out.append(";dvdOverlaysPresented=").append(spu.overlaysPresented);
        out.append(";dvdOverlaysCleared=").append(spu.overlaysCleared);
        out.append(";dvdOverlayEventsScheduled=").append(spu.overlayEventsScheduled);
        out.append(";dvdOverlayEventsApplied=").append(spu.overlayEventsApplied);
        out.append(";dvdOverlayEventsStale=").append(spu.overlayEventsStale);
        out.append(";dvdLastOverlayEventUs=").append(spu.lastOverlayEventUs);
        out.append(";dvdLastOverlayClockUs=").append(spu.lastOverlayClockUs);
        out.append(";dvdLastOverlayOpaquePixels=").append(spu.lastOverlayOpaquePixels);
        out.append(";dvdHighlightVisible=").append(spu.highlightVisible);
        out.append(";dvdHighlightX1=").append(spu.highlightX1);
        out.append(";dvdHighlightY1=").append(spu.highlightY1);
        out.append(";dvdHighlightX2=").append(spu.highlightX2);
        out.append(";dvdHighlightY2=").append(spu.highlightY2);
        out.append(";dvdHighlightPaletteWord=").append(spu.highlightPaletteWord);
    }

    private static void appendSubtitleState(StringBuilder out, MiniPlayerPlugin player)
    {
        try
        {
            SubtitleTrack[] tracks = player.getSubtitleTracks();
            out.append(";subtitleTrackCount=").append(tracks.length);
            int selectedTrack = player.getSelectedSubtitleTrack();
            out.append(";selectedSubtitleTrack=")
                    .append(selectedTrack == MiniPlayerPlugin.DISABLE_TRACK ? -1 : selectedTrack);
            out.append(";selectedSubtitleTrackRaw=").append(selectedTrack);
            StringBuilder compactTracks = new StringBuilder();
            for (SubtitleTrack track : tracks)
            {
                if (compactTracks.length() > 0)
                    compactTracks.append('|');
                compactTracks.append(track.getIndex()).append(':')
                        .append(track.getSubtitleCodec()).append(':')
                        .append(track.getLanguage()).append(':')
                        .append(track.getLabel()).append(':')
                        .append(track.getAccessibilityChannel()).append(':')
                        .append(track.isSupported());
            }
            out.append(";subtitleTracks=").append(safe(compactTracks.toString()));
            out.append(";teletextDecoder=").append(safe(
                    TeletextSubtitleEngine.diagnostics()));
            MiniPlayerPlugin telemetryPlayer = player;
            if (player instanceof GSYMediaPlayerImpl)
            {
                MiniPlayerPlugin delegate = ((GSYMediaPlayerImpl) player).getDelegateForDebug();
                if (delegate != null)
                    telemetryPlayer = delegate;
            }
            if (telemetryPlayer instanceof BaseMediaPlayerImpl)
            {
                BaseMediaPlayerImpl base = (BaseMediaPlayerImpl) telemetryPlayer;
                out.append(";teletextCueUpdateCount=")
                        .append(base.getTeletextCueUpdateCountForDebug());
                out.append(";currentTeletextCueText=")
                        .append(safe(base.getCurrentTeletextCueTextForDebug()));
                out.append(";teletextOverlayVisible=")
                        .append(base.isTeletextOverlayVisibleForDebug());
                out.append(";teletextClockDrainCount=")
                        .append(base.getTeletextClockDrainCountForDebug());
                out.append(";teletextClockLastMediaTimeMs=")
                        .append(base.getTeletextClockLastMediaTimeMsForDebug());
                out.append(";fixedCaptionAttached=")
                        .append(base.isFixedCaptionAttachedForDebug());
                out.append(";fixedCaptionForwarding=")
                        .append(base.isFixedCaptionForwardingForDebug());
                out.append(";fixedCaptionClockUpdateCount=")
                        .append(base.getFixedCaptionClockUpdateCountForDebug());
                out.append(";fixedCaptionEvidenceRefreshCount=")
                        .append(base.getFixedCaptionEvidenceRefreshCountForDebug());
                out.append(";fixedCaptionEvidenceRefreshState=")
                        .append(safe(base.getFixedCaptionEvidenceRefreshStateForDebug()));
                out.append(";pushPausedZeroWitness=").append(safe(base.getPushPausedZeroWitnessForDebug()));
                out.append(";pushDetailedBufferStats=").append(opensagetv.vibe.miniclient.MiniClientConnection.detailedBufferStats);
                out.append(";pendingServerSubpictureCommand=")
                        .append(base.getPendingServerSubpictureCommandForDebug());
            }
            if (telemetryPlayer instanceof Media3MediaPlayerImpl)
            {
                Media3MediaPlayerImpl media3 = (Media3MediaPlayerImpl) telemetryPlayer;
                out.append(";pushForwardCacheState=").append(safe(media3.getForwardCacheStateForDebug()));
                out.append(";subtitleCueUpdateCount=").append(media3.getSubtitleCueUpdateCountForDebug());
                out.append(";subtitleNonEmptyCueCount=").append(media3.getSubtitleNonEmptyCueCountForDebug());
                out.append(";subtitleBitmapCueCount=").append(media3.getSubtitleBitmapCueCountForDebug());
                out.append(";currentSubtitleCueCount=").append(media3.getCurrentSubtitleCueCountForDebug());
                out.append(";lastSubtitleCueText=").append(safe(media3.getLastSubtitleCueTextForDebug()));
                out.append(";currentSubtitleCueText=").append(safe(media3.getCurrentSubtitleCueTextForDebug()));
                out.append(";subtitleOverlayAttached=").append(media3.isSubtitleOverlayAttachedForDebug());
                out.append(";legacyCaptionCallbackActive=").append(media3.isLegacyCaptionCallbackActiveForDebug());
                out.append(";legacyCaptionCallbackCount=").append(media3.getLegacyCaptionCallbackCountForDebug());
                out.append(";legacyCaptionCallbackBytes=").append(media3.getLegacyCaptionCallbackBytesForDebug());
            }
            else if (telemetryPlayer instanceof Exo2MediaPlayerImpl)
            {
                Exo2MediaPlayerImpl exo2 = (Exo2MediaPlayerImpl) telemetryPlayer;
                out.append(";pushForwardCacheState=").append(safe(exo2.getForwardCacheStateForDebug()));
                out.append(";subtitleCueUpdateCount=").append(exo2.getSubtitleCueUpdateCountForDebug());
                out.append(";subtitleNonEmptyCueCount=").append(exo2.getSubtitleNonEmptyCueCountForDebug());
                out.append(";subtitleBitmapCueCount=").append(exo2.getSubtitleBitmapCueCountForDebug());
                out.append(";currentSubtitleCueCount=").append(exo2.getCurrentSubtitleCueCountForDebug());
                out.append(";lastSubtitleCueText=").append(safe(exo2.getLastSubtitleCueTextForDebug()));
                out.append(";currentSubtitleCueText=").append(safe(exo2.getCurrentSubtitleCueTextForDebug()));
                out.append(";subtitleOverlayAttached=").append(exo2.isSubtitleOverlayAttachedForDebug());
                out.append(";legacyCaptionCallbackActive=").append(exo2.isLegacyCaptionCallbackActiveForDebug());
                out.append(";legacyCaptionCallbackCount=").append(exo2.getLegacyCaptionCallbackCountForDebug());
                out.append(";legacyCaptionCallbackBytes=").append(exo2.getLegacyCaptionCallbackBytesForDebug());
            }
            else if (telemetryPlayer instanceof opensagetv.vibe.miniclient.android.video.ijkplayer.IJKMediaPlayerImpl)
            {
                opensagetv.vibe.miniclient.android.video.ijkplayer.IJKMediaPlayerImpl ijk =
                        (opensagetv.vibe.miniclient.android.video.ijkplayer.IJKMediaPlayerImpl) telemetryPlayer;
                // IJK sends raw native data to SageTV; it has no local CEA
                // text renderer or Exo cue counter to fabricate here.
                out.append(";subtitleOverlayAttached=false");
                out.append(";legacyCaptionCallbackActive=").append(ijk.isLegacyCaptionCallbackActiveForDebug());
                out.append(";legacyCaptionCallbackCount=").append(ijk.getLegacyCaptionCallbackCountForDebug());
                out.append(";legacyCaptionCallbackBytes=").append(ijk.getLegacyCaptionCallbackBytesForDebug());
                out.append(";nativeStepCompleted=").append(ijk.getNativeStepCompletedForDebug());
                out.append(";nativeStepPending=").append(ijk.getNativeStepPendingForDebug());
                out.append(";nativeStepPositionMs=").append(ijk.getNativeStepPositionForDebug());
                out.append(";pushNativeClock=").append(safe(ijk.getPushNativeClockForDebug()));
            }
        }
        catch (Throwable t)
        {
            out.append(";subtitleStateError=").append(safe(t.getClass().getSimpleName()));
        }
    }

    private static void appendAudioState(StringBuilder out, MiniPlayerPlugin player)
    {
        try
        {
            int[] ids = player.getAudioTrackIds();
            String[] labels = player.getAudioTrackLabels();
            out.append(";selectedAudioTrack=").append(player.getSelectedAudioTrack());
            out.append(";audioTrackCount=").append(ids == null ? 0 : ids.length);
            StringBuilder compactTracks = new StringBuilder();
            if (ids != null)
            {
                for (int i = 0; i < ids.length; i++)
                {
                    if (compactTracks.length() > 0)
                        compactTracks.append('|');
                    compactTracks.append(ids[i]).append(':');
                    if (labels != null && i < labels.length)
                        compactTracks.append(labels[i]);
                }
            }
            out.append(";audioTracks=").append(safe(compactTracks.toString()));
        }
        catch (Throwable t)
        {
            out.append(";audioStateError=").append(safe(t.getClass().getSimpleName()));
        }
    }

    static String configuredValues(PrefStore prefs)
    {
        String audioChannels = prefs.getFixedEncodingAudioChannels();
        if (audioChannels == null || audioChannels.isEmpty())
            audioChannels = "source";
        return "player=" + safe(prefs.getString(PrefStore.Keys.default_player, PlayerBackend.DEFAULT_PREFERENCE))
                + ";streaming=" + safe(prefs.getStreamingMode())
                + ";pushBufferLimit=" + safe(LegacyPushBufferLimitPolicy.normalize(
                        prefs.getString(PrefStore.Keys.push_buffer_limit,
                                LegacyPushBufferLimitPolicy.AUTO)))
                + ";pushBufferEffectiveBytes="
                + LegacyPushBufferLimitPolicy.effectiveBytes(prefs.getString(
                        PrefStore.Keys.push_buffer_limit,
                        LegacyPushBufferLimitPolicy.AUTO))
                + ";decoding=" + safe(prefs.getString(PrefStore.Keys.decoding_method, DecodingMethod.DEFAULT_PREFERENCE))
                + ";gsyEngine=" + safe(prefs.getString(PrefStore.Keys.gsy_player_engine, GSYPlayerEngine.DEFAULT_PREFERENCE))
                + ";gsySystemProbe="
                + prefs.getBoolean(PrefStore.Keys.gsy_system_probe_enabled, false)
                + ";preferredAudioLanguage=" + safe(prefs.getString(PrefStore.Keys.preferred_audio_language, ""))
                + ";preferredSubtitleLanguage=" + safe(prefs.getString(PrefStore.Keys.preferred_subtitle_language, ""))
                + ";preferredCaptionStandard=" + safe(prefs.getString(PrefStore.Keys.preferred_caption_standard, "auto"))
                + ";preferredCaptionService=" + safe(prefs.getString(PrefStore.Keys.preferred_caption_service, "1"))
                + ";legacyServerCaptionMode="
                + safe(prefs.getString(PrefStore.Keys.legacy_server_caption_mode, "stv"))
                + ";captionCc1Type=" + safe(captionSlotType(prefs.getString(
                        PrefStore.Keys.caption_cc1_type, "auto")))
                + ";captionCc1Language=" + safe(prefs.getString(
                        PrefStore.Keys.caption_cc1_language, ""))
                + ";captionCc2Type=" + safe(captionSlotType(prefs.getString(
                        PrefStore.Keys.caption_cc2_type, "auto")))
                + ";captionCc2Language=" + safe(prefs.getString(
                        PrefStore.Keys.caption_cc2_language, ""))
                + ";fixedEncodingPreference=" + safe(prefs.getFixedEncodingPreference())
                + ";fixedEncodingFormat=" + safe(prefs.getFixedEncodingContainerFormat())
                + ";fixedVideoBitrateKbps=" + prefs.getFixedEncodingVideoBitrateKBPS()
                + ";fixedVideoFps=" + safe(prefs.getFixedEncodingFPS())
                + ";fixedKeyFrameInterval=" + prefs.getFixedEncodingKeyFrameInterval()
                + ";fixedUseBFrames=" + prefs.getFixedEncodingUseBFrames()
                + ";fixedVideoResolution=" + safe(prefs.getFixedEncodingVideoResolution())
                + ";fixedAudioCodec=" + safe(prefs.getFixedEncodingAudioCodec())
                + ";fixedAudioBitrateKbps=" + prefs.getFixedEncodingAudioBitrateKBPS()
                + ";fixedAudioChannels=" + safe(audioChannels)
                + ";fixedRemuxingPreference=" + safe(prefs.getFixedRemuxingPreference())
                + ";fixedRemuxingFormat=" + safe(prefs.getFixedRemuxingFormat())
                + ";fixedCaptionSideChannelEnabled="
                + prefs.getBoolean(PrefStore.Keys.fixed_caption_side_channel_enabled, false)
                + ";fixedCaptionSideChannelPort="
                + prefs.getInt(PrefStore.Keys.fixed_caption_side_channel_port, 31910)
                + ";mimDirectRequestedMode="
                + safe(prefs.getString(PrefStore.Keys.mim_direct_mode, "off"))
                + ";keepSessionInBackground="
                + prefs.getBoolean(PrefStore.Keys.keep_session_in_background, false)
                + ";resumeBackgroundPlayback="
                + prefs.getBoolean(PrefStore.Keys.resume_background_playback, true)
                + ";backgroundSessionTimeoutSeconds="
                + prefs.getInt(PrefStore.Keys.background_session_timeout_seconds, 300)
                + ";discPlaybackPolicy="
                + safe(prefs.getString(PrefStore.Keys.disc_playback_policy, "auto"))
                + ";discSkipMenus="
                + prefs.getBoolean(PrefStore.Keys.disc_skip_menus, false)
                + ";discSkipPreviews="
                + prefs.getBoolean(PrefStore.Keys.disc_skip_previews, false)
                + ";discCompatibilityFallback="
                + prefs.getBoolean(PrefStore.Keys.disc_compatibility_fallback, true)
                + ";discMpeg2TimestampRepair="
                + safe(prefs.getString(PrefStore.Keys.disc_mpeg2_timestamp_repair, "auto"))
                + ";waitForPlaybackBeforeFirstOsd="
                + prefs.getBoolean(PrefStore.Keys.wait_for_playback_before_first_osd, false)
                + ";unifiedGraphicsSurfaces="
                + prefs.getBoolean(PrefStore.Keys.unified_graphics_surfaces, false)
                + ";unifiedGraphicsAppliesNextConnection=true";
    }

    private static String captionSlotType(String value)
    {
        return CaptionSlotPolicy.normalizeType(value);
    }

    private static MiniClient requireClient(Context context)
    {
        MiniclientApplication app = MiniclientApplication.get(context);
        if (app == null || app.getClient() == null)
            throw new IllegalStateException("MiniClient application is not initialized");
        return app.getClient();
    }
}
