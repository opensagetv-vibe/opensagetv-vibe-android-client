package opensagetv.vibe.miniclient.android.prefs;

import android.content.SharedPreferences;

import java.util.Map;
import java.util.Set;
import java.util.TreeSet;

import opensagetv.vibe.miniclient.MiniClientConnection;
import opensagetv.vibe.miniclient.prefs.PrefStore;

/**
 * Created by seans on 08/11/15.
 */
public class AndroidPrefStore implements PrefStore
{
    //<editor-fold name="Constants">

    public static final String STREAMING_MODE = "streaming_mode";
    public static final String STREAMING_MODE_DEFAULT = "dynamic";
    public static final String STREAMING_MODE_SMB_DIRECT = "smb_direct";
    public static final String STREAMING_MODE_SMB_AUTO = "smb_auto";

    public static final String SMB_MAPPINGS = "smb_direct/mappings";
    public static final String SMB_USERNAME = "smb_direct/username";
    public static final String SMB_PASSWORD = "smb_direct/password";
    public static final String SMB_DOMAIN = "smb_direct/domain";
    public static final String SMB_READ_AHEAD_KB = "smb_direct/read_ahead_kb";
    public static final String SMB_SOURCE_PREFIX = "smb_direct/source_prefix";
    public static final String SMB_MEDIA_SERVER_ID = "smb_direct/server_id";
    public static final String SMB_MEDIA_FOLDER = "smb_direct/folder";
    public static final String SMB_PROFILE_DIRECTORY = "smb_profiles/directory";
    public static final String SMB_PROFILE_SERVER_ID = "smb_profiles/server_id";
    public static final String SMB_PROFILE_FOLDER = "smb_profiles/folder";
    public static final String SMB_PROFILE_NAME = "smb_profiles/name";
    public static final String SMB_PROFILE_SELECTED = "smb_profiles/selected";
    public static final String SMB_PROFILE_USERNAME = "smb_profiles/auth/username";
    public static final String SMB_PROFILE_PASSWORD = "smb_profiles/auth/password";
    public static final String SMB_PROFILE_DOMAIN = "smb_profiles/auth/domain";
    public static final String SMB_DIAGNOSTICS_DIRECTORY = "smb_diagnostics/directory";
    public static final String SERVER_DIAGNOSTICS_ENABLED = "server_diagnostics/enabled";
    public static final String AUTOMATIC_INCIDENT_UPLOADS = "server_diagnostics/automatic_incidents";
    public static final String AUTOMATIC_INCIDENT_STATUS = "server_diagnostics/automatic_status";
    public static final String SERVER_DIAGNOSTICS_PORT = "server_diagnostics/port";
    public static final String SERVER_DIAGNOSTICS_STATUS = "server_diagnostics/status";
    public static final String SERVER_DIAGNOSTICS_LAST_TIME = "server_diagnostics/last_time";
    public static final String CLIENT_WEB_ENABLED = "client_diagnostics_web/enabled";
    public static final String CLIENT_WEB_PORT = "client_diagnostics_web/port";
    public static final String CLIENT_WEB_STATUS = "client_diagnostics_web/status";
    public static final String SMB_DIAGNOSTICS_SERVER_ID = "smb_diagnostics/server_id";
    public static final String SMB_DIAGNOSTICS_FOLDER = "smb_diagnostics/folder";
    public static final String SMB_DIAGNOSTICS_MODE = "smb_diagnostics/mode";
    public static final String SMB_DIAGNOSTICS_AUTH_MODE = "smb_diagnostics/auth/mode";
    public static final String SMB_DIAGNOSTICS_USERNAME = "smb_diagnostics/auth/username";
    public static final String SMB_DIAGNOSTICS_PASSWORD = "smb_diagnostics/auth/password";
    public static final String SMB_DIAGNOSTICS_DOMAIN = "smb_diagnostics/auth/domain";
    public static final String SMB_DIAGNOSTICS_LAST_STATUS = "smb_diagnostics/last/status";
    public static final String SMB_DIAGNOSTICS_LAST_FILE = "smb_diagnostics/last/file";
    public static final String SMB_DIAGNOSTICS_LAST_SHA256 = "smb_diagnostics/last/sha256";
    public static final String SMB_DIAGNOSTICS_LAST_BYTES = "smb_diagnostics/last/bytes";
    public static final String SMB_DIAGNOSTICS_LAST_TIME = "smb_diagnostics/last/time";

    public static final String DIAGNOSTICS_MODE_OFF = "off";
    public static final String DIAGNOSTICS_MODE_ON_REQUEST = "on_request";
    public static final String DIAGNOSTICS_MODE_ALWAYS = "always";
    public static final String SMB_AUTH_ANONYMOUS = "anonymous";
    public static final String SMB_AUTH_CREDENTIALS = "credentials";

    public static boolean isSmbStreamingMode(String mode)
    {
        return STREAMING_MODE_SMB_DIRECT.equalsIgnoreCase(mode)
                || STREAMING_MODE_SMB_AUTO.equalsIgnoreCase(mode);
    }

    public static final String FIXED_ENCODING_PREFERENCE = "fixed_encoding/preference";
    public static final String FIXED_ENCODING_PREFERENCE_DEFAULT = "needed";

    public static final String FIXED_ENCODING_FORMAT = "fixed_encoding/format";
    public static final String FIXED_ENCODING_FORMAT_DEFAULT = "mpegts";

    public static final String FIXED_ENCODING_AUDIO_CODEC = "fixed_encoding/audio_codec";
    public static final String FIXED_ENCODING_AUDIO_CODEC_DEFAULT = "aac";

    public static final String FIXED_ENCODING_AUDIO_CHANNELS = "fixed_encoding/audio_channels";
    public static final String FIXED_ENCODING_AUDIO_CHANNELS_DEFAULT = "";

    public static final String FIXED_ENCODING_VIDEO_BITRATE_KBPS = "fixed_encoding/video_bitrate_kbps";
    public static final int FIXED_ENCODING_VIDEO_BITRATE_KBPS_DEFAULT = 4000;

    public static final String FIXED_ENCODING_AUDIO_BITRATE_KBPS = "fixed_encoding/audio_bitrate_kbps";
    public static final int FIXED_ENCODING_AUDIO_BITRATE_KBPS_DEFAULT = 128;

    public static final String FIXED_ENCODING_FPS = "fixed_encoding/video_fps";
    public static final String FIXED_ENCODING_FPS_DEFAULT = "SOURCE";

    public static final String FIXED_ENCODING_KEY_FRAME_INTERVAL = "fixed_encoding/key_frame_interval";
    public static final int FIXED_ENCODING_KEY_FRAME_INTERVAL_DEFAULT = 10;

    public static final String FIXED_ENCODING_USE_B_FRAMES = "fixed_encoding/use_b_frames";
    public static final boolean FIXED_ENCODING_USE_B_FRAMES_DEFAULT = true;

    public static final String FIXED_ENCODING_VIDEO_RESOLUTION = "fixed_encoding/video_resolution";
    public static final String FIXED_ENCODING_VIDEO_RESOLUTION_DEFAULT = "SOURCE";

    public static final String FIXED_REMUXING_PREFERENCE = "fixed_remuxing/preference";
    public static final String FIXED_REMUXING_PREFERENCE_DEFAULT = "needed";

    public static final String FIXED_REMUXING_FORMAT = "fixed_remuxing/format";
    public static final String FIXED_REMUXING_FORMAT_DEFAULT = "matroska";

    public static final String CONTAINER_SUPPORT_DEFAULT = "automatic";
    public static final String VIDEO_CODEC_SUPPORT_DEFAULT = "automatic";
    public static final String AUDIO_CODEC_SUPPORT_DEFAULT = "automatic";
    //</editor-fold>

    /**
     * AndroidX {@code ListPreference} persists values as strings. Older Vibe
     * builds and the debug commissioning API stored the two numeric fixed-
     * transcoding list values as integers, which makes AndroidX throw a
     * {@link ClassCastException} before the settings screen can render.
     *
     * Normalize every value consumed by that screen before preference
     * inflation. Numeric bitrate values retain their exact value; an invalid
     * type for any other list falls back only that key to its documented
     * default. Existing strings and unrelated settings are untouched.
     */
    public static void migrateFixedTranscodingListPreferenceTypes(SharedPreferences preferences)
    {
        if (preferences == null)
            return;

        String[] keys = new String[] {
                FIXED_ENCODING_PREFERENCE,
                FIXED_ENCODING_FORMAT,
                FIXED_ENCODING_VIDEO_BITRATE_KBPS,
                FIXED_ENCODING_FPS,
                FIXED_ENCODING_VIDEO_RESOLUTION,
                FIXED_ENCODING_AUDIO_CODEC,
                FIXED_ENCODING_AUDIO_BITRATE_KBPS,
                FIXED_ENCODING_AUDIO_CHANNELS
        };
        String[] defaults = new String[] {
                FIXED_ENCODING_PREFERENCE_DEFAULT,
                FIXED_ENCODING_FORMAT_DEFAULT,
                String.valueOf(FIXED_ENCODING_VIDEO_BITRATE_KBPS_DEFAULT),
                FIXED_ENCODING_FPS_DEFAULT,
                FIXED_ENCODING_VIDEO_RESOLUTION_DEFAULT,
                FIXED_ENCODING_AUDIO_CODEC_DEFAULT,
                String.valueOf(FIXED_ENCODING_AUDIO_BITRATE_KBPS_DEFAULT),
                FIXED_ENCODING_AUDIO_CHANNELS_DEFAULT
        };
        Map<String, ?> values = preferences.getAll();
        SharedPreferences.Editor editor = null;
        for (int i = 0; i < keys.length; i++)
        {
            Object value = values.get(keys[i]);
            if (value == null || value instanceof String)
                continue;

            String normalized = defaults[i];
            if ((FIXED_ENCODING_VIDEO_BITRATE_KBPS.equals(keys[i])
                    || FIXED_ENCODING_AUDIO_BITRATE_KBPS.equals(keys[i]))
                    && value instanceof Number)
                normalized = String.valueOf(((Number) value).intValue());

            if (editor == null)
                editor = preferences.edit();
            editor.putString(keys[i], normalized);
        }
        if (editor != null)
            editor.commit();
    }

    private final SharedPreferences prefs;

    public AndroidPrefStore(SharedPreferences prefs)
    {
        this.prefs = prefs;
        migrateMenuDefaults(prefs);
        migrateTransportSelection(prefs);
    }

    public static void migrateMenuDefaults(SharedPreferences saved) {
        String marker="settings/menu_defaults_revision";
        Map<String,?> existing=saved.getAll();
        if(existing.containsKey(marker)&&existing.containsKey(PrefStore.Keys.use_opengl_ui)
                &&existing.containsKey(PrefStore.Keys.unified_graphics_surfaces))return;
        SharedPreferences.Editor edit=saved.edit();
        // Preserve every explicit saved choice. Missing keys, including on an
        // upgrade, use the user-approved current defaults.
        if(!existing.containsKey(PrefStore.Keys.use_opengl_ui))edit.putBoolean(PrefStore.Keys.use_opengl_ui,true);
        if(!existing.containsKey(PrefStore.Keys.unified_graphics_surfaces))edit.putBoolean(PrefStore.Keys.unified_graphics_surfaces,true);
        edit.putInt(marker,1).apply();
    }

    public static void migrateTransportSelection(SharedPreferences saved) {
        // The removed list entry becomes Fixed plus its existing adjustment
        // flags. Never overwrite Push (dynamic), processing, bounds or secrets.
        if ("fixed_adjusted".equals(saved.getString(STREAMING_MODE, STREAMING_MODE_DEFAULT)))
            saved.edit().putString(STREAMING_MODE, "fixed")
                    .putBoolean(PrefStore.Keys.mim_direct_adaptive_quality, true).apply();
    }

    public static String adjustmentMethod(SharedPreferences saved) {
        return FixedAdjustmentPolicy.selection(saved.getBoolean(PrefStore.Keys.mim_direct_adaptive_quality, false),
                saved.getBoolean(PrefStore.Keys.mim_direct_runtime_rate, false));
    }

    public static void setAdjustmentMethod(SharedPreferences saved, String method) {
        if (!FixedAdjustmentPolicy.valid(method)) throw new IllegalArgumentException("Unknown adjustment method");
        saved.edit().putBoolean(PrefStore.Keys.mim_direct_adaptive_quality, FixedAdjustmentPolicy.adaptive(method))
                .putBoolean(PrefStore.Keys.mim_direct_runtime_rate, FixedAdjustmentPolicy.inPlace(method)).apply();
    }

    //<editor-fold name="Preference Getter/Setter Methods">

    @Override
    public String getString(String key)
    {
        return getString(key, null);
    }

    @Override
    public String getString(String key, String defValue)
    {
        return prefs.getString(key, defValue);
    }

    @Override
    public void setString(String key, String value)
    {
        prefs.edit().putString(key, value).apply();
    }

    @Override
    public long getLong(String key)
    {
        return getLong(key, 0);
    }

    @Override
    public long getLong(String key, long defValue)
    {
        try
        {
            return Long.parseLong(prefs.getString(key, String.valueOf(defValue)));
        }
        catch (ClassCastException cce)
        {
            this.setLong(key, defValue);
            return defValue;
        }


    }

    @Override
    public void setLong(String key, long value)
    {
        prefs.edit().putLong(key, value).apply();
    }

    @Override
    public int getInt(String key)
    {
        return getInt(key, 0);
    }

    @Override
    public int getInt(String key, int defValue)
    {
        Object value = prefs.getAll().get(key);
        if (value == null)
            return defValue;
        if (value instanceof Number)
            return ((Number) value).intValue();
        try
        {
            return Integer.parseInt(String.valueOf(value));
        }
        catch (NumberFormatException nfe)
        {
            return defValue;
        }
    }

    @Override
    public void setInt(String key, int value)
    {
        prefs.edit().putInt(key, value).apply();
    }

    @Override
    public double getDouble(String key)
    {
        return getDouble(key, 0);
    }

    @Override
    public double getDouble(String key, double defValue)
    {
        try
        {
            return Double.parseDouble(prefs.getString(key, defValue + ""));
        }
        catch (ClassCastException cce)
        {
            this.setDouble(key, defValue);
            return defValue;
        }
    }

    @Override
    public void setDouble(String key, double value)
    {
        prefs.edit().putFloat(key, (float) value).commit();
    }

    @Override
    public boolean getBoolean(String key)
    {
        return getBoolean(key, false);
    }

    @Override
    public boolean getBoolean(String key, boolean defValue)
    {
        try
        {
            return prefs.getBoolean(key, defValue);
        }
        catch (ClassCastException cce)
        {
            this.setBoolean(key, defValue);
            return defValue;
        }
    }

    @Override
    public void setBoolean(String key, boolean value)
    {
        prefs.edit().putBoolean(key, value).commit();
    }

    @Override
    public Set<Object> keys()
    {
        return new TreeSet<Object>(prefs.getAll().keySet());
    }

    @Override
    public void remove(String key)
    {
        prefs.edit().remove(key).commit();
    }

    @Override
    public boolean contains(String key)
    {
        return prefs.contains(key);
    }

    @Override
    public boolean canSet(String key)
    {
        return true;
    }

    //</editor-fold>

    //<editor-fold name="Fixed Encoding Prefs/Settings">

    @Override
    public String getStreamingMode()
    {
        String selected=prefs.getString(AndroidPrefStore.STREAMING_MODE, AndroidPrefStore.STREAMING_MODE_DEFAULT);
        // UI-only distinction: stock protocol must still receive ordinary Fixed.
        return "fixed_adjusted".equals(selected)?"fixed":selected;
    }

    @Override
    public String getFixedEncodingPreference()
    {
        if (opensagetv.vibe.miniclient.StreamingModePolicy.isTranscodedPush(getStreamingMode())) return "always";
        return prefs.getString(AndroidPrefStore.FIXED_ENCODING_PREFERENCE, AndroidPrefStore.FIXED_ENCODING_PREFERENCE_DEFAULT);
    }

    @Override
    public String getFixedEncodingContainerFormat()
    {
        if (opensagetv.vibe.miniclient.StreamingModePolicy.isTranscodedPush(getStreamingMode())) return "mpegts";
        return this.getString(AndroidPrefStore.FIXED_ENCODING_FORMAT, AndroidPrefStore.FIXED_ENCODING_FORMAT_DEFAULT);
    }

    @Override
    public int getFixedEncodingVideoBitrateKBPS()
    {
        return this.getInt(AndroidPrefStore.FIXED_ENCODING_VIDEO_BITRATE_KBPS, AndroidPrefStore.FIXED_ENCODING_VIDEO_BITRATE_KBPS_DEFAULT);
    }

    @Override
    public String getFixedEncodingAudioCodec()
    {
        return this.getString(AndroidPrefStore.FIXED_ENCODING_AUDIO_CODEC, AndroidPrefStore.FIXED_ENCODING_AUDIO_CODEC_DEFAULT);
    }

    @Override
    public String getFixedEncodingAudioChannels()
    {
        return this.getString(AndroidPrefStore.FIXED_ENCODING_AUDIO_CHANNELS, AndroidPrefStore.FIXED_ENCODING_AUDIO_CHANNELS_DEFAULT);
    }


    @Override
    public int getFixedEncodingAudioBitrateKBPS()
    {
        return this.getInt(AndroidPrefStore.FIXED_ENCODING_AUDIO_BITRATE_KBPS, AndroidPrefStore.FIXED_ENCODING_AUDIO_BITRATE_KBPS_DEFAULT);
    }

    @Override
    public String getFixedEncodingFPS()
    {
        return this.getString(AndroidPrefStore.FIXED_ENCODING_FPS, AndroidPrefStore.FIXED_ENCODING_FPS_DEFAULT);
    }

    @Override
    public int getFixedEncodingKeyFrameInterval()
    {
        return this.getInt(AndroidPrefStore.FIXED_ENCODING_KEY_FRAME_INTERVAL, AndroidPrefStore.FIXED_ENCODING_KEY_FRAME_INTERVAL_DEFAULT);
    }

    @Override
    public boolean getFixedEncodingUseBFrames()
    {
        return this.getBoolean(AndroidPrefStore.FIXED_ENCODING_USE_B_FRAMES, AndroidPrefStore.FIXED_ENCODING_USE_B_FRAMES_DEFAULT);
    }

    @Override
    public String getFixedEncodingVideoResolution()
    {
        return this.getString(AndroidPrefStore.FIXED_ENCODING_VIDEO_RESOLUTION, AndroidPrefStore.FIXED_ENCODING_VIDEO_RESOLUTION_DEFAULT);
    }

    @Override
    public String getFixedRemuxingPreference()
    {
        if (opensagetv.vibe.miniclient.StreamingModePolicy.isTranscodedPush(getStreamingMode())) return "off";
        return this.getString(AndroidPrefStore.FIXED_REMUXING_PREFERENCE, AndroidPrefStore.FIXED_REMUXING_PREFERENCE_DEFAULT);
    }

    @Override
    public String getFixedRemuxingFormat()
    {
        return this.getString(AndroidPrefStore.FIXED_REMUXING_FORMAT, AndroidPrefStore.FIXED_REMUXING_FORMAT_DEFAULT);
    }

    public String getContainerSupport(String container)
    {
        return this.getString("container/" + container + "/support", AndroidPrefStore.CONTAINER_SUPPORT_DEFAULT);
    }

    public String getVideoCodecSupport(String codec)
    {
        return this.getString("codec/video/" + codec + "/support", AndroidPrefStore.VIDEO_CODEC_SUPPORT_DEFAULT);
    }

    public String getAudioCodecSupport(String codec)
    {
        return this.getString("codec/audio/" + codec + "/support", AndroidPrefStore.AUDIO_CODEC_SUPPORT_DEFAULT);
    }
    /*
    private boolean codecListCompare(String list, String compCodec)
    {
        String [] codecs = list.split(",");

        for(int i = 0; i < codecs.length; i++)
        {
            if(codecs[i].trim().equalsIgnoreCase(compCodec))
            {
                return true;
            }
        }

        return false;
    }
    */


    //</editor-fold>
}
