/*
 * Copyright 2015 The SageTV Authors. All Rights Reserved.
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *  http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
package opensagetv.vibe.miniclient;

import java.io.IOException;

import opensagetv.vibe.miniclient.media.SubtitleTrack;
import opensagetv.vibe.miniclient.uibridge.Dimension;
import opensagetv.vibe.miniclient.uibridge.Rectangle;

public interface MiniPlayerPlugin extends Runnable
{
     int DISABLE_TRACK = 8192;
     int PREFERRED_TRACK = -2;


    /**
     * Indicates the MediaPlayer is in an uninitialized state
     */
    int NO_STATE = 0;
    /**
     * Indicates the MediaPlayer has loaded a file and is ready for playback
     */
    int LOADED_STATE = 1;
    /**
     * The MediaPlayer is playing
     */
    int PLAY_STATE = 2;
    /**
     * The MediaPlayer is paused
     */
    int PAUSE_STATE = 3;
    /**
     * The MediaPlayer is stopped
     */
    int STOPPED_STATE = 4;
    /**
     * The MediaPlayer has encountered an end of stream
     */
    int EOS_STATE = 5;

    void free();

    /**
     * Sets the push to true to use PUSH or false to use PULL
     *
     * @param b
     */
    void setPushMode(boolean b);

    /**
     * Identifies whether the active/growing-file hints came from the Vibe URL
     * metadata extension. Stock SageTV servers do not provide those hints, so
     * clients must verify the historical extension-based active-file guess.
     */
    default void setServerMediaMetadataExplicit(boolean explicit) { }

    /**
     * Should check pushMode to determine if PUSH or PULL is being used
     */
    void load(byte majorTypeHint, byte minorTypeHint, String encodingHint, String urlString, String hostname, boolean timeshifted, long bufferSize);

    /**
     * Return the current play time on the MediaPlayer.  lastServerTime will be passed when PUSH is used to indicate the
     * last media time after a PUSH happened.  In the case where the player's time reset's to 0, then this can be used
     * by the player to append the lastServerTime+playerTime to get the "real" playback time.
     *
     * @param lastServerTime
     * @return
     */
    long getMediaTimeMillis(long lastServerTime);

    /**
     * Appears to be used only during detailed buffered stats
     * @return
     */
    int getState();

    void setMute(boolean b);

    /** Current server/player mute state when the backend can report it. */
    default boolean isMuted() { return false; }

    void stop();

    void pause();

    void play();

    /**
     * Requests a signed playback rate. Implementations return the rate they
     * accepted; the compatibility default remains normal 1x playback.
     */
    default float setPlaybackRate(float rate)
    {
        return 1.0f;
    }

    /** Bound native DVD reserves during one virtual skip; other paths ignore it. */
    default void setNativeDvdSkipPulseActive(boolean active) { }

    /** Current accepted playback rate, including while paused. */
    default float getPlaybackRate()
    {
        return 1.0f;
    }

    /** True after this playback generation has presented its first video frame. */
    default boolean hasRenderedFirstVideoFrame() { return false; }

    /** Whether this active backend can apply a presentation-only subtitle offset. */
    default boolean supportsSubtitleOffset() { return false; }

    /**
     * Apply a bounded subtitle/caption presentation offset without changing
     * SageTV's reported media clock. Positive values present later.
     */
    default boolean setSubtitleOffsetMillis(int offsetMs) { return false; }

    default int getSubtitleOffsetMillis() { return 0; }

    /** True only for locally rendered text captions/subtitles. */
    default boolean supportsTextSubtitlePresentation() { return false; }

    /**
     * Apply bounded text presentation without changing DVD bitmap subpictures.
     * The safe-area value is percent of the video height above the bottom edge;
     * text scale is a percentage of the backend's normal caption size.
     */
    default boolean setTextSubtitlePresentation(int safeAreaPercent,
            int textScalePercent, String style) { return false; }

    default int getTextSubtitleSafeAreaPercent() { return 18; }

    default int getTextSubtitleScalePercent() { return 100; }

    default String getTextSubtitleStyle() { return "system"; }

    /** Whether this active output path can apply an audio offset reliably. */
    default boolean supportsAudioOffset() { return false; }

    /** Positive values present audio later; unsupported outputs return false. */
    default boolean setAudioOffsetMillis(int offsetMs) { return false; }

    default int getAudioOffsetMillis() { return 0; }

    /** True when this backend can offset encoded passthrough at the A/V clock layer. */
    default boolean supportsPassthroughAudioOffset() { return false; }

    /** Enables or disables the encoded-passthrough clock-offset path for this session. */
    default boolean setPassthroughAudioOffsetEnabled(boolean enabled) { return false; }

    /** Whether the encoded-passthrough clock-offset path is active. */
    default boolean isPassthroughAudioOffsetEnabled() { return false; }

    /** Bounded diagnostic description of the active audio-offset implementation. */
    default String getAudioOffsetSummary() { return supportsAudioOffset()
            ? "decoded PCM sample offset" : "unavailable"; }

    /** Resolved active content frame rate, or a non-positive value if unknown. */
    default float getContentFrameRateHz() { return -1f; }

    /**
     * Rebind or refresh the active local video output without reopening or
     * repositioning the SageTV transport. Implementations must leave the
     * incoming byte stream, logical media clock, play/pause state, and audio
     * selection intact. This is primarily used after an HDMI display-mode
     * transition where Android may need its Surface/decoder output refreshed.
     */
    default boolean refreshVideoOutput() { return false; }

    void seek(long timeMS);

    /**
     * Whether command29 can address the active decoder's timeline. This is not
     * permission to restart/seek a Push producer. Preserve existing third-party
     * implementations; Android overrides using its actual transport ownership.
     */
    default boolean canHandleServerSeek() { return true; }

    /** Bounded local feedback; command29 itself has no wire acknowledgement. */
    default void onUnsupportedServerSeek(long requestedMs) { }

    /**
     * Requests a signed number of video frames while paused. Implementations
     * return false when the current backend/transport cannot step safely.
     */
    default boolean frameStep(int amount)
    {
        return false;
    }

    /**
     * Servers is telling us that there is no more data.  We can still play any buffered data
     * but no more data is coming.  This is only used during PUSH mode.
     */
    void setServerEOS();

    long getLastFileReadPos();

    int getVolume();

    int setVolume(float v);

    /**
     * Set the audio track to be played back.
     * @param streamPos The audio track position (zero based) in the file
     */
    void setAudioTrack(int streamPos);

    /** Original-source ordinal from stock STV, distinct from output track IDs. */
    default void setServerAudioTrack(int ordinal) { setAudioTrack(ordinal); }

    /** Stable identifiers accepted by {@link #setAudioTrack(int)} for the active media. */
    default int[] getAudioTrackIds() { return new int[0]; }

    /** Human-readable labels corresponding one-for-one with {@link #getAudioTrackIds()}. */
    default String[] getAudioTrackLabels() { return new String[0]; }

    /** Active identifier from {@link #getAudioTrackIds()}, or -1 when unknown. */
    default int getSelectedAudioTrack() { return -1; }

    /** Read-only description of the resolved audio output path. */
    default String getAudioOutputSummary() { return "unknown"; }

    /** True only when this backend can safely switch passthrough without changing transport. */
    default boolean supportsAudioPassthroughControl() { return false; }

    /** Apply a session-only passthrough policy. Unsupported outputs return false. */
    default boolean setAudioPassthroughEnabled(boolean enabled) { return false; }

    /** Resolved policy for the active output; false means decoded PCM. */
    default boolean isAudioPassthroughEnabled() { return false; }

    /** True when the backend can release and recreate its active audio output. */
    default boolean supportsAudioOutputRestart() { return false; }

    /**
     * Recreates the active player/audio renderer without changing the selected
     * output policy, track, offset, transport, or SageTV-owned position.
     */
    default boolean restartAudioOutput() { return false; }

    /**
     * Temporarily releases this player's audio renderer so an exclusive local
     * diagnostic (for example the encoded A/V sync fixture) can own the
     * platform AudioTrack. Video and the SageTV transport remain active.
     *
     * <p>The default is deliberately unsupported: muting does not release an
     * encoded passthrough AudioTrack and must not be mistaken for suspension.</p>
     */
    default boolean suspendAudioForExclusiveDiagnostic() { return false; }

    /** Restores audio after {@link #suspendAudioForExclusiveDiagnostic()}. */
    default void resumeAudioAfterExclusiveDiagnostic() { }

    /**
     * Set the subtitle track to be played back.
     * @param streamPos The audio track position (zero based) in the file
     */
    void setSubtitleTrack(int streamPos);

    /**
     * Selects the configured preferred subtitle/caption service. SageTV still
     * owns whether captions are enabled; the default preserves legacy track 0.
     */
    default void setPreferredSubtitleTrack()
    {
        setSubtitleTrack(0);
    }

    /**
     * The subtitle track that is currently selected
     * @return the select track index or DISABLE_TRACK if none are selected
     * or if subtitles are not supported
     */
    int getSelectedSubtitleTrack();

    /**
     * Gets the count of Subtitle/ClosedCaption tracks the player identified
     */
    int getSubtitleTrackCount();

    /**
     * Get the list of tracks the player has identified.  Returns an empty array if no tracks were found, or if
     * the player does not support rendering subtitles.
     *
     * @return Array of support subtitle tracks
     */
    SubtitleTrack[] getSubtitleTracks();

    /**
     * True after the active stream has produced at least one valid CEA caption
     * sample. TS extractors may declare compatibility CEA tracks up front, so
     * their presence alone is not proof that the broadcast contains CEA data.
     */
    default boolean hasObservedCeaCaptionData() { return false; }

    /** Map a decoder-owned subtitle service into the stock STV's CC1/CC2 slot. */
    default boolean mapSubtitleTrackToClosedCaptionChannel(int channel, int trackId)
    {
        return false;
    }

    /** Active decoder-owned track mapped to stock CC1/CC2, or DISABLE_TRACK. */
    default int getMappedSubtitleTrackForClosedCaptionChannel(int channel)
    {
        return DISABLE_TRACK;
    }

    /** Resolve and apply a virtual SageTV CC1/CC2 slot to the active stream. */
    default boolean applyClosedCaptionSlot(int channel, String type, String language)
    {
        return false;
    }

    /** Select the first discovered DVB bitmap subtitle service for explicit local DVB mode. */
    default boolean applyDvbCaptionTrack()
    {
        return false;
    }

    void setVideoRectangles(Rectangle srcRect, Rectangle destRect, boolean hideCursor);

    Dimension getVideoDimensions();

    void pushData(byte[] cmddata, int bufDataOffset, int buffSize) throws IOException;

    void flush();

    /**
     * Arms bounded local Push recovery for a server-owned playback navigation
     * request. Implementations must still require the subsequent server FLUSH
     * and timestamp anchor; this method does not perform or replace the seek.
     */
    default void armPostSeekPushRecovery(SageCommand command) { }

    /** Supplies the first timestamp anchor of a new server Push byte epoch. */
    default void onServerPushAnchor(long anchorMs) { }

    /**
     * Publishes the stock MiniDVDPlayer trick-play mode that begins at the
     * supplied byte offset in the current DVD Push epoch.  The server already
     * selects forward/backward VOBUs; DVD-aware clients use this marker to
     * compress or reverse their presentation timestamps instead of scheduling
     * the sparse pictures at their authored, normal-play times.
     *
     * @return true when the backend starts a replacement DVD byte epoch;
     *         false when it preserves the existing byte boundary or does not
     *         implement native DVD trick play.
     */
    default boolean onServerDvdTrickMode(float rate, long bytePosition) { return false; }

    /** True only when native DVD scan reports a usable displayed source clock. */
    default boolean supportsNativeDvdSkipPulse() { return false; }

    /**
     * Return the # of bytes left in the media buffer
     *
     * @return
     */
    int getBufferLeft();

    /** Queued decoder/render duration beyond the current playback position, or -1 if unknown. */
    default long getBufferedPlaybackAheadMillis() { return -1L; }

    /**
     * Set the Advanced Aspect Ratio Mode for the player
     *
     * @param aspectMode
     */
    void setVideoAdvancedAspect(String aspectMode);

    /**
     * DVD navigation metadata sent by SageTV's server-side MiniDVDPlayer.
     * Backends that only need the pushed MPEG program stream may leave these
     * as no-ops; menu-capable renderers can use them for SPU/highlight state.
     */
    default void dvdNewCell(int payloadSize, byte[] payload) { }

    default void dvdSetClut(int payloadSize, byte[] payload) { }

    default void dvdSetSpuControl(int payloadSize, byte[] payload) { }

    /**
     * Returns true only while the server has supplied an active authored DVD
     * button highlight.  Android uses this to route the directional pad to
     * DVD navigation without changing the user's normal playback key map for
     * DVD titles, previews, or other video.
     */
    default boolean isDvdMenuNavigationActive() { return false; }

    default void dvdSetStc(int stc) { }

    /** Explicit owned-stream clock only; unknown backends retain native DVD. */
    default boolean supportsOwnedDvdPresentationClock() { return false; }
    /** Current rendered, zero-based decoder epoch; negative means not ready. */
    default long getOwnedDvdPresentedPositionMillis() { return -1L; }

    default void dvdSetFormat(int format) { }

    default void dvdSetStream(int streamType, int streamPosition) { }
}
