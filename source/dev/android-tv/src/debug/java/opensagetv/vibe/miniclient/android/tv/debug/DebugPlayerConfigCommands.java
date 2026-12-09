package opensagetv.vibe.miniclient.android.tv.debug;

import static opensagetv.vibe.miniclient.android.tv.debug.DebugValueParser.clean;
import static opensagetv.vibe.miniclient.android.tv.debug.DebugValueParser.parseBoolean;
import static opensagetv.vibe.miniclient.android.tv.debug.DebugValueParser.parseBoundedInt;
import static opensagetv.vibe.miniclient.android.tv.debug.DebugValueParser.safe;
import static opensagetv.vibe.miniclient.android.tv.debug.DebugValueParser.text;

import android.content.Context;
import android.content.Intent;

import opensagetv.vibe.miniclient.MiniClient;
import opensagetv.vibe.miniclient.LegacyPushBufferLimitPolicy;
import opensagetv.vibe.miniclient.android.MiniclientApplication;
import opensagetv.vibe.miniclient.android.prefs.AndroidPrefStore;
import opensagetv.vibe.miniclient.android.video.DecodingMethod;
import opensagetv.vibe.miniclient.android.video.PlayerBackend;
import opensagetv.vibe.miniclient.android.video.gsy.GSYPlayerEngine;
import opensagetv.vibe.miniclient.prefs.PrefStore;
import opensagetv.vibe.miniclient.net.SmbPathMapper;
import opensagetv.vibe.miniclient.media.TrackPreferencePolicy;
import opensagetv.vibe.miniclient.media.CaptionSlotPolicy;

/** Validates and applies debug-only player configuration for the next playback. */
final class DebugPlayerConfigCommands
{
    private DebugPlayerConfigCommands()
    {
    }

    static String configure(Context context, Intent intent)
    {
        MiniClient client = requireClient(context);
        PrefStore prefs = client.properties();

        String player = clean(intent.getStringExtra("player"));
        String streaming = clean(intent.getStringExtra("streaming"));
        String decoding = clean(intent.getStringExtra("decoding"));
        String gsyEngine = clean(intent.getStringExtra("gsy_engine"));
        String gsySystemProbe = clean(intent.getStringExtra("gsy_system_probe"));
        String preferredAudioLanguage = clean(intent.getStringExtra("preferred_audio_language"));
        String preferredSubtitleLanguage = clean(intent.getStringExtra("preferred_subtitle_language"));
        String preferredCaptionStandard = clean(intent.getStringExtra("preferred_caption_standard"));
        String preferredCaptionService = clean(intent.getStringExtra("preferred_caption_service"));
        String legacyServerCaptionMode = clean(intent.getStringExtra("legacy_server_caption_mode"));
        String captionCc1Type = clean(intent.getStringExtra("caption_cc1_type"));
        String captionCc1Language = clean(intent.getStringExtra("caption_cc1_language"));
        String captionCc2Type = clean(intent.getStringExtra("caption_cc2_type"));
        String captionCc2Language = clean(intent.getStringExtra("caption_cc2_language"));
        String fixedEncodingPreference = clean(intent.getStringExtra("fixed_encoding_preference"));
        String fixedEncodingFormat = clean(intent.getStringExtra("fixed_encoding_format"));
        String fixedVideoBitrateKbps = clean(intent.getStringExtra("fixed_video_bitrate_kbps"));
        String fixedVideoFps = clean(intent.getStringExtra("fixed_video_fps"));
        String fixedKeyFrameInterval = clean(intent.getStringExtra("fixed_key_frame_interval"));
        String fixedUseBFrames = clean(intent.getStringExtra("fixed_use_b_frames"));
        String fixedVideoResolution = clean(intent.getStringExtra("fixed_video_resolution"));
        String fixedAudioCodec = clean(intent.getStringExtra("fixed_audio_codec"));
        String fixedAudioBitrateKbps = clean(intent.getStringExtra("fixed_audio_bitrate_kbps"));
        String fixedAudioChannels = clean(intent.getStringExtra("fixed_audio_channels"));
        String fixedRemuxingPreference = clean(intent.getStringExtra("fixed_remuxing_preference"));
        String fixedRemuxingFormat = clean(intent.getStringExtra("fixed_remuxing_format"));
        String fixedCaptionEnabled = clean(intent.getStringExtra(
                "fixed_caption_side_channel_enabled"));
        String fixedCaptionPort = clean(intent.getStringExtra(
                "fixed_caption_side_channel_port"));
        String mimDirectMode = clean(intent.getStringExtra("mim_direct_mode"));
        String mimDirectDelivery=clean(intent.getStringExtra("mim_direct_delivery"));
        String mimHardwareBackend=clean(intent.getStringExtra("mim_direct_hardware_backend"));
        if(!mimHardwareBackend.isEmpty()&&!java.util.Arrays.asList("auto","qsv","nvenc","vaapi","amf","d3d12va").contains(mimHardwareBackend))
            throw new IllegalArgumentException("Unsupported fixed hardware backend");
        String mimDirectDeinterlace = clean(
                intent.getStringExtra("mim_direct_deinterlace"));
        String ijkSoftwareDeinterlace = clean(intent.getStringExtra("ijk_software_deinterlace"));
        String ijkDeinterlaceFilter = clean(intent.getStringExtra("ijk_deinterlace_filter"));
        String videoDeinterlaceMode = clean(intent.getStringExtra("video_deinterlace_mode"));
        String gpuFilter = clean(intent.getStringExtra("video_gpu_filter"));
        String gpuFieldOrder = clean(intent.getStringExtra("video_gpu_field_order"));
        String gpuOutputRate = clean(intent.getStringExtra("video_gpu_output_rate"));
        // SMB mappings and profile URLs can contain case-sensitive Linux/share
        // path components. Only command/enumeration tokens use clean().
        String smbMappings = text(intent.getStringExtra("smb_mappings"));
        String smbUsername = clean(intent.getStringExtra("smb_username"));
        String smbPassword = intent.getStringExtra("smb_password");
        String smbDomain = clean(intent.getStringExtra("smb_domain"));
        boolean clearSmbAuth = parseBoolean(clean(intent.getStringExtra("smb_clear_auth")), false);
        String smbProfileDirectory = text(intent.getStringExtra("smb_profile_directory"));
        String smbProfileUsername = clean(intent.getStringExtra("smb_profile_username"));
        String smbProfilePassword = intent.getStringExtra("smb_profile_password");
        String smbProfileDomain = clean(intent.getStringExtra("smb_profile_domain"));
        String smbDiagnosticsDirectory = text(intent.getStringExtra("smb_diagnostics_directory"));
        String smbDiagnosticsMode = clean(intent.getStringExtra("smb_diagnostics_mode"));
        String serverDiagnosticsEnabled = clean(intent.getStringExtra("server_diagnostics_enabled"));
        String automaticIncidentUploads=clean(intent.getStringExtra("automatic_incident_uploads"));
        String serverDiagnosticsPort = clean(intent.getStringExtra("server_diagnostics_port"));
        String clientWebEnabled = clean(intent.getStringExtra("client_web_enabled"));
        String clientWebPort = clean(intent.getStringExtra("client_web_port"));
        String smbDiagnosticsAuthMode = clean(intent.getStringExtra("smb_diagnostics_auth_mode"));
        String smbDiagnosticsUsername = clean(intent.getStringExtra("smb_diagnostics_username"));
        String smbDiagnosticsPassword = intent.getStringExtra("smb_diagnostics_password");
        String smbDiagnosticsDomain = clean(intent.getStringExtra("smb_diagnostics_domain"));
        String keepSessionInBackground = clean(intent.getStringExtra("keep_session_in_background"));
        String resumeBackgroundPlayback = clean(intent.getStringExtra("resume_background_playback"));
        String backgroundSessionTimeoutSeconds = clean(
                intent.getStringExtra("background_session_timeout_seconds"));
        String discPlaybackPolicy = clean(intent.getStringExtra("disc_playback_policy"));
        String discSkipMenus = clean(intent.getStringExtra("disc_skip_menus"));
        String discSkipPreviews = clean(intent.getStringExtra("disc_skip_previews"));
        String discCompatibilityFallback = clean(
                intent.getStringExtra("disc_compatibility_fallback"));
        String discMpeg2TimestampRepair = clean(
                intent.getStringExtra("disc_mpeg2_timestamp_repair"));
        String unifiedGraphicsSurfaces = clean(
                intent.getStringExtra("unified_graphics_surfaces"));
        String pushBufferLimit = clean(intent.getStringExtra("push_buffer_limit"));
        String waitForPlaybackBeforeFirstOsd = clean(
                intent.getStringExtra("wait_for_playback_before_first_osd"));
        boolean clearSmbProfileAuth = parseBoolean(
                clean(intent.getStringExtra("smb_profile_clear_auth")), false);
        boolean clearSmbDiagnosticsAuth = parseBoolean(
                clean(intent.getStringExtra("smb_diagnostics_clear_auth")), false);

        if (!keepSessionInBackground.isEmpty())
            prefs.setBoolean(PrefStore.Keys.keep_session_in_background,
                    parseBoolean(keepSessionInBackground, false));
        if (!resumeBackgroundPlayback.isEmpty())
            prefs.setBoolean(PrefStore.Keys.resume_background_playback,
                    parseBoolean(resumeBackgroundPlayback, true));
        if (!backgroundSessionTimeoutSeconds.isEmpty())
            prefs.setString(PrefStore.Keys.background_session_timeout_seconds,
                    Integer.toString(parseBoundedInt(backgroundSessionTimeoutSeconds, 300, 0, 86400)));
        if (!discPlaybackPolicy.isEmpty())
        {
            String value = discPlaybackPolicy.toLowerCase();
            if ("mim_main_feature".equals(value)) value = "transformed_main_feature";
            if (!("auto".equals(value) || "native".equals(value)
                    || "hybrid".equals(value) || "transformed_main_feature".equals(value)))
                throw new IllegalArgumentException("invalid disc playback policy: "
                        + discPlaybackPolicy);
            prefs.setString(PrefStore.Keys.disc_playback_policy, value);
        }
        if (!discSkipMenus.isEmpty())
            prefs.setBoolean(PrefStore.Keys.disc_skip_menus,
                    parseBoolean(discSkipMenus, false));
        if (!discSkipPreviews.isEmpty())
            prefs.setBoolean(PrefStore.Keys.disc_skip_previews,
                    parseBoolean(discSkipPreviews, false));
        if (!discCompatibilityFallback.isEmpty())
            prefs.setBoolean(PrefStore.Keys.disc_compatibility_fallback,
                    parseBoolean(discCompatibilityFallback, true));
        if (!discMpeg2TimestampRepair.isEmpty())
        {
            String value = discMpeg2TimestampRepair.toLowerCase();
            if (!("auto".equals(value) || "on".equals(value) || "off".equals(value)))
                throw new IllegalArgumentException("invalid DVD MPEG-2 timestamp repair mode: "
                        + discMpeg2TimestampRepair);
            prefs.setString(PrefStore.Keys.disc_mpeg2_timestamp_repair, value);
        }
        if (!waitForPlaybackBeforeFirstOsd.isEmpty())
            prefs.setBoolean(PrefStore.Keys.wait_for_playback_before_first_osd,
                    parseBoolean(waitForPlaybackBeforeFirstOsd, false));
        if (!unifiedGraphicsSurfaces.isEmpty())
            prefs.setBoolean(PrefStore.Keys.unified_graphics_surfaces,
                    parseBoolean(unifiedGraphicsSurfaces, false));
        if (!pushBufferLimit.isEmpty())
        {
            if (!LegacyPushBufferLimitPolicy.isValidPreference(pushBufferLimit))
                throw new IllegalArgumentException("invalid Push buffer limit: "
                        + pushBufferLimit);
            prefs.setString(PrefStore.Keys.push_buffer_limit,
                    LegacyPushBufferLimitPolicy.normalize(pushBufferLimit));
        }

        if (!player.isEmpty())
        {
            PlayerBackend parsed = PlayerBackend.fromPreference(player);
            if (!parsed.preferenceValue().equalsIgnoreCase(player))
                throw new IllegalArgumentException("invalid player: " + player);
            prefs.setString(PrefStore.Keys.default_player, parsed.preferenceValue());
        }

        if (!streaming.isEmpty())
        {
            String streamingPreference = "push".equals(streaming) || "push/dynamic".equals(streaming)
                    ? "dynamic" : streaming;
            if (!("dynamic".equals(streamingPreference) || "pull".equals(streamingPreference)
                    || "fixed".equals(streamingPreference)
                    || opensagetv.vibe.miniclient.StreamingModePolicy.isTranscodedPush(streamingPreference)
                    || AndroidPrefStore.STREAMING_MODE_SMB_DIRECT.equals(streamingPreference)
                    || AndroidPrefStore.STREAMING_MODE_SMB_AUTO.equals(streamingPreference)))
                throw new IllegalArgumentException("invalid streaming mode: " + streaming);
            prefs.setString(AndroidPrefStore.STREAMING_MODE, streamingPreference);
        }

        if (!decoding.isEmpty())
        {
            String decodingPreference = "fallback".equals(decoding) ? "hardware_preferred" : decoding;
            DecodingMethod parsed = DecodingMethod.fromPreference(decodingPreference);
            if (!parsed.preferenceValue().equalsIgnoreCase(decodingPreference))
                throw new IllegalArgumentException("invalid decoding method: " + decoding);
            prefs.setString(PrefStore.Keys.decoding_method, parsed.preferenceValue());
        }

        if (!gsyEngine.isEmpty())
        {
            GSYPlayerEngine parsed = GSYPlayerEngine.fromPreference(gsyEngine);
            if (!parsed.preferenceValue().equalsIgnoreCase(gsyEngine))
                throw new IllegalArgumentException("invalid GSY engine: " + gsyEngine);
            prefs.setString(PrefStore.Keys.gsy_player_engine, parsed.preferenceValue());
        }
        if (!gsySystemProbe.isEmpty())
            prefs.setBoolean(PrefStore.Keys.gsy_system_probe_enabled,
                    parseBoolean(gsySystemProbe, false));

        if (!preferredAudioLanguage.isEmpty())
        {
            if ("auto".equalsIgnoreCase(preferredAudioLanguage))
                prefs.setString(PrefStore.Keys.preferred_audio_language, "");
            else if (!TrackPreferencePolicy.isValidLanguage(preferredAudioLanguage))
                throw new IllegalArgumentException("invalid preferred audio language: " + preferredAudioLanguage);
            else
                prefs.setString(PrefStore.Keys.preferred_audio_language,
                        TrackPreferencePolicy.normalizeLanguage(preferredAudioLanguage));
        }
        if (!preferredSubtitleLanguage.isEmpty())
        {
            if ("auto".equalsIgnoreCase(preferredSubtitleLanguage))
                prefs.setString(PrefStore.Keys.preferred_subtitle_language, "");
            else if (!TrackPreferencePolicy.isValidLanguage(preferredSubtitleLanguage))
                throw new IllegalArgumentException("invalid preferred subtitle language: " + preferredSubtitleLanguage);
            else
                prefs.setString(PrefStore.Keys.preferred_subtitle_language,
                        TrackPreferencePolicy.normalizeLanguage(preferredSubtitleLanguage));
        }
        if (!preferredCaptionStandard.isEmpty())
        {
            if (!TrackPreferencePolicy.isValidCaptionStandard(preferredCaptionStandard))
                throw new IllegalArgumentException("invalid preferred caption standard: " + preferredCaptionStandard);
            prefs.setString(PrefStore.Keys.preferred_caption_standard,
                    TrackPreferencePolicy.normalizeCaptionStandard(preferredCaptionStandard));
        }
        if (!preferredCaptionService.isEmpty())
        {
            String standard = preferredCaptionStandard.isEmpty()
                    ? prefs.getString(PrefStore.Keys.preferred_caption_standard, "auto")
                    : preferredCaptionStandard;
            int service;
            try
            {
                service = Integer.parseInt(preferredCaptionService);
            }
            catch (NumberFormatException ex)
            {
                throw new IllegalArgumentException("invalid preferred caption service: " + preferredCaptionService);
            }
            int maximum = TrackPreferencePolicy.CAPTION_STANDARD_CEA608.equals(
                    TrackPreferencePolicy.normalizeCaptionStandard(standard)) ? 4 : 63;
            if (service < 1 || service > maximum)
                throw new IllegalArgumentException("preferred caption service must be 1-" + maximum);
            prefs.setString(PrefStore.Keys.preferred_caption_service, String.valueOf(service));
        }

        if (!legacyServerCaptionMode.isEmpty())
        {
            String value = legacyServerCaptionMode.toLowerCase();
            if (!("stv".equals(value) || "off".equals(value) || "cc1".equals(value)
                    || "cc2".equals(value) || "dvb".equals(value)))
                throw new IllegalArgumentException("invalid legacy server caption mode: "
                        + legacyServerCaptionMode);
            prefs.setString(PrefStore.Keys.legacy_server_caption_mode, value);
        }
        setCaptionSlotConfig(prefs, captionCc1Type, captionCc1Language, 1);
        setCaptionSlotConfig(prefs, captionCc2Type, captionCc2Language, 2);

        if (!fixedEncodingPreference.isEmpty())
        {
            String value = fixedEncodingPreference.toLowerCase();
            if (!("needed".equals(value) || "always".equals(value)))
                throw new IllegalArgumentException("invalid fixed encoding preference: " + fixedEncodingPreference);
            prefs.setString(AndroidPrefStore.FIXED_ENCODING_PREFERENCE, value);
        }
        if (!fixedEncodingFormat.isEmpty())
        {
            String value = fixedEncodingFormat.toLowerCase();
            if (!("matroska".equals(value) || "dvd".equals(value) || "mpegts".equals(value)))
                throw new IllegalArgumentException("invalid fixed encoding format: " + fixedEncodingFormat);
            prefs.setString(AndroidPrefStore.FIXED_ENCODING_FORMAT, value);
        }
        if (!fixedVideoBitrateKbps.isEmpty())
            prefs.setString(AndroidPrefStore.FIXED_ENCODING_VIDEO_BITRATE_KBPS,
                    String.valueOf(parseBoundedInt(fixedVideoBitrateKbps, 4000, 1, 100000)));
        if (!fixedVideoFps.isEmpty())
        {
            String value = fixedVideoFps.toUpperCase();
            if (!("SOURCE".equals(value) || "24".equals(value) || "29.97".equals(value) || "59.94".equals(value)))
                throw new IllegalArgumentException("invalid fixed video fps: " + fixedVideoFps);
            prefs.setString(AndroidPrefStore.FIXED_ENCODING_FPS, value);
        }
        if (!fixedKeyFrameInterval.isEmpty())
            prefs.setInt(AndroidPrefStore.FIXED_ENCODING_KEY_FRAME_INTERVAL, parseBoundedInt(fixedKeyFrameInterval, 10, 1, 600));
        if (!fixedUseBFrames.isEmpty())
            prefs.setBoolean(AndroidPrefStore.FIXED_ENCODING_USE_B_FRAMES, parseBoolean(fixedUseBFrames, true));
        if (!fixedVideoResolution.isEmpty())
        {
            String value = fixedVideoResolution.toUpperCase();
            if (!("SOURCE".equals(value) || "CIF".equals(value) || "D1".equals(value) || "720".equals(value) || "1080".equals(value)))
                throw new IllegalArgumentException("invalid fixed video resolution: " + fixedVideoResolution);
            prefs.setString(AndroidPrefStore.FIXED_ENCODING_VIDEO_RESOLUTION, value);
        }
        if (!fixedAudioCodec.isEmpty())
        {
            String value = fixedAudioCodec.toLowerCase();
            if (!("aac".equals(value) || "ac3".equals(value) || "mp2".equals(value)))
                throw new IllegalArgumentException("invalid fixed audio codec: " + fixedAudioCodec);
            prefs.setString(AndroidPrefStore.FIXED_ENCODING_AUDIO_CODEC, value);
        }
        if (!fixedAudioBitrateKbps.isEmpty())
            prefs.setString(AndroidPrefStore.FIXED_ENCODING_AUDIO_BITRATE_KBPS,
                    String.valueOf(parseBoundedInt(fixedAudioBitrateKbps, 128, 1, 10000)));
        if (!fixedAudioChannels.isEmpty())
        {
            String value = fixedAudioChannels.toLowerCase();
            if ("source".equals(value)) value = "";
            if (!("".equals(value) || "1".equals(value) || "2".equals(value) || "6".equals(value)))
                throw new IllegalArgumentException("invalid fixed audio channels: " + fixedAudioChannels);
            prefs.setString(AndroidPrefStore.FIXED_ENCODING_AUDIO_CHANNELS, value);
        }
        if (!fixedRemuxingPreference.isEmpty())
        {
            String value = fixedRemuxingPreference.toLowerCase();
            if (!("needed".equals(value) || "always".equals(value) || "off".equals(value)))
                throw new IllegalArgumentException("invalid fixed remuxing preference: " + fixedRemuxingPreference);
            prefs.setString(AndroidPrefStore.FIXED_REMUXING_PREFERENCE, value);
        }
        if (!fixedRemuxingFormat.isEmpty())
        {
            String value = fixedRemuxingFormat.toLowerCase();
            if (!("matroska".equals(value) || "dvd".equals(value) || "mpegts".equals(value)))
                throw new IllegalArgumentException("invalid fixed remuxing format: " + fixedRemuxingFormat);
            prefs.setString(AndroidPrefStore.FIXED_REMUXING_FORMAT, value);
        }
        if (!fixedCaptionEnabled.isEmpty())
            prefs.setBoolean(PrefStore.Keys.fixed_caption_side_channel_enabled,
                    parseBoolean(fixedCaptionEnabled, false));
        if (!fixedCaptionPort.isEmpty())
            prefs.setString(PrefStore.Keys.fixed_caption_side_channel_port,
                    String.valueOf(parseBoundedInt(fixedCaptionPort, 31910, 1024, 65535)));
        if (!mimDirectMode.isEmpty())
        {
            String value = mimDirectMode.toLowerCase();
            if (!("off".equals(value) || "copy".equals(value)
                    || "transcode".equals(value) || "hls".equals(value)))
                throw new IllegalArgumentException("invalid MIM Direct mode: "
                        + mimDirectMode);
            prefs.setString(PrefStore.Keys.mim_direct_mode, value);
        }
        if(!mimDirectDelivery.isEmpty()){
            if(!java.util.Arrays.asList("hls","http_ts","websocket_ts").contains(mimDirectDelivery))
                throw new IllegalArgumentException("Unsupported native delivery");
            prefs.setString(PrefStore.Keys.mim_direct_delivery,mimDirectDelivery);
        }
        if(!mimHardwareBackend.isEmpty())prefs.setString("mim_direct/hardware_backend",mimHardwareBackend);
        if (!mimDirectDeinterlace.isEmpty())
        {
            String value = mimDirectDeinterlace.toLowerCase();
            if (!("auto".equals(value) || "on".equals(value) || "off".equals(value)))
                throw new IllegalArgumentException("invalid MIM Direct deinterlace mode: "
                        + mimDirectDeinterlace);
            prefs.setString(PrefStore.Keys.mim_direct_deinterlace, value);
        }
        String runtimeRate=clean(intent.getStringExtra("mim_direct_runtime_rate"));
        if(!runtimeRate.isEmpty())prefs.setBoolean(PrefStore.Keys.mim_direct_runtime_rate,parseBoolean(runtimeRate,false));
        String adaptive=clean(intent.getStringExtra("mim_direct_adaptive_quality"));
        String minimum=clean(intent.getStringExtra("mim_direct_minimum_kbps"));
        if(!minimum.isEmpty()){
            int value=Integer.parseInt(minimum),maximum=prefs.getFixedEncodingVideoBitrateKBPS();
            if(value<250||value>maximum)throw new IllegalArgumentException("minimum bitrate outside Fixed range");
            prefs.setString(PrefStore.Keys.mim_direct_minimum_kbps,String.valueOf(value));
        }
        if(!adaptive.isEmpty()){
            boolean enabled=parseBoolean(adaptive,false);
            prefs.setBoolean(PrefStore.Keys.mim_direct_adaptive_quality,enabled);
            if("fixed".equals(prefs.getStreamingMode()))prefs.setString(AndroidPrefStore.STREAMING_MODE,enabled?"fixed_adjusted":"fixed");
        }
        if (!ijkSoftwareDeinterlace.isEmpty())
        {
            if (!("auto".equals(ijkSoftwareDeinterlace) || "off".equals(ijkSoftwareDeinterlace)))
                throw new IllegalArgumentException("invalid IJK software deinterlace mode");
            prefs.setString(PrefStore.Keys.ijk_software_deinterlace, ijkSoftwareDeinterlace);
        }
        if (!ijkDeinterlaceFilter.isEmpty())
        {
            if (!("auto".equals(ijkDeinterlaceFilter) || "fast".equals(ijkDeinterlaceFilter) || "yadif".equals(ijkDeinterlaceFilter)))
                throw new IllegalArgumentException("invalid IJK deinterlace filter");
            prefs.setString(PrefStore.Keys.ijk_deinterlace_filter, ijkDeinterlaceFilter);
        }
        if (!videoDeinterlaceMode.isEmpty())
        {
            if (!("auto".equals(videoDeinterlaceMode) || "off".equals(videoDeinterlaceMode)
                    || "client".equals(videoDeinterlaceMode) || "client_gpu".equals(videoDeinterlaceMode)
                    || "mim".equals(videoDeinterlaceMode)))
                throw new IllegalArgumentException("invalid video deinterlace mode");
            prefs.setString(PrefStore.Keys.video_deinterlace_mode, videoDeinterlaceMode);
        }
        if (!gpuFilter.isEmpty()) {
            if (!("fast".equals(gpuFilter) || "motion".equals(gpuFilter) || "inspect".equals(gpuFilter))) throw new IllegalArgumentException("invalid GPU filter");
            prefs.setString(PrefStore.Keys.video_gpu_filter,gpuFilter);
        }
        if (!gpuFieldOrder.isEmpty()) {
            if (!("auto".equals(gpuFieldOrder) || "top".equals(gpuFieldOrder) || "bottom".equals(gpuFieldOrder))) throw new IllegalArgumentException("invalid GPU field order");
            prefs.setString(PrefStore.Keys.video_gpu_field_order,gpuFieldOrder);
        }
        if (!gpuOutputRate.isEmpty()) {
            if (!("frame".equals(gpuOutputRate) || "field".equals(gpuOutputRate))) throw new IllegalArgumentException("invalid GPU output rate");
            prefs.setString(PrefStore.Keys.video_gpu_output_rate,gpuOutputRate);
        }

        if (!smbMappings.isEmpty())
        {
            SmbPathMapper.parse(smbMappings);
            prefs.setString(AndroidPrefStore.SMB_MAPPINGS, smbMappings);
        }
        if (clearSmbAuth)
        {
            prefs.setString(AndroidPrefStore.SMB_USERNAME, "");
            prefs.setString(AndroidPrefStore.SMB_PASSWORD, "");
            prefs.setString(AndroidPrefStore.SMB_DOMAIN, "");
        }
        else
        {
            if (!smbUsername.isEmpty()) prefs.setString(AndroidPrefStore.SMB_USERNAME, smbUsername);
            if (smbPassword != null && !smbPassword.isEmpty())
                prefs.setString(AndroidPrefStore.SMB_PASSWORD, smbPassword);
            if (!smbDomain.isEmpty()) prefs.setString(AndroidPrefStore.SMB_DOMAIN, smbDomain);
        }

        if (!smbProfileDirectory.isEmpty())
        {
            SmbPathMapper.parse("/ => " + smbProfileDirectory).map("/");
            prefs.setString(AndroidPrefStore.SMB_PROFILE_DIRECTORY, smbProfileDirectory);
        }
        if (clearSmbProfileAuth)
        {
            prefs.setString(AndroidPrefStore.SMB_PROFILE_USERNAME, "");
            prefs.setString(AndroidPrefStore.SMB_PROFILE_PASSWORD, "");
            prefs.setString(AndroidPrefStore.SMB_PROFILE_DOMAIN, "");
        }
        else
        {
            if (!smbProfileUsername.isEmpty())
                prefs.setString(AndroidPrefStore.SMB_PROFILE_USERNAME, smbProfileUsername);
            if (smbProfilePassword != null && !smbProfilePassword.isEmpty())
                prefs.setString(AndroidPrefStore.SMB_PROFILE_PASSWORD, smbProfilePassword);
            if (!smbProfileDomain.isEmpty())
                prefs.setString(AndroidPrefStore.SMB_PROFILE_DOMAIN, smbProfileDomain);
        }

        if (!clientWebPort.isEmpty()) {
            int port = Integer.parseInt(clientWebPort);
            if (port < 1024 || port > 65535) throw new IllegalArgumentException("Invalid client web port");
            prefs.setString(AndroidPrefStore.CLIENT_WEB_PORT, Integer.toString(port));
        }
        if (!clientWebEnabled.isEmpty()) {
            if (!"true".equals(clientWebEnabled) && !"false".equals(clientWebEnabled))
                throw new IllegalArgumentException("Invalid client web enable value");
            prefs.setBoolean(AndroidPrefStore.CLIENT_WEB_ENABLED, Boolean.parseBoolean(clientWebEnabled));
        }
        if (!serverDiagnosticsPort.isEmpty()) {
            int port = Integer.parseInt(serverDiagnosticsPort);
            if (port < 1024 || port > 65535) throw new IllegalArgumentException("invalid server diagnostic port");
            prefs.setString(AndroidPrefStore.SERVER_DIAGNOSTICS_PORT, Integer.toString(port));
        }
        if (!serverDiagnosticsEnabled.isEmpty()) {
            if (!"true".equals(serverDiagnosticsEnabled) && !"false".equals(serverDiagnosticsEnabled))
                throw new IllegalArgumentException("server diagnostic enable must be Boolean");
            prefs.setBoolean(AndroidPrefStore.SERVER_DIAGNOSTICS_ENABLED, Boolean.parseBoolean(serverDiagnosticsEnabled));
        }
        if(!automaticIncidentUploads.isEmpty()) {
            if(!"true".equals(automaticIncidentUploads)&&!"false".equals(automaticIncidentUploads))
                throw new IllegalArgumentException("automatic_incident_uploads must be true or false");
            prefs.setBoolean(AndroidPrefStore.AUTOMATIC_INCIDENT_UPLOADS,Boolean.parseBoolean(automaticIncidentUploads));
        }
        if (!smbDiagnosticsDirectory.isEmpty())
        {
            SmbPathMapper.parse("/ => " + smbDiagnosticsDirectory).map("/");
            prefs.setString(AndroidPrefStore.SMB_DIAGNOSTICS_DIRECTORY, smbDiagnosticsDirectory);
        }
        if (!smbDiagnosticsMode.isEmpty())
        {
            String value = smbDiagnosticsMode.toLowerCase();
            if (!(AndroidPrefStore.DIAGNOSTICS_MODE_OFF.equals(value)
                    || AndroidPrefStore.DIAGNOSTICS_MODE_ON_REQUEST.equals(value)
                    || AndroidPrefStore.DIAGNOSTICS_MODE_ALWAYS.equals(value)))
                throw new IllegalArgumentException("invalid diagnostics SMB mode");
            prefs.setString(AndroidPrefStore.SMB_DIAGNOSTICS_MODE, value);
        }
        if (!smbDiagnosticsAuthMode.isEmpty())
        {
            String value = smbDiagnosticsAuthMode.toLowerCase();
            if (!(AndroidPrefStore.SMB_AUTH_ANONYMOUS.equals(value)
                    || AndroidPrefStore.SMB_AUTH_CREDENTIALS.equals(value)))
                throw new IllegalArgumentException("invalid diagnostics SMB authentication mode");
            prefs.setString(AndroidPrefStore.SMB_DIAGNOSTICS_AUTH_MODE, value);
        }
        if (clearSmbDiagnosticsAuth)
        {
            prefs.setString(AndroidPrefStore.SMB_DIAGNOSTICS_USERNAME, "");
            prefs.setString(AndroidPrefStore.SMB_DIAGNOSTICS_PASSWORD, "");
            prefs.setString(AndroidPrefStore.SMB_DIAGNOSTICS_DOMAIN, "");
        }
        else
        {
            if (!smbDiagnosticsUsername.isEmpty())
                prefs.setString(AndroidPrefStore.SMB_DIAGNOSTICS_USERNAME, smbDiagnosticsUsername);
            if (smbDiagnosticsPassword != null && !smbDiagnosticsPassword.isEmpty())
                prefs.setString(AndroidPrefStore.SMB_DIAGNOSTICS_PASSWORD, smbDiagnosticsPassword);
            if (!smbDiagnosticsDomain.isEmpty())
                prefs.setString(AndroidPrefStore.SMB_DIAGNOSTICS_DOMAIN, smbDiagnosticsDomain);
        }

        return "op=config;" + DebugStateProvider.configuredValues(prefs)
                + ";smbAuthConfigured="
                + !prefs.getString(AndroidPrefStore.SMB_USERNAME, "").isEmpty()
                + ";smbProfileDirectoryConfigured="
                + !prefs.getString(AndroidPrefStore.SMB_PROFILE_DIRECTORY, "").isEmpty()
                + ";smbProfileAuthConfigured="
                + !prefs.getString(AndroidPrefStore.SMB_PROFILE_USERNAME, "").isEmpty()
                + ";smbDiagnosticsMode="
                + safe(prefs.getString(AndroidPrefStore.SMB_DIAGNOSTICS_MODE,
                        AndroidPrefStore.DIAGNOSTICS_MODE_OFF))
                + ";smbDiagnosticsDirectoryConfigured="
                + !prefs.getString(AndroidPrefStore.SMB_DIAGNOSTICS_DIRECTORY, "").isEmpty()
                + ";smbDiagnosticsCredentialAuth="
                + AndroidPrefStore.SMB_AUTH_CREDENTIALS.equals(prefs.getString(
                        AndroidPrefStore.SMB_DIAGNOSTICS_AUTH_MODE,
                        AndroidPrefStore.SMB_AUTH_ANONYMOUS))
                + ";fixedCaptionSideChannelAppliesNextConnection=true"
                + ";appliesNextPlayback=true";
    }

    private static void setCaptionSlotConfig(PrefStore prefs, String type,
            String language, int channel)
    {
        if (!type.isEmpty())
        {
            String normalized = CaptionSlotPolicy.normalizeType(type);
            String supplied = type.trim().toLowerCase().replace("-", "");
            if (!normalized.equals(supplied))
                throw new IllegalArgumentException("invalid CC" + channel + " type: " + type);
            prefs.setString(channel == 1 ? PrefStore.Keys.caption_cc1_type
                    : PrefStore.Keys.caption_cc2_type, normalized);
        }
        if (!language.isEmpty())
        {
            String normalized = "auto".equalsIgnoreCase(language) ? ""
                    : TrackPreferencePolicy.normalizeLanguage(language);
            if (!normalized.isEmpty() && !TrackPreferencePolicy.isValidLanguage(normalized))
                throw new IllegalArgumentException("invalid CC" + channel + " language: " + language);
            prefs.setString(channel == 1 ? PrefStore.Keys.caption_cc1_language
                    : PrefStore.Keys.caption_cc2_language, normalized);
        }
    }

    private static MiniClient requireClient(Context context)
    {
        MiniclientApplication app = MiniclientApplication.get(context);
        if (app == null || app.getClient() == null)
            throw new IllegalStateException("MiniClient application is not initialized");
        return app.getClient();
    }
}
