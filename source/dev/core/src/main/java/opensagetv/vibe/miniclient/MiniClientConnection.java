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


import opensagetv.vibe.miniclient.events.ConnectionLost;
import opensagetv.vibe.miniclient.graphics.UnifiedGraphicsCapability;
import opensagetv.vibe.miniclient.logging.ILogger;
import opensagetv.vibe.miniclient.prefs.PrefStore;
import opensagetv.vibe.miniclient.uibridge.Dimension;
import opensagetv.vibe.miniclient.uibridge.MouseEvent;
import opensagetv.vibe.miniclient.uibridge.UIRenderer;
import opensagetv.vibe.miniclient.util.Utils;


public class MiniClientConnection implements SageTVInputCallback
{
    /*
     * Test seam armed only by the debug APK's non-exported control receiver.
     * Release builds have no caller. Skipping the first connection attempt
     * here models the null result returned by a rejected type-5 handshake
     * without making stock SageTV accept and reload twice.
     */
    private final java.util.concurrent.atomic.AtomicInteger
            testGfxReconnectAttemptsToReject =
            new java.util.concurrent.atomic.AtomicInteger();

    private void armGfxReconnectRejectForTest(int count)
    {
        testGfxReconnectAttemptsToReject.set(Math.max(0, Math.min(1, count)));
    }

    static String unsupportedGetPropertyValue(String propertyName)
    {
        // Unknown capability names are normal when different server/client
        // generations meet. An empty reply means unsupported and must not
        // terminate the MiniClient connection.
        return "";
    }

    static int unsupportedSetPropertyResult(String propertyName)
    {
        // SageTV has historically treated unknown SET_PROPERTY names as
        // ignorable extensions. Acknowledge and continue instead of throwing.
        return 0;
    }


    /*Containers*/
    public static final String MPEG2_PS = "MPEG2-PS";
    public static final String MPEG1_PS = "MPEG1-PS";
    public static final String MPEG2_TS = "MPEG2-TS";
    public static final String QUICKTIME = "Quicktime";
    public static final String FLASHVIDEO = "FLASHVIDEO";
    public static final String AVI = "AVI";
    public static final String MATROSKA = "MATROSKA";
    public static final String OGG = "Ogg";
    public static final String MP3 = "MP3";
    public static final String AAC = "AAC";
    public static final String ASF = "ASF";
    public static final String FLAC = "FLAC";
    public static final String AC3 = "AC3";
    public static final String WAV = "WAV";

    public static final String DEFAULT_PULL_FORMATS = AVI + "," + FLASHVIDEO + "," + QUICKTIME + "," + OGG + "," + MP3 + "," + AAC + "," + ASF + "," + FLAC + "," + MATROSKA + "," + WAV + "," + AC3;
    public static final String DEFAULT_PUSH_FORMATS =  MPEG2_PS + "," + MPEG1_PS + "," + MPEG2_TS;

    //public static final String DEFAULT_PULL_FORMATS = "AVI,FLASHVIDEO,Quicktime,Ogg,MP3,AAC,WMV,ASF,FLAC,MATROSKA,WAV,AC3";
    //public static final String DEFAULT_PUSH_FORMATS =  "MPEG2-PS,MPEG2-TS,MPEG1-PS";

    /*Video Codecs with Mime Types*/
    /*
    public static final String MPEG1_VIDEO = "MPEG1-VIDEO";
    public static final String MPEG1_VIDEO_MIME_TYPES = "video/mpeg";
    public static final String MPEG2_VIDEO_HL = "MPEG2-VIDEO@HL";
    public static final String MPEG2_VIDEO_HL_MIME_TYPES = "video/mpeg2";
    public static final String MPEG2_VIDEO = "MPEG2-VIDEO";
    public static final String MPEG2_VIDEO_MIME_TYPES = "video/mpeg2";
    public static final String H263_VIDEO = "H.263";
    public static final String H263_VIDEO_MIME_TYPES = "video/3gpp";
    public static final String MPEG4_VIDEO = "MPEG4-VIDEO";
    public static final String MPEG4_VIDEO_MIME_TYPES = "video/mp4v-es";
    public static final String MSMPEG4_VIDEO = "MSMPEG4-VIDEO";
    public static final String MSMPEG4_VIDEO_MIME_TYPES = "video/mp4v-es";
    public static final String H264_VIDEO = "H.264";
    public static final String H264_VIDEO_MIME_TYPES = "video/avc";
    public static final String VC1_VIDEO = "VC1";
    public static final String VC1_VIDEO_MIME_TYPES = "video/x-ms-wmv,video/wvc1";
    public static final String HEVC_VIDEO = "HEVC";
    public static final String HEVC_VIDEO_MIME_TYPES = "video/hevc";
    public static final String MJPEG_VIDEO = "MJPEG";
    public static final String MJPEG_VIDEO_MIME_TYPES = "video/mjpeg";
    public static final String VP8_VIDEO = "VP8";
    public static final String VP8_VIDEO_MIME_TYPES = "video/x-vnd.on2.vp8";
    public static final String VP9_VIDEO = "VP9";
    public static final String VP9_VIDEO_MIME_TYPES = "video/x-vnd.on2.vp9";

    // TODO: Not sure about supporting this.  Assume this is SageTV format
    public static final String MPEG4X = "MPEG4X"; // this is our private stream, format we put inside, MPEG2 PS for MPEG4/Divx, video on Windows
    */


    /*
    public static final String WMV9 = "WMV9";
    public static final String WMV8 = "WMV8";
    public static final String WMV7 = "WMV7";
    */


    /* Full list of possible video codecs that the client potentially knows about.  Additional support checks happen later */
    /*
    public static final String DEFAULT_VIDEO_CODECS = MPEG2_VIDEO + ',' + MPEG1_VIDEO + ',' + MPEG4_VIDEO + "," + MSMPEG4_VIDEO + "," + H263_VIDEO + "," + H264_VIDEO + "," + HEVC_VIDEO + "," + VP8_VIDEO + "," + VP9_VIDEO;
    */

    /*
    public static final String MPEG1_AUDIO = "MPEG1";
    public static final String MPEG1_AUDIO_MIME_TYPES = "";
    public static final String MPG1L2_AUDIO = "MP2,MPG1L2";
    public static final String MPG1L2_AUDIO_MIME_TYPES = "audio/mpeg-L2";
    //public static final String MP2_AUDIO = "MP2";
    //public static final String MP2_AUDIO_MIME_TYPES = "audio/mpeg-L2";
    public static final String MPG1L3_AUDIO = "MP3,MPG1L3";
    public static final String MPG1L3_AUDIO_MIME_TYPES = "audio/mpeg";
    //public static final String MP3_AUDIO = "MP3";
    //public static final String MP3_AUDIO_MIME_TYPES = "audio/mpeg";
    public static final String WMA_AUDIO = "WMA,WMA7,WMA8,WMAPRO,WMA9Lossless";
    public static final String WMA_AUDIO_MIME_TYPES = "audio/x-ms-wma";
    //public static final String WMA7_AUDIO = "WMA7";
    //public static final String WMA7_AUDIO_MIME_TYPES = "audio/x-ms-wma";
    //public static final String WMA8_AUDIO = "WMA8";
    //public static final String WMA8_AUDIO_MIME_TYPES = "audio/x-ms-wma";
    //public static final String WMAPRO_AUDIO = "WMAPRO";
    //public static final String WMAPRO_AUDIO_MIME_TYPE = "audio/x-ms-wma";
    //public static final String WMA9LOSSLESS_AUDIO = "WMA9Lossless";
    //public static final String WMA9LOSSLESS_AUDIO_MIME_TYPE = "audio/x-ms-wma";
    public static final String VORBIS_AUDIO = "Vorbis";
    public static final String VORBIS_AUDIO_MIME_TYPES = "audio/vorbis";
    public static final String AAC_AUDIO = "AAC,AAC-HE";
    public static final String AAC_AUDIO_MIME_TYPES = "audio/mp4a-latm";
    //public static final String AACHE_AUDIO = "AAC-HE";
    //public static final String AACHE_AUDIO_MIME_TYPES = "audio/mp4a-latm";
    public static final String FLAC_AUDIO = "FLAC";
    public static final String FLAC_AUDIO_MIME_TYPES = "";
    public static final String ALAC_AUDIO = "ALAC";
    public static final String ALAC_AUDIO_MIME_TYPES = "";
    public static final String PCM_AUDIO = "PCM,PCM_S16LE";
    public static final String PCM_AUDIO_MIME_TYPES = "audio/raw";
    //public static final String PCMS16LE_AUDIO = "PCM_S16LE";
    //public static final String PCMS16LE_AUDIO_MIME_TYPES = "audio/raw";
    public static final String DTS_AUDIO = "DTS,DCA";
    public static final String DTS_AUDIO_MIME_TYPES = "";
    //public static final String DCA_AUDIO = "DCA";
    //public static final String DCA_AUDIO_MIME_TYPES = "";
    public static final String DTSHD_AUDIO = "DTS-HD";
    public static final String DTSHD_AUDIO_MIME_TYPES = "";
    public static final String DTSMA_AUDIO = "DTS-MA";
    public static final String DTSMA_AUDIO_MIME_TYPES = "";
    public static final String AC3_AUDIO = "AC3";
    public static final String AC3_AUDIO_MIME_TYPES = "";
    public static final String AC4_AUDIO = "AC4";
    public static final String AC4_AUDIO_MIME_TYPES = "";
    public static final String EAC3_AUDIO = "EAC3,EC-3";
    public static final String EAC3_AUDIO_MIME_TYPES = "";
    //public static final String EC3_AUDIO = "EC-3";
    //public static final String EC3_AUDIO_MIME_TYPES = "";
    public static final String DOLBYTRUEHD_AUDIO = "DOLBYTRUEHD";
    public static final String DOLBYTRUEHD_AUDIO_MIME_TYPES = "";
    public static final String OPUS_AUDIO = "OPUS";
    public static final String OPUS_AUDIO_MIME_TYPES = "";

    public static final String DEFAULT_AUDIO_CODECS = MPG1L2_AUDIO + "," + MPG1L3_AUDIO + "," + AC3_AUDIO + "," + AC4_AUDIO
            + "," + AAC_AUDIO  + "," + WMA_AUDIO + "," + FLAC_AUDIO + "," + VORBIS_AUDIO + "," + PCM_AUDIO + "," + OPUS_AUDIO
            + "," + DTS_AUDIO  + "," + DTSHD_AUDIO + "," + DTSMA_AUDIO + "," + EAC3_AUDIO  + "," + DOLBYTRUEHD_AUDIO;
    */

    public static final String SMIL = "SMIL"; // for SMIL-XML files which represent sequences of content
    public static final String VP6F = "VP6F";
    public static final String JPEG = "JPEG";
    public static final String GIF = "GIF";
    public static final String PNG = "PNG";
    public static final String BMP = "BMP";


    public static final int DRAWING_CMD_TYPE = 16;
    public static final int GET_PROPERTY_CMD_TYPE = 0;
    public static final int SET_PROPERTY_CMD_TYPE = 1;
    public static final int FS_CMD_TYPE = 2;
    public static final int IR_EVENT_REPLY_TYPE = 128;
    public static final int KB_EVENT_REPLY_TYPE = 129;
    public static final int MPRESS_EVENT_REPLY_TYPE = 130;
    public static final int MRELEASE_EVENT_REPLY_TYPE = 131;
    public static final int MCLICK_EVENT_REPLY_TYPE = 132;
    public static final int MMOVE_EVENT_REPLY_TYPE = 133;
    public static final int MDRAG_EVENT_REPLY_TYPE = 134;
    public static final int MWHEEL_EVENT_REPLY_TYPE = 135;
    public static final int SAGECOMMAND_EVENT_REPLY_TYPE = 136;
    public static final int UI_RESIZE_EVENT_REPLY_TYPE = 192;
    public static final int UI_REPAINT_EVENT_REPLY_TYPE = 193;
    public static final int MEDIA_PLAYER_UPDATE_EVENT_REPLY_TYPE = 201;
    public static final int REMOTE_FS_HOTPLUG_INSERT_EVENT_REPLY_TYPE = 202;
    public static final int REMOTE_FS_HOTPLUG_REMOVE_EVENT_REPLY_TYPE = 203;
    public static final int OUTPUT_MODES_CHANGED_REPLY_TYPE = 224;
    public static final int SUBTITLE_UPDATE_REPLY_TYPE = 225;
    public static final int IMAGE_UNLOAD_REPLY_TYPE = 226;
    public static final int OFFLINE_CACHE_CHANGE_REPLY_TYPE = 227;
    private volatile String vibeCurrentChannel = "";
    private volatile long vibeChannelAckSequence;
    // Tells the GFX channel to force the media channel to reconnect
    public static final int GFXCMD_MEDIA_RECONNECT = 131;
    public static final int FS_RV_SUCCESS = 0;
    public static final int FS_RV_PATH_EXISTS = 1;
    public static final int FS_RV_NO_PERMISSIONS = 2;
    public static final int FS_RV_PATH_DOES_NOT_EXIST = 3;
    public static final int FS_RV_NO_SPACE_ON_DISK = 4;
    public static final int FS_RV_ERROR_UNKNOWN = 5;
    public static final int FSCMD_CREATE_DIRECTORY = 64;
    public static final int FS_PATH_HIDDEN = 0x01;
    public static final int FS_PATH_DIRECTORY = 0x02;
    public static final int FS_PATH_FILE = 0x04;
    public static final int FSCMD_GET_PATH_ATTRIBUTES = 65;
    public static final int FSCMD_GET_FILE_SIZE = 66;
    public static final int FSCMD_GET_PATH_MODIFIED_TIME = 67;
    // pathlen, path
    public static final int FSCMD_DIR_LIST = 68;
    public static final int FSCMD_LIST_ROOTS = 69;
    public static final int FSCMD_DOWNLOAD_FILE = 70;
    public static final int FSCMD_UPLOAD_FILE = 71;
    // pathlen, path
    public static final int FSCMD_DELETE_FILE = 72;

    public ILogger log;
    // private static final int PUSH_BUFFER_LIMIT = 32 * 1024;
    // pathlen, path
    // 64-bit return value
    public static boolean detailedBufferStats = false;
    // pathlen, path
    // 64-bit return value
    public static String CONNECT_FAILURE_GENERAL_INTERNET = "The SageTV Placeshifter is having trouble connecting to the Internet. "
            + "Please make sure your Internet connection is established and properly configured. "
            + "If you have firewall software enabled (like ZoneAlarm or the Windows Firewall) be sure that the SageTV Placeshifter is allowed to have outgoing network access.";
    // pathlen, path
    // 16-bit numEntries, *(16-bit pathlen, path)
    public static String CONNECT_FAILURE_LOCATOR_SERVER = "The SageTV Placeshifter is unable to connect to the SageTV Locator server. "
            + "The SageTV Locator server may be temporarily down, or connection to it may be blocked by a firewall. "
            + "If you have firewall software enabled (like ZoneAlarm or the Windows Firewall) be sure that the SageTV Placeshifter is allowed to have outgoing network access on port 8018. "
            + "If you're on a network that has a firewall, please contact your network administrator and ask them if they can open the outbound port 8018 for you.";
    // pathlen, path
    // 16-bit numEntries, *(16-bit pathlen, path)
    public static String CONNECT_FAILURE_LOCATOR_REGISTRATION = "The SageTV Placeshifter is unable to connect to the specified SageTV Media Center Server because it is not registered with the SageTV Locator service. "
            + "You may have entered your Locator ID incorrectly. If your Locator ID is correct, please make sure that the Placeshifter is configured on your SageTV Media Center, and that there's no outbound firewall restrictions on port 8018. "
            + "This can be done by going through the Configuration Wizard and testing the Placeshifter connection.";
    // secureID[4], offset[8], size[8], pathlen, path
    public static String CONNECT_FAILURE_SEVER_SIDE = "The SageTV Placeshifter is unable to connect to the specified SageTV Media Center Server. "
            + "Please make sure that the Placeshifter is configured on your SageTV Media Center and that port forwarding is properly configured for your network. "
            + "This can be done by going through the Configuration Wizard on the SageTV Media Center and testing the Placeshifter connection.";
    public static String CONNECT_FAILURE_CLIENT_SIDE = "The SageTV Placeshifter is unable to connect to the specified SageTV Media Center Server. "
            + "Check to make sure you don't have any local firewall software running that may be blocking the connection. "
            + "The connection may also be blocked by a firewall on your network. If you're being blocked by a network firewall, "
            + "you should try reconfiguring the Placeshifter on the SageTV Server to use a common external port such as 80 or 443. "
            + "This can be done in the Configuration Wizard on the SageTV Media Center.";
    // pathlen, path
    public static int HIGH_SECURITY_FS = 3;
    public static int MED_SECURITY_FS = 2;
    public static int LOW_SECURITY_FS = 1;

    private final MiniClient client;
    private UIRenderer<?> uiRenderer;
    private MediaCmd myMedia;

    private String myID;
    private java.io.DataInputStream gfxIs;

    // This is the secret symmetric key encrypted with the public key
    private byte[] encryptedSecretKeyBytes;
    private java.security.PublicKey serverPublicKey;
    private javax.crypto.Cipher evtEncryptCipher;
    private java.security.Key mySecretKey;
    private boolean encryptEvents;
    private java.io.DataOutputStream eventChannel;
    private int replyCount;
    private GFXCMD2 myGfx;
    private ConnectionEventRouter eventRouterThread;
    private volatile boolean alive;
    private String currentCrypto = null;
    private boolean fontServer;
    private java.util.Timer uiTimer;
    private java.io.File tempfile;
    private java.io.File tempfile2; // TODO: add function to get name for
    // mplayer
    private java.nio.ByteBuffer mappedVideo;
    private int serverfd = -1;
    private int socketfd = -1;
    private String mappedfname;
    private int videowidth = 0;
    private int videoheight = 0;
    private int videoformat = 0;
    private int videoframetype = 0;
    private int fsSecurity;
    private boolean subSupport = false;
    private volatile long subtitleCallbackEventCount;
    private volatile long subtitleCallbackByteCount;
    // We need this for being able to store the auth block in the properties
    // file correctly
    private ServerInfo msi;
    private boolean zipMode;
    private java.util.Map lruImageMap = new java.util.HashMap();
    private boolean usesAdvancedImageCaching;
    private final ConnectionReconnectState reconnectState = new ConnectionReconnectState();
    private final ConnectionLifecycleDiagnostics.Trace connectionDiagnostics;
    private final ConnectionWorkerOwner connectionWorkers = new ConnectionWorkerOwner();
    private final ConnectionProtocolStreams protocolStreams = new ConnectionProtocolStreams();
    private final ConnectionFileTransferOwner fileTransfers;

    private MenuHint menuHint = new MenuHint();
    private ConnectionCapabilityProfile capabilityProfile;

    public MiniClientConnection(MiniClient client, String myID, ServerInfo msi, ILogger log)
    {
        this.log = log;
        this.client = client;
        fileTransfers = new ConnectionFileTransferOwner(log);
        currentCrypto = client.getCryptoFormats();

        uiRenderer = client.getUIRenderer();
        if (uiRenderer == null)
        {
            throw new RuntimeException("client.setUIRenderer() needs to be set before creating the connection");
        }

        if (msi.port <= 0)
        {
            msi.port = 31099;
        }

        if (!Utils.isEmpty(msi.address))
        {
            if (msi.address.indexOf(":") != -1)
            {
                msi.address = msi.address.substring(0, msi.address.indexOf(":"));
                msi.port = 31099;
                try
                {
                    msi.port = Integer.parseInt(msi.address.substring(msi.address.indexOf(":") + 1));
                }
                catch (NumberFormatException e) { }
            }
        }

        this.myID = myID;

        if (msi.macAddress!=null && !msi.macAddress.trim().isEmpty()) {
            log.logInfo("Overriding CLIENT ID with Connection Specific ID: Old ID: " + myID + " New ID: " + msi.macAddress);
            this.myID = msi.macAddress;
        }

        this.msi = msi;
        connectionDiagnostics = ConnectionLifecycleDiagnostics.begin(msi.address);
        usesAdvancedImageCaching = false;
    }

    /** Returns the effective client ID used by this live SageTV connection. */
    public String getClientID() {
        return myID;
    }

    public MenuHint getMenuHint() {
        return menuHint;
    }

    // Needed for local video images...
    private static int getInt(byte[] buf, int offset)
    {
        int value = (buf[offset] & 0xFF) << 24;
        value |= (buf[offset + 1] & 0xFF) << 16;
        value |= (buf[offset + 2] & 0xFF) << 8;
        value |= (buf[offset + 3] & 0xFF) << 0;
        return value;
    }

    private static void putInt(byte[] buf, int offset, int value)
    {
        buf[offset] = (byte) ((value >> 24) & 0xFF);
        buf[offset + 1] = (byte) ((value >> 16) & 0xFF);
        buf[offset + 2] = (byte) ((value >> 8) & 0xFF);
        buf[offset + 3] = (byte) ((value >> 0) & 0xFF);
    }

    private static void putString(byte[] buf, int offset, String str)
    {
        try
        {
            byte[] b = str.getBytes("ISO8859_1");
            System.arraycopy(b, 0, buf, offset, str.length());
        }
        catch (Exception e)
        {
            e.printStackTrace();
        }
    }

    private static String getCmdString(byte[] data, int offset) {
        int length = ((data[offset] & 0xFF) << 8) | (data[offset + 1] & 0xFF);
        try {
            return new String(data, offset + 2, length, "UTF-8");
        } catch (java.io.UnsupportedEncodingException uee) {
            return new String(data, offset + 2, length);
        }
    }

    private static long getCmdLong(byte[] data, int offset) {
        long rv = 0;
        for (int i = 0; i < 8; i++)
            rv = (rv << 8) | ((long) (data[offset + i] & 0xFF));
        return rv;
    }

    private java.net.Socket EstablishServerConnection(int connType) throws java.io.IOException {
        int flag = 1;
        java.net.Socket sake = null;
        java.io.InputStream inStream = null;
        java.io.OutputStream outStream = null;
        try {
            connectionDiagnostics.lifecycle("socket_" + connType + "_connect_started");
            log.logInfo("Establishing Server Connection " + msi + " for Connection Type: " + connType);
            sake = new java.net.Socket();
            sake.connect(new java.net.InetSocketAddress(msi.address, msi.port), 30000);
            sake.setSoTimeout(30000);
            sake.setTcpNoDelay(true);
            sake.setKeepAlive(true);
            outStream = sake.getOutputStream();
            inStream = sake.getInputStream();
            byte[] msg = new byte[7];
            msg[0] = (byte) 1;

            if (myID == null) {
                myID = client.getMACAddress();
            }

            log.logInfo("Establishing Server Connection using Client ID: " + myID);

            if (myID != null) {
                int len = Math.min((msg.length - 1) * 3, myID.length());
                for (int i = 0; i < len; i += 3) {
                    msg[1 + i / 3] = (byte) (Integer.parseInt(myID.substring(i, i + 2), 16) & 0xFF);
                }
            }
            log.logInfo("Establishing Server Connection using Client ID: " + msg);
            outStream.write(msg);
            outStream.write(connType);
            int rez = inStream.read();
            if (rez != 2) {
                log.logError("Error with reply from server: " + rez);
                inStream.close();
                outStream.close();
                sake.close();
                return null;
            }
            log.logInfo("Connection accepted by server: " + msi);
            connectionDiagnostics.lifecycle("socket_" + connType + "_accepted");
            sake.setSoTimeout(0);
            return sake;
        } catch (java.io.IOException e) {
            connectionDiagnostics.lifecycle("socket_" + connType + "_failed");
            log.logError("ERROR with socket connection", e);
            try {
                if (sake!=null)
                    sake.close();
            } catch (Exception e1) {
            }
            try {
                if (inStream!=null)
                    inStream.close();
            } catch (Exception e1) {
            }
            try {
                if(outStream!=null)
                    outStream.close();
            } catch (Exception e1) {
            }
            throw e;
        }
    }

    /**
     * A stock server can briefly reject connection type 5 while it is still
     * retiring the failed graphics socket.  Retry only this reconnect
     * handshake, with short fixed delays, rather than turning one transient
     * reply into a complete client teardown.
     */
    private java.net.Socket establishGfxReconnectSocket() throws java.io.IOException {
        final long[] delaysMs = { 0L, 150L, 350L };
        for (int attempt = 0; attempt < delaysMs.length; attempt++) {
            if (!alive)
                return null;
            if (delaysMs[attempt] > 0L) {
                log.logWarning("Graphics reconnect was not yet accepted; retrying in "
                        + delaysMs[attempt] + " ms (attempt " + (attempt + 1)
                        + " of " + delaysMs.length + ")");
                try {
                    Thread.sleep(delaysMs[attempt]);
                } catch (InterruptedException interrupted) {
                    Thread.currentThread().interrupt();
                    throw new java.io.IOException("Graphics reconnect interrupted", interrupted);
                }
            }
            if (testGfxReconnectAttemptsToReject.compareAndSet(1, 0)) {
                log.logWarning("Test seam rejected the first graphics reconnect attempt");
                connectionDiagnostics.reconnect("test_first_attempt_rejected");
                continue;
            }
            java.net.Socket socket = EstablishServerConnection(5);
            if (socket != null)
                return socket;
        }
        return null;
    }

    public void connect() throws java.io.IOException {
        connectionDiagnostics.lifecycle("connect_started");
        discoverCodecSupport();
        connectionDiagnostics.lifecycle("codec_discovery_complete");

        if (client.getCurrentConnection() != null) {
            // TODO: We should check if the connection is the same as this one, if so, then just use this connection.
            if (client.getCurrentConnection() != this) {
                log.logWarning("We already have server connection.  Shutting it down before connecting with this one.");
                client.getCurrentConnection().close();
            }
        }

        log.logInfo("Connecting to media server at" + msi);
        while (connectionWorkers.mediaSocket() == null) {
            connectionWorkers.setMediaSocket(EstablishServerConnection(1));
            if (connectionWorkers.mediaSocket() == null) {
                // System.out.println("couldn't connect to media server,
                // retrying in 1 secs.");
                // try{Thread.sleep(1000);}catch(InterruptedException e){}
                throw new java.net.ConnectException();
            }
        }
        log.logInfo("Connected to media server: " + msi);
        connectionDiagnostics.lifecycle("media_socket_ready");

        log.logInfo("Connecting to ui server at: " + msi);
        while (connectionWorkers.gfxSocket() == null) {
            connectionWorkers.setGfxSocket(EstablishServerConnection(0));
            if (connectionWorkers.gfxSocket() == null) {
                // System.out.println("couldn't connect to gfx server, retrying
                // in 5 secs.");
                // try { Thread.sleep(5000);} catch (InterruptedException e){}
                throw new java.net.ConnectException();
            }
        }
        log.logInfo("Connected to gfx server: " + msi);
        connectionDiagnostics.lifecycle("gfx_socket_ready");

        alive = true;
        connectionDiagnostics.alive(true);
        client.setCurrentConnection(this);
        connectionDiagnostics.lifecycle("connection_published");
        Thread t = new Thread("Media-" + msi.address) {
            public void run() {
                connectionDiagnostics.workerStarted("media");
                connectionWorkers.markMediaWorkerStarted();
                try {
                    MediaThread();
                } finally {
                    connectionDiagnostics.workerStopped("media");
                }
            }
        };
        connectionWorkers.retainMedia(t);
        connectionDiagnostics.lifecycle("media_worker_launch");
        t.start();
        if (!connectionWorkers.awaitMediaWorkerStarted(2000L)) {
            close();
            throw new java.io.IOException("Timed out waiting for SageTV media worker readiness");
        }
        connectionDiagnostics.lifecycle("media_before_gfx_ready");
        t = new Thread("GFX-" + msi.address) {
            public void run() {
                connectionDiagnostics.workerStarted("gfx");
                try {
                    GFXThread();
                } finally {
                    connectionDiagnostics.workerStopped("gfx");
                }
            }
        };
        connectionWorkers.retainGfx(t);
        connectionDiagnostics.lifecycle("gfx_worker_launch");
        t.start();

        String str = client.properties().getString(PrefStore.Keys.local_fs_security, "high");
        if ("low".equals(str))
            fsSecurity = LOW_SECURITY_FS;
        else if ("med".equals(str))
            fsSecurity = MED_SECURITY_FS;
        else
            fsSecurity = HIGH_SECURITY_FS;
    }

    private void discoverCodecSupport()
    {
        capabilityProfile = ConnectionCapabilityProfile.discover(client, log);
    }

    public boolean isConnected() {
        return alive;
    }

    public synchronized void close() {
        if (!connectionWorkers.beginClose())
            return;
        connectionDiagnostics.closeRequested();
        alive = false;
        connectionDiagnostics.alive(false);
        try {
            client.clearCurrentConnection(this);
        } catch (Exception e) {
        }

        if (uiTimer != null) {
            uiTimer.cancel();
            uiTimer = null;
        }

        connectionWorkers.closeGfxSocket();

        GFXCMD2 oldGfx = myGfx;
        myGfx = null;
        if (oldGfx != null)
            oldGfx.close();
        connectionWorkers.closeMediaSocket();
        fileTransfers.close();

        // Socket closure above unblocks Media/GFX readers. Only the queue-owned
        // event worker is interrupted directly; then wait on one shared,
        // bounded deadline and never join the calling worker.
        connectionWorkers.interruptEventRouter();
        connectionWorkers.awaitStopped(ConnectionWorkerOwner.DEFAULT_CLOSE_WAIT_MS);

        connectionDiagnostics.closeComplete();

    }

    private synchronized boolean installGfxReconnectSocket(java.net.Socket socket) {
        if (!alive || socket == null) {
            closeQuietly(socket);
            return false;
        }
        connectionWorkers.setGfxSocket(socket);
        return true;
    }

    private synchronized boolean installMediaReconnectSocket(java.net.Socket socket) {
        if (!alive || socket == null) {
            closeQuietly(socket);
            return false;
        }
        connectionWorkers.setMediaSocket(socket);
        return true;
    }

    private static void closeQuietly(java.net.Socket socket) {
        if (socket == null)
            return;
        try {
            socket.close();
        } catch (Exception ignored) {
        }
    }

    private void GFXThread()
    {

        myGfx = new GFXCMD2(client);

        detailedBufferStats = false;
        byte[] cmd = new byte[4];
        int command, len;
        int[] hasret = new int[1];
        int retval;
        byte[] retbuf = new byte[4];
        final GfxFrameExchange gfxFrames = new GfxFrameExchange(connectionDiagnostics);

        // Try to connect to the media server port to see if we can actually do
        // pull-mode streaming.
        boolean canDoPullStreaming = false;

        try
        {
            log.logInfo("Testing to see if server can do a pull mode streaming connection at: " + msi.address + ":7818...");
            java.net.Socket mediaTest = new java.net.Socket();
            mediaTest.connect(new java.net.InetSocketAddress(msi.address, 7818), 2000);
            mediaTest.close();
            canDoPullStreaming = true;
            log.logInfo("Server can do a pull-mode streaming connection at: " +  msi.address + ":7818");
        }
        catch (Exception e)
        {
            log.logWarning("Failed pull mode media test....only use push mode for server: " + msi.address);
        }

        try
        {
            // create the event router thread to handle routing of event on a separate thread
            eventRouterThread = new ConnectionEventRouter("EVTRouter", connectionDiagnostics,
                    new ConnectionEventRouter.DispatchState()
                    {
                        @Override
                        public boolean shouldDispatch()
                        {
                            return reconnectState.shouldDispatchEvents();
                        }
                    }, log);
            connectionWorkers.retainEventRouter(eventRouterThread);
            connectionDiagnostics.lifecycle("event_router_launch");
            eventRouterThread.start();

            ConnectionProtocolStreams.OpenStreams openedStreams =
                    protocolStreams.open(connectionWorkers.gfxSocket());
            eventChannel = openedStreams.eventOutput;
            gfxIs = openedStreams.gfxInput;
            zipMode = false;

            // Create the parallel threads so we can sync video and UI rendering
            // appropriately
            Thread gfxReadThread = new Thread("GFXRead")
            {
                public void run()
                {
                    connectionDiagnostics.workerStarted("gfx_read");
                    byte[] gfxCmds = new byte[4];
                    byte[] cmdbuffer = new byte[4096];
                    int len;
                    java.io.DataInputStream myStream = gfxIs;
                    boolean enabledzip = false;

                    while (alive)
                    {
                        gfxFrames.awaitWritable();

                        try
                        {
                            if (zipMode && !enabledzip)
                            {
                                // Recreate stream wrappers with ZLIB
                                com.jcraft.jzlib.ZInputStream zs = new com.jcraft.jzlib.ZInputStream(connectionWorkers.gfxSocket().getInputStream(),true);
                                zs.setFlushMode(com.jcraft.jzlib.JZlib.Z_SYNC_FLUSH);
                                myStream = new java.io.DataInputStream(zs);
                                enabledzip = true;
                            }

                            // System.out.println("before gfxread readfully");
                            myStream.readFully(gfxCmds);
                            len = ((gfxCmds[1] & 0xFF) << 16) | ((gfxCmds[2] & 0xFF) << 8) | (gfxCmds[3] & 0xFF);

                            if (cmdbuffer.length < len)
                            {
                                cmdbuffer = new byte[len];
                            }

                            // Read from the tcp socket
                            myStream.readFully(cmdbuffer, 0, len);
                        }
                        catch (Exception e)
                        {
                            if (reconnectState.canReconnect(alive, encryptEvents))
                            {
                                reconnectState.begin();
                                connectionDiagnostics.reconnect("started");
                                enabledzip = false;
                                log.logError("GFX channel detected a connection error and we're in a mode that allows reconnect...try to reconnect to the server now", e);
                                try
                                {
                                    myStream.close();
                                }
                                catch (Exception e1) { }

                                protocolStreams.close();

                                try
                                {
                                    connectionWorkers.gfxSocket().close();
                                }
                                catch (Exception e1) { }

                                try
                                {
                                    java.net.Socket reconnectSocket = establishGfxReconnectSocket();
                                    if (reconnectSocket == null || !installGfxReconnectSocket(reconnectSocket))
                                        throw new Exception("Failed to reconnect to server.  Unable to establish Graphics Socket.");
                                    ConnectionProtocolStreams.OpenStreams reconnectedStreams =
                                            protocolStreams.open(connectionWorkers.gfxSocket());
                                    eventChannel = reconnectedStreams.eventOutput;
                                    myStream = gfxIs = reconnectedStreams.gfxInput;

                                    if (zipMode && !enabledzip)
                                    {
                                        // Recreate stream wrappers with ZLIB
                                        com.jcraft.jzlib.ZInputStream zs = new com.jcraft.jzlib.ZInputStream(connectionWorkers.gfxSocket().getInputStream(), true);
                                        zs.setFlushMode(com.jcraft.jzlib.JZlib.Z_SYNC_FLUSH);
                                        myStream = new java.io.DataInputStream(zs);
                                        enabledzip = true;
                                    }
                                    log.logInfo("Done doing server reconnect...continue on our merry way!");
                                    connectionDiagnostics.reconnect("succeeded");
                                }
                                catch (Exception e1)
                                {
                                    log.logError("Failure in reconnecting to server...abort the client", e1);
                                    reconnectState.finish();
                                    connectionDiagnostics.reconnect("failed");

                                    if (!alive)
                                        return;

                                    if (client!=null)
                                    {
                                        client.eventbus().post(new ConnectionLost(reconnectState.isReconnecting()));
                                    }
                                    gfxFrames.publishFailure(e);
                                    connectionDiagnostics.workerStopped("gfx_read");
                                    return;
                                }
                                reconnectState.finish();
                                // A read failure may leave gfxCmds and cmdbuffer partly filled
                                // with the old socket's frame. The new socket starts a new
                                // command stream; never dispatch that interrupted command to
                                // the renderer after reconnecting.
                                continue;
                            }
                            else
                            {
                                gfxFrames.publishFailure(e);
                                connectionDiagnostics.workerStopped("gfx_read");
                                return;
                            }
                        }
                        gfxFrames.publish(gfxCmds, cmdbuffer, gfxCmds[0] & 0xFF);
                    }
                    connectionDiagnostics.workerStopped("gfx_read");
                }
            };
            connectionWorkers.retainGfxRead(gfxReadThread);
            gfxReadThread.setDaemon(true);
            gfxReadThread.start();

            while (alive)
            {
                byte[] cmdbuffer;

                GfxFrameExchange.Frame frame = gfxFrames.awaitFrame();
                if (frame.failure != null)
                    throw frame.failure;
                cmd = frame.header;
                cmdbuffer = frame.body;

                command = (cmd[0] & 0xFF);
                len = ((cmd[1] & 0xFF) << 16) | ((cmd[2] & 0xFF) << 8) | (cmd[3] & 0xFF);
                connectionDiagnostics.gfxDispatch(command);

                if ((command & 0x80) != 0) // Local video update command
                {
                    byte[] data = cmdbuffer;
                    switch (cmd[0] & 0xFF)
                    {
                        case 0x80: // New video
                            log.logDebug("NOT IMPLEMENTED(0x80): Video cmd: " + (cmd[0] & 0xFF));
                            videowidth = getInt(data, 0);
                            videoheight = getInt(data, 4);
                            videoformat = getInt(data, 8);
                            myGfx.createVideo(videowidth, videoheight, videoformat);
                            putInt(data, 0, mappedfname.length());
                            putString(data, 4, mappedfname);
                            putInt(data, 4 + mappedfname.length() + 0, 0); // offsetY
                            putInt(data, 4 + mappedfname.length() + 4, videowidth); // pitchY
                            putInt(data, 4 + mappedfname.length() + 8, videowidth * videoheight); // offsetU
                            putInt(data, 4 + mappedfname.length() + 12, videowidth / 2); // pitchU
                            putInt(data, 4 + mappedfname.length() + 16, videowidth * videoheight + videowidth * videoheight / 4); // offsetV
                            putInt(data, 4 + mappedfname.length() + 20, videowidth / 2); // pitchV
                            break;
                        case 0x81: // New frame
                            log.logDebug("NOT IMPLEMENTED(0x81): New Frame command");
                            videoframetype = getInt(data, 0);
                            myGfx.updateVideo(videoframetype, mappedVideo);
                            putInt(data, 0, 0); // offsetY
                            putInt(data, 4, videowidth); // pitchY
                            putInt(data, 8, videowidth * videoheight); // offsetU
                            putInt(data, 12, videowidth / 2); // pitchU
                            putInt(data, 16, videowidth * videoheight + videowidth * videoheight / 4); // offsetV
                            putInt(data, 20, videowidth / 2); // pitchV
                            break;
                    }

                }
                if (command == DRAWING_CMD_TYPE) // GFX cmd
                {
                    // We need to let the opengl rendering thread do that...
                    command = (cmdbuffer[0] & 0xFF);

                    if (command == GFXCMD_MEDIA_RECONNECT)
                    {
                        // Just tell the MediaThread to kill its current
                        // connection and reconnect
                        try
                        {
                            connectionWorkers.mediaSocket().close();
                        }
                        catch (Exception e) { }
                    }
                    else
                    {
                        if (command == GFXCMD2.GFXCMD_STARTFRAME)
                        {
                            if (reconnectState.markFirstFrameStarted())
                                connectionDiagnostics.lifecycle("first_frame_started");
                        }
                        retval = myGfx.ExecuteGFXCommand(command, len, cmdbuffer, hasret);

                        if (hasret[0] != 0)
                        {
                            retbuf[0] = (byte) ((retval >> 24) & 0xFF);
                            retbuf[1] = (byte) ((retval >> 16) & 0xFF);
                            retbuf[2] = (byte) ((retval >> 8) & 0xFF);
                            retbuf[3] = (byte) ((retval >> 0) & 0xFF);

                            try
                            {
                                synchronized (eventChannel)
                                {
                                    eventChannel.write(DRAWING_CMD_TYPE); // GFX
                                    // reply
                                    eventChannel.writeShort(0);
                                    eventChannel.write(4);// 3 byte length of 4
                                    eventChannel.writeInt(0); // timestamp
                                    eventChannel.writeInt(replyCount++);
                                    eventChannel.writeInt(0); // pad
                                    if (encryptEvents && evtEncryptCipher != null)
                                    {
                                        eventChannel.write(evtEncryptCipher.doFinal(retbuf, 0, 4));
                                    }
                                    else
                                    {
                                        eventChannel.write(retbuf, 0, 4);
                                    }
                                    eventChannel.flush();
                                    connectionDiagnostics.gfxReply(command);
                                }
                            }
                            catch (Throwable e)
                            {
                                log.recordException(e);
                                eventChannelError();
                            }
                        }
                    }
                }
                else if (command == GET_PROPERTY_CMD_TYPE) // get property
                {
                    String propName = new String(cmdbuffer, 0, len);
                    String propVal = unsupportedGetPropertyValue(propName);
                    byte[] propValBytes = null;
                    if ("GFX_TEXTMODE".equals(propName))
                    {

                        // NARFLEX - 1/17/10 - Just never allow text rendering
                        // directly because the new effects system has
                        // clipping issues associated with it and the
                        // Placeshifter never will connect to the localhost
                        // address automatically anyways. This way we'll have
                        // consistency across implementations.
                        // if (!isLocahostConnection())
                        propVal = "";
                    }
                    else if ("GFX_BLENDMODE".equals(propName))
                    {
                        propVal = "PREMULTIPLY"; // opengl using PRE
                        //propVal = "POSTMULTIPLY";
                    }
                    else if ("GFX_SCALING".equals(propName))
                    {
                        propVal = "HARDWARE"; // opengl uses hardware scaling
                    }
                    else if ("GFX_OFFLINE_IMAGE_CACHE".equals(propName))
                    {
                        if (client.properties().getBoolean(PrefStore.Keys.cache_images_on_disk, true))
                        {
                            propVal = "TRUE";
                        }
                        else
                        {
                            propVal = "FALSE";
                        }
                    }
                    else if ("OFFLINE_CACHE_CONTENTS".equals(propName))
                    {
                        propVal = client.getImageCache().getOfflineCacheList();
                    }
                    else if ("ADVANCED_IMAGE_CACHING".equals(propName))
                    {
                        propVal = "TRUE";
                        usesAdvancedImageCaching = true;
                    }
                    else if ("GFX_BITMAP_FORMAT".equals(propName))
                    {
                        if (!client.properties().getBoolean(PrefStore.Keys.use_bitmap_images, true))
                        {
                            propVal = "";
                        }
                        else
                        {
                            propVal = "PNG,JPG,GIF,BMP";
                        }
                    }
                    else if ("GFX_COMPOSITE".equals(propName))
                    {
                        propVal = "BLEND"; // opengl uses blend
                        //propVal = "COLORKEY";
                    }
                    else if ("GFX_SURFACES".equals(propName) || "GFX_HIRES_SURFACES".equals(propName))
                    {
                        propVal = "TRUE";
                    }
                    else if (UnifiedGraphicsCapability.PROPERTY.equals(propName))
                    {
                        // Empty is intentional when disabled: SageTV then
                        // retains its historical SEPARATE high-resolution
                        // surface default.  UNIFIED is negotiated only when
                        // the user explicitly enables it in Playback Settings.
                        propVal = UnifiedGraphicsCapability.propertyValue(client.properties());
                        log.logDebug("GetProperty: GFX_YUV_IMAGE_CACHE='" + propVal
                                + "' (optIn=" + !propVal.isEmpty() + ")");
                    }
                    else if ("GFX_DIFFUSE_TEXTURES".equals(propName))
                    {
                        // if (myGfx instanceof DirectX9GFXCMD)
                        // propVal = "TRUE";
                        // else
                        propVal = "";
                    }
                    else if ("GFX_XFORMS".equals(propName))
                    {
                        // if (myGfx instanceof DirectX9GFXCMD)
                        // propVal = "TRUE";
                        // else
                        propVal = "";
                    }
                    else if ("GFX_TEXTURE_BATCH_LIMIT".equals(propName))
                    {
                        // We don't support this command yet
                        propVal = "";
                    }
                    else if ("GFX_COLORKEY".equals(propName))
                    {
                        propVal = "080010";
                    }
                    else if ("STREAMING_PROTOCOLS".equals(propName))
                    {
                        propVal = "file,stv";
                    }
                    else if ("MEDIA_STATE_URL".equals(propName))
                    {
                        // Advertise support for the backward-compatible stv URL
                        // fragment carrying real completed/growing media state.
                        propVal = "TRUE";
                    }
                    else if ("DVD_REMOTE_NAV".equals(propName))
                    {
                        // Commands 32-37 are implemented independently of the
                        // selected media representation. Do not hide working
                        // native DVD navigation merely because an optional
                        // server-side MIM transform has not been negotiated.
                        propVal = "TRUE";
                    }
                    else if ("DVD_DISC_TRANSPORTS".equals(propName))
                    {
                        // The DVD VM remains server-owned, but a Fixed MIM
                        // Direct choice must select the matching provider-owned
                        // title representation. Keep the legacy generic
                        // transport when Direct is not negotiated so existing
                        // Hybrid installations remain compatible.
                        String directMode = client.getMimDirectTransportMode();
                        if (MimDirectTransportPolicy.COPY.equals(directMode))
                            propVal = "native,dvd_mim_copy_v1";
                        else if (MimDirectTransportPolicy.TRANSCODE.equals(directMode))
                            propVal = "native,dvd_mim_transcode_v1";
                        else
                            propVal = "native,dvd_mpegts_v1";
                    }
                    else if ("DVD_DISC_POLICY".equals(propName))
                    {
                        propVal = opensagetv.vibe.miniclient.video.DiscPlaybackPolicy
                                .normalizeRequested(client.properties().getString(
                                        PrefStore.Keys.disc_playback_policy, "auto"));
                    }
                    else if ("DVD_DISC_SKIP_MENUS".equals(propName))
                    {
                        propVal = client.properties().getBoolean(
                                PrefStore.Keys.disc_skip_menus, false) ? "TRUE" : "FALSE";
                    }
                    else if ("DVD_DISC_SKIP_PREVIEWS".equals(propName))
                    {
                        propVal = client.properties().getBoolean(
                                PrefStore.Keys.disc_skip_previews, false) ? "TRUE" : "FALSE";
                    }
                    else if ("DVD_DISC_NATIVE_FALLBACK".equals(propName))
                    {
                        propVal = client.properties().getBoolean(
                                PrefStore.Keys.disc_compatibility_fallback, true) ? "TRUE" : "FALSE";
                    }
                    else if ("INPUT_DEVICES".equals(propName))
                    {
                        propVal="IR,KEYBOARD";
                        if (client.options().isDesktopUI()) propVal+=",MOUSE";
                        if (client.options().isTouchUI()) propVal+=",TOUCH";
                        if (client.options().isTVUI()) propVal+=",TV";
                        // propVal = "IR,KEYBOARD,TOUCH"; // MOUSE,KEYBOARD,TOUCH,IR (mouse implies desktop)
                    }
                    else if ("DISPLAY_OVERSCAN".equals(propName))
                    {
                        propVal = "0;0;1.0;1.0";
                    }
                    else if ("FIRMWARE_VERSION".equals(propName))
                    {
                        // propVal = sage.Version.MAJOR_VERSION + "." +
                        // sage.Version.MINOR_VERSION + "." +
                        // sage.Version.MICRO_VERSION;
                        propVal = "9.0.0";
                    }
                    else if ("DETAILED_BUFFER_STATS".equals(propName))
                    {
                        detailedBufferStats = opensagetv.vibe.miniclient.video.PushBufferSeekPolicy
                                .useDetailedBufferStats(client.properties().getStreamingMode(),
                                        client.properties().getFixedEncodingPreference(),
                                        client.properties().getFixedRemuxingPreference(),
                                        isMimDirectTransportActive());
                        propVal = detailedBufferStats ? "TRUE" : "FALSE";
                    }
                    else if ("PUSH_BUFFER_LIMIT".equals(propName))
                    {
                        String configured = client.properties().getString(
                                PrefStore.Keys.push_buffer_limit,
                                LegacyPushBufferLimitPolicy.AUTO);
                        propVal = LegacyPushBufferLimitPolicy.propertyValue(configured);
                        log.logDebug("GetProperty: PUSH_BUFFER_LIMIT='" + propVal
                                + "' (configured="
                                + LegacyPushBufferLimitPolicy.normalize(configured)
                                + ", effectiveBytes="
                                + LegacyPushBufferLimitPolicy.effectiveBytes(configured) + ")");
                    }
                    else if ("PUSH_BUFFER_SEEKING".equals(propName))
                    {
                        propVal = opensagetv.vibe.miniclient.video.PushBufferSeekPolicy
                                .shouldAdvertise(client.properties().getString(
                                        PrefStore.Keys.default_player, "exoplayer"),
                                        client.properties().getString(
                                                PrefStore.Keys.gsy_player_engine, "auto"))
                                ? "TRUE" : "FALSE";
                    }
                    else if ("FRAME_STEP".equals(propName))
                    {
                        propVal = opensagetv.vibe.miniclient.video.PlaybackFrameStepPolicy.shouldAdvertise(
                                client.properties().getStreamingMode(),
                                client.properties().getString(PrefStore.Keys.default_player, "exoplayer"),
                                client.properties().getString(PrefStore.Keys.gsy_player_engine, "auto"))
                                ? "TRUE" : "";
                    }
                    else if ("VIDEO_PLAYBACK_RATE".equals(propName))
                    {
                        propVal = opensagetv.vibe.miniclient.video.PlaybackRatePolicy.shouldAdvertise(
                                client.properties().getStreamingMode(),
                                client.properties().getString(PrefStore.Keys.default_player, "exoplayer"),
                                client.properties().getString(PrefStore.Keys.gsy_player_engine, "auto"))
                                ? "NATIVE_FORWARD_0.5_TO_2;SEEK_SCAN_4_TO_256" : "";
                    }
                    else if ("GFX_SUBTITLES".equals(propName))
                    {
                        propVal = opensagetv.vibe.miniclient.video.LegacySubtitleCallbackPolicy
                                .shouldAdvertise(client.properties().getString(
                                        PrefStore.Keys.default_player, "exoplayer"),
                                        client.properties().getString(PrefStore.Keys.decoding_method, "hardware"),
                                        System.getProperty("os.arch", ""))
                                ? "TRUE" : "FALSE";
                    }
                    else if ("FORCED_MEDIA_RECONNECT".equals(propName))
                    {
                        propVal = "TRUE";
                    }
                    else if ("AUTH_CACHE".equals(propName))
                    {
                        propVal = (msi != null) ? "TRUE" : "";
                        log.logDebug("AUTH_CACHE Called: " + propVal);

                    }
                    else if ("GET_CACHED_AUTH".equals(propName))
                    {
                        // Make sure crypto is on before we send this back!!
                        if (encryptEvents && evtEncryptCipher != null && msi != null && msi.authBlock != null)
                        {
                            propVal = msi.authBlock;
                        }
                        else
                        {
                            propVal = "";
                        }
                        log.logDebug("GET_CACHED_AUTH Called: " + propVal);
                    }
                    else if ("REMOTE_FS".equals(propName))
                    {
                        if (fsSecurity <= MED_SECURITY_FS)
                        {
                            propVal = "TRUE";
                        }
                        else
                        {
                            propVal = "";
                        }
                    }
                    else if ("GFX_VIDEO_UPDATE".equals(propName))
                    {
                        propVal = "TRUE";
                    }
                    else if ("ZLIB_COMM".equals(propName))
                    {
                        propVal = "TRUE";
                    }
                    else if ("VIDEO_CODECS".equals(propName))
                    {
                        if (client.properties().getFixedEncodingPreference().equalsIgnoreCase("always")
                                && StreamingModePolicy.isFixed(client.properties().getStreamingMode())
                                && !isMimDirectTransportActive())
                        {
                            propVal = "NONE";
                        }
                        else
                        {
                            String extra_codecs = client.properties().getString(PrefStore.Keys.mplayer_extra_video_codecs, null);
                            propVal = capabilityProfile.videoCodecs();
                            propVal = MimDirectTransportPolicy.sourceVideoCapabilities(propVal,
                                    client.getMimDirectTransportMode(),client.isMimDirectSourceAcceptance());
                            if (extra_codecs != null)
                                propVal += "," + extra_codecs;
                        }
                    }
                    else if ("AUDIO_CODECS".equals(propName))
                    {
                        if (client.properties().getFixedEncodingPreference().equalsIgnoreCase("always")
                                && StreamingModePolicy.isFixed(client.properties().getStreamingMode())
                                && !isMimDirectTransportActive())
                        {
                            propVal = "NONE";
                        }
                        else
                        {
                            String extra_codecs = client.properties().getString(PrefStore.Keys.mplayer_extra_audio_codecs, null);
                            propVal = capabilityProfile.audioCodecs();
                            if (extra_codecs != null)
                            {
                                propVal += "," + extra_codecs;
                            }
                        }
                    }
                    else if ("PUSH_AV_CONTAINERS".equals(propName))
                    {
                        if (isMimDirectTransportActive())
                        {
                            // The plugin owns the opted-in media representation.
                            // Ask stock Core for the original source path instead
                            // of starting a second Push/Fixed transcoder.
                            propVal = "NONE";
                        }
                        else if (((client.properties().getFixedEncodingPreference().equalsIgnoreCase("always")
                            || client.properties().getFixedRemuxingPreference().equalsIgnoreCase("always"))
                                && StreamingModePolicy.isFixed(client.properties().getStreamingMode())))
                        {
                            // If we are using fixed transcode always, do not allow transcode/remux to mpeg-ps/ts.
                            // pushing
                            propVal = "NONE";
                        }
                        else if (canDoPullStreaming && StreamingModePolicy.isForcedPull(client.properties().getStreamingMode()))
                        {
                            // If we are forced into pull mode then we don't support
                            // pushing
                            propVal = "NONE";
                        }
                        else
                        {
                            if (!capabilityProfile.hasPushFormats())
                            {
                                propVal = "NONE";
                            }
                            else
                            {
                                propVal = capabilityProfile.pushFormats();
                            }

                        }
                    }
                    else if ("PULL_AV_CONTAINERS".equals(propName))
                    {

                        /*
                        PULL - Containers we can read without transcoding.
                        Set this to empty if we are remote or if we are fixed and preference is to always transcode or always remux
                        */
                        if (isMimDirectTransportActive())
                        {
                            propVal = capabilityProfile.pushFormats() + "," +
                                    capabilityProfile.pullFormats();
                        }
                        // MIM Direct above owns its source even though it uses
                        // a Pull-shaped Core session. Ordinary explicit Push
                        // must instead hide Pull containers: otherwise stock
                        // Core may choose file-range reads despite the UI mode.
                        // Leave Fixed's existing remux/transcode and forced
                        // Pull/SMB capability paths unchanged below.
                        else if (StreamingModePolicy.isForcedPush(client.properties().getStreamingMode())
                                || !canDoPullStreaming
                                || ((client.properties().getFixedEncodingPreference().equalsIgnoreCase("always")
                                || client.properties().getFixedRemuxingPreference().equalsIgnoreCase("always"))
                                && StreamingModePolicy.isFixed(client.properties().getStreamingMode())))
                        {
                            propVal = "";
                        }
                        else
                        {
                            // if we are being forced into PULL mode, then add the push containers to our PULL containers
                            if (StreamingModePolicy.isForcedPull(client.properties().getStreamingMode()))
                            {
                                propVal = capabilityProfile.pushFormats() + "," + capabilityProfile.pullFormats();
                            }
                            else
                            {
                                propVal = capabilityProfile.pullFormats();
                            }
                        }
                    }
                    else if ("MEDIA_PLAYER_BUFFER_DELAY".equals(propName))
                    {
                        // MPlayer needs an extra 2 seconds of buffer before it
                        // can do playback because of it's single-threaded
                        // nature
                        // NOTE: If MPlayer is not being used, this should be
                        // changed...hopefully to a lower value like 0 :)
                        propVal = "0";
                    }
                    else if ("FIXED_PUSH_MEDIA_FORMAT".equals(propName))
                    {
                        if(StreamingModePolicy.isTranscodedPush(client.properties().getStreamingMode())
                                &&!client.getContinuousPushFormat().isEmpty())
                            propVal=client.getContinuousPushFormat();
                        else if (isMimDirectTransportActive())
                        {
                            propVal = "";
                        }
                        else if (StreamingModePolicy.isFixed(client.properties().getStreamingMode()))
                        {
                            String format = client.properties().getFixedEncodingContainerFormat();
                            
                            /* Video properties */
                            int videobitrate = client.properties().getFixedEncodingVideoBitrateKBPS() * 1000;

                            String framerate = client.properties().getFixedEncodingFPS();

                            int keyFrameInt = client.properties().getFixedEncodingKeyFrameInterval();

                            boolean useBFrames = client.properties().getFixedEncodingUseBFrames();

                            //TODO: Investigate why this is set as 0.  Maybe set as a property.  Could possibly expose to end user at some point
                            int bframeInterval= 0;

                            String resolution = client.properties().getFixedEncodingVideoResolution();
    
                            /* Audio properties */
                            String audioCodec = StockFixedAudioCodec.encoder(client.properties().getFixedEncodingAudioCodec());

                            int audiobitrate = client.properties().getFixedEncodingAudioBitrateKBPS() * 1000;

                            String audiochannels = client.properties().getFixedEncodingAudioChannels();
                            
                            // Build the fixed media format string
                            propVal = "container=" + format + ";";
                            propVal += "videobitrate=" + videobitrate + ";";
                            
                            if(!framerate.equalsIgnoreCase("SOURCE"))
                            {
                                int fps = 30;
                                
                                try
                                {
                                    fps = Math.round(Float.parseFloat(framerate));
                                }
                                catch (Exception ex) {}
                                
                                propVal += "gop=" + (fps * keyFrameInt) + ";";
                                
                                propVal += "fps=" + framerate + ";";
                            }
                            else
                            {
                                propVal += "fps=" + framerate + ";";
                            }
    
                            if(useBFrames)
                            {
                                propVal += "bframes=" + bframeInterval + ";";
                            }
    
                            propVal += "resolution=" + resolution + ";";
                            

                            if(!audioCodec.equalsIgnoreCase(""))
                            {
                                propVal += "audiocodec=" + audioCodec + ";";
                                propVal += "audiobitrate=" + audiobitrate + ";";
                                
                                if(!audiochannels.equalsIgnoreCase(""))
                                {
                                    propVal += "audiochannels=" + audiochannels + ";";
                                }
                            }
                        }
                        else
                        {
                            propVal = "";
                        }
                    }
                    else if ("FIXED_PUSH_REMUX_FORMAT".equals(propName))
                    {
                        //If we are using fixed streaming mode and
                        if (isMimDirectTransportActive())
                        {
                            propVal = "";
                        }
                        else if (StreamingModePolicy.isFixed(client.properties().getStreamingMode()))
                        {
                            if(!client.properties().getFixedRemuxingPreference().equalsIgnoreCase("off"))
                            {
                                propVal = "container=" + client.properties().getFixedRemuxingFormat() + ";videocodec=COPY;audiocodec=COPY;";
                            }
                        }
                    }
                    else if ("CRYPTO_ALGORITHMS".equals(propName))
                    {
                        propVal = client.getCryptoFormats();
                    }
                    else if ("CRYPTO_SYMMETRIC_KEY".equals(propName))
                    {
                        if (serverPublicKey != null && encryptedSecretKeyBytes == null)
                        {
                            if (currentCrypto.indexOf("RSA") != -1)
                            {
                                // We have to generate our secret key and then
                                // encrypt it with the server's public key
                                javax.crypto.KeyGenerator keyGen = javax.crypto.KeyGenerator.getInstance("Blowfish");
                                mySecretKey = keyGen.generateKey();
                                evtEncryptCipher = javax.crypto.Cipher.getInstance("Blowfish");
                                evtEncryptCipher.init(javax.crypto.Cipher.ENCRYPT_MODE, mySecretKey);

                                byte[] rawSecretBytes = mySecretKey.getEncoded();
                                try
                                {
                                    javax.crypto.Cipher encryptCipher = javax.crypto.Cipher.getInstance("RSA/ECB/PKCS1Padding");
                                    encryptCipher.init(javax.crypto.Cipher.ENCRYPT_MODE, serverPublicKey);
                                    encryptedSecretKeyBytes = encryptCipher.doFinal(rawSecretBytes);
                                }
                                catch (Exception e)
                                {
                                    log.logError("Error encrypting data to submit to server", e);
                                }
                            }
                            else
                            {
                                // We need to finish the DH key agreement and
                                // generate the shared secret key
                                /*
                                 * Bob gets the DH parameters associated with
								 * Alice's public key. He must use the same
								 * parameters when he generates his own key
								 * pair.
								 */
                                javax.crypto.spec.DHParameterSpec dhParamSpec = ((javax.crypto.interfaces.DHPublicKey) serverPublicKey).getParams();

                                // Bob creates his own DH key pair
                                log.logDebug("Generate DH keypair ...");
                                java.security.KeyPairGenerator bobKpairGen = java.security.KeyPairGenerator.getInstance("DH");
                                bobKpairGen.initialize(dhParamSpec);
                                java.security.KeyPair bobKpair = bobKpairGen.generateKeyPair();

                                // Bob creates and initializes his DH
                                // KeyAgreement object
                                javax.crypto.KeyAgreement bobKeyAgree = javax.crypto.KeyAgreement.getInstance("DH");
                                bobKeyAgree.init(bobKpair.getPrivate());

                                // Bob encodes his public key, and sends it over
                                // to Alice.
                                encryptedSecretKeyBytes = bobKpair.getPublic().getEncoded();

                                // We also have to generate the shared secret
                                // now
                                bobKeyAgree.doPhase(serverPublicKey, true);
                                mySecretKey = bobKeyAgree.generateSecret("DES");
                                evtEncryptCipher = javax.crypto.Cipher.getInstance("DES/ECB/PKCS5Padding");
                                evtEncryptCipher.init(javax.crypto.Cipher.ENCRYPT_MODE, mySecretKey);
                            }
                        }
                        propValBytes = encryptedSecretKeyBytes;
                    }
                    else if ("GFX_SUPPORTED_RESOLUTIONS".equals(propName))
                    {
                        Dimension winny = myGfx.getScreenSize();
                        if (winny != null)
                        {
                            propVal = Integer.toString(winny.width) + "x" + Integer.toString(winny.height) + ";windowed";
                        }
                    }
                    else if ("GFX_FIXED_PAR".equals(propName))
                    {
                        // note: tels sagetv to go into iphone mode which enables httpls
                        if (client.properties().getBoolean(PrefStore.Keys.use_httpls, false))
                        {
                            propVal = "0.0";
                        }
                        else
                        {
                            propVal = "";
                        }
                        // propVal = "";
                    }
                    else if ("GFX_RESOLUTION".equals(propName))
                    {
                        Dimension winny = myGfx.getScreenSize();
                        if (winny != null)
                        {
                            propVal = Integer.toString(winny.width) + "x" + Integer.toString(winny.height);
                        }
                    }
                    else if ("GFX_DRAWMODE".equals(propName))
                    {
                        propVal = capabilityProfile.profileProperty("GFX_DRAWMODE", "FULLSCREEN");
                    }
                    else if ("VIDEO_ADVANCED_ASPECT".equals(propName))
                    {
                        if (client.options().isUsingAdvancedAspectModes())
                        {
                            propVal=client.options().getDefaultAdvancedAspectMode();
                        }
                        else
                        {
                            propVal="";
                        }
                    }
                    else if ("VIDEO_ADVANCED_ASPECT_LIST".equals(propName))
                    {
                        if (client.options().isUsingAdvancedAspectModes())
                        {
                            propVal=client.options().getAdvancedApectModes();
                        }
                        else
                        {
                            propVal="";
                        }
                    }

                    if ((propVal == null || propVal.isEmpty()) && capabilityProfile != null)
                    {
                        propVal = capabilityProfile.profileProperty(propName, propVal);
                    }

                    log.logDebug("GetProperty: " + propName + "=" + propVal);

                    try
                    {
                        synchronized (eventChannel)
                        {
                            if (propValBytes == null)
                            {
                                propValBytes = propVal.getBytes(MiniClient.BYTE_CHARSET);
                            }

                            eventChannel.write(GET_PROPERTY_CMD_TYPE); // get
                            // property
                            // reply
                            eventChannel.write((propValBytes.length >> 16) & 0xFF);
                            eventChannel.write((propValBytes.length >> 8) & 0xFF);
                            eventChannel.write(propValBytes.length & 0xFF);// 3
                            // byte
                            // length
                            eventChannel.writeInt(0); // timestamp
                            eventChannel.writeInt(replyCount++);
                            eventChannel.writeInt(0); // pad
                            if (propValBytes.length > 0)
                            {
                                if (encryptEvents && evtEncryptCipher != null)
                                {
                                    eventChannel.write(evtEncryptCipher.doFinal(propValBytes));
                                }
                                else
                                {
                                    eventChannel.write(propValBytes);
                                }
                            }
                            eventChannel.flush();
                        }
                    }
                    catch (Exception e)
                    {
                        eventChannelError();
                    }
                }
                else if (command == SET_PROPERTY_CMD_TYPE) // set property
                {
                    short nameLen = (short) (((cmdbuffer[0] & 0xFF) << 8) | (cmdbuffer[1] & 0xFF));
                    short valLen = (short) (((cmdbuffer[2] & 0xFF) << 8) | (cmdbuffer[3] & 0xFF));
                    String propName = new String(cmdbuffer, 4, nameLen);
                    // String propVal = new String(cmdbuffer, 4 + nameLen,
                    // valLen);
                    String propVal = null;

                    synchronized (eventChannel)
                    {
                        boolean encryptThisReply = encryptEvents;

                        if ("CRYPTO_PUBLIC_KEY".equals(propName))
                        {
                            byte[] keyBytes = new byte[valLen];
                            System.arraycopy(cmdbuffer, 4 + nameLen, keyBytes, 0, valLen);
                            java.security.spec.X509EncodedKeySpec pubKeySpec = new java.security.spec.X509EncodedKeySpec(keyBytes);
                            java.security.KeyFactory keyFactory;
                            if (currentCrypto.indexOf("RSA") != -1)
                                keyFactory = java.security.KeyFactory.getInstance("RSA");
                            else
                                keyFactory = java.security.KeyFactory.getInstance("DH");
                            serverPublicKey = keyFactory.generatePublic(pubKeySpec);
                            retval = 0;
                        }
                        else if ("CRYPTO_ALGORITHMS".equals(propName))
                        {
                            currentCrypto = new String(cmdbuffer, 4 + nameLen, valLen);
                            propVal = currentCrypto;
                            retval = 0;
                        }
                        else if ("CRYPTO_EVENTS_ENABLE".equals(propName))
                        {
                            if ("TRUE".equalsIgnoreCase(new String(cmdbuffer, 4 + nameLen, valLen)))
                            {
                                if (evtEncryptCipher != null)
                                {
                                    encryptEvents = true;
                                    retval = 0;
                                }
                                else
                                {
                                    encryptEvents = false;
                                    retval = 1;
                                }
                            }
                            else
                            {
                                encryptEvents = false;
                                retval = 0;
                            }
                            log.logDebug("SageTVPlaceshifter event encryption is now: " + encryptEvents);
                        }
                        else if ("GFX_RESOLUTION".equals(propName))
                        {
                            propVal = new String(cmdbuffer, 4 + nameLen, valLen);
                            // NOTE: These resolution changes need to be done on
                            // the AWT thread because if we're disposing
                            // a window then that may invoke on AWT which could
                            // block against an event coming back in
                            if ("FULLSCREEN".equals(propVal))
                            {
                                uiRenderer.invokeLater(new Runnable()
                                {
                                    public void run() {
                                        myGfx.getWindow().setFullScreen(true);
                                    }
                                });
                            } else if ("WINDOW".equals(propVal))
                            {
                                uiRenderer.invokeLater(new Runnable()
                                {
                                    public void run() {
                                        myGfx.getWindow().setFullScreen(false);
                                    }
                                });
                            }
                            else
                            {
                                int xidx = propVal.indexOf('x');
                                if (xidx != -1)
                                {
                                    try
                                    {
                                        int w = Integer.parseInt(propVal.substring(0, xidx));
                                        int h = Integer.parseInt(propVal.substring(xidx + 1));
                                        myGfx.getWindow().setSize(w, h);
                                    }
                                    catch (Exception e)
                                    {
                                        e.printStackTrace();
                                    }
                                }
                            }
                            retval = 0;
                        }
                        else if ("GFX_FONTSERVER".equals(propName))
                        {
                            if ("TRUE".equalsIgnoreCase(new String(cmdbuffer, 4 + nameLen, valLen)))
                            {
                                fontServer = true;
                                retval = 0;
                            }
                            else
                            {
                                fontServer = false;
                                retval = 0;
                            }
                            propVal = String.valueOf(fontServer);
                        }
                        else if ("ZLIB_COMM_XFER".equals(propName))
                        {
                            zipMode = "TRUE".equalsIgnoreCase(new String(cmdbuffer, 4 + nameLen, valLen));
                            propVal = String.valueOf(zipMode);
                            retval = 0;
                        }
                        else if ("ADVANCED_IMAGE_CACHING".equals(propName))
                        {
                            usesAdvancedImageCaching = "TRUE".equalsIgnoreCase(new String(cmdbuffer, 4 + nameLen, valLen));
                            propVal = String.valueOf(usesAdvancedImageCaching);
                            retval = 0;
                        }
                        else if ("RECONNECT_SUPPORTED".equals(propName))
                        {
                            reconnectState.setAllowed("TRUE".equalsIgnoreCase(new String(cmdbuffer, 4 + nameLen, valLen)));
                            propVal = String.valueOf(reconnectState.isAllowed());
                            retval = 0;
                        }
                        else if ("SUBTITLES_CALLBACKS".equals(propName))
                        {
                            subSupport = "TRUE".equalsIgnoreCase(new String(cmdbuffer, 4 + nameLen, valLen));
                            propVal = String.valueOf(subSupport);
                            retval = 0;
                        }
                        else if ("VIDEO_CC_STATE".equals(propName))
                        {
                            propVal = new String(cmdbuffer, 4 + nameLen, valLen);
                            try
                            {
                                int ccState = Integer.parseInt(propVal);
                                if (ccState < 0)
                                    throw new NumberFormatException("negative caption state");
                                if (myMedia == null)
                                    throw new IllegalStateException("media command handler is not initialized");
                                myMedia.setSageTvClosedCaptionState(ccState);
                                retval = 0;
                                log.logDebug("SageTV STV closed-caption state is now: " + ccState);
                            }
                            catch (RuntimeException e)
                            {
                                retval = 1;
                                log.logError("Invalid VIDEO_CC_STATE property: " + propVal, e);
                            }
                        }
                        else if ("VIBE_CURRENT_CHANNEL".equals(propName))
                        {
                            propVal = new String(cmdbuffer, 4 + nameLen, valLen);
                            if (propVal.matches("[0-9]+(?:\\.[0-9]+)?"))
                            {
                                vibeCurrentChannel = propVal;
                                vibeChannelAckSequence++;
                                retval = 0;
                            }
                            else
                            {
                                retval = 1;
                                log.logError("Invalid VIBE_CURRENT_CHANNEL property: " + propVal);
                            }
                        }
                        else if ("MENU_HINT".equals(propName))
                        {
                            propVal = new String(cmdbuffer, 4 + nameLen, valLen);
                            menuHint.update(propVal);
                            log.logDebug("Setting MENU_HINT: " + menuHint);
                            if (getUiRenderer() != null)
                            {
                                getUiRenderer().onMenuHint(menuHint);
                            }
                            retval = 0;
                        }
                        else if ("GFX_ASPECT".equals(propName))
                        {
                            propVal = new String(cmdbuffer, 4 + nameLen, valLen);
                            try
                            {
                                getUiRenderer().setUIAspectRatio(Float.parseFloat(propVal));
                            }
                            catch (Throwable t)
                            {
                                log.logError("Failed to set UI ASPECT of " + propVal, t);
                            }
                            retval = 0;
                        }
                        else if ("VIDEO_ADVANCED_ASPECT".equals(propName))
                        {
                            propVal = new String(cmdbuffer, 4 + nameLen, valLen);
                            retval = 0;
                            if (uiRenderer!=null)
                            {
                                uiRenderer.setVideoAdvancedAspect(propVal);
                            }
                        }
                        else if ("SET_CACHED_AUTH".equals(propName))
                        {
                            // Save this authentication block in the properties
                            // file
                            // First we need to decrypt it with the symmetric
                            // key
                            if (evtEncryptCipher != null && msi != null)
                            {
                                javax.crypto.Cipher decryptCipher = javax.crypto.Cipher.getInstance(evtEncryptCipher.getAlgorithm());
                                decryptCipher.init(javax.crypto.Cipher.DECRYPT_MODE, mySecretKey);
                                String newAuth = new String(decryptCipher.doFinal(cmdbuffer, 4 + nameLen, valLen));

                                log.logDebug("SET_CACHED_AUTH: " + newAuth);

                                
                                if (msi != null)
                                {
                                    msi.setAuthBlock(newAuth);
                                    msi.save(client.properties());
                                }
                            }
                            retval = 0;
                        }
                        else
                        {
                            retval = unsupportedSetPropertyResult(propName);
                            log.logDebug("Ignoring unsupported SetProperty: " + propName);
                        }

                        // set
                        retbuf[0] = (byte) ((retval >> 24) & 0xFF);
                        retbuf[1] = (byte) ((retval >> 16) & 0xFF);
                        retbuf[2] = (byte) ((retval >> 8) & 0xFF);
                        retbuf[3] = (byte) ((retval >> 0) & 0xFF);
                        try
                        {
                            eventChannel.write(SET_PROPERTY_CMD_TYPE); // set
                            // property
                            // reply
                            eventChannel.write(0);
                            eventChannel.writeShort(4);// 3 byte length of 4
                            eventChannel.writeInt(0); // timestamp
                            eventChannel.writeInt(replyCount++);
                            eventChannel.writeInt(0); // pad
                            if (encryptThisReply)
                            {
                                eventChannel.write(evtEncryptCipher.doFinal(retbuf, 0, 4));
                            }
                            else
                            {
                                eventChannel.write(retbuf, 0, 4);
                            }
                            eventChannel.flush();
                        }
                        catch (Exception e)
                        {
                            eventChannelError();
                        }
                    }
                    log.logDebug("SetProperty " + propName + "=" + ((propVal == null) ? "(WAS_NULL)" : propVal));

                }
                else if (command == FS_CMD_TYPE)
                {
                    command = (cmdbuffer[0] & 0xFF);
                    processFSCmd(command, len, cmdbuffer);
                }

                // Remove whatever we just processed
                gfxFrames.complete(frame);
            }
        }
        catch (Throwable e)
        {
            log.logError("Error w/ GFX Thread", e);
        }
        finally
        {
            protocolStreams.close();
            gfxIs = null;
            eventChannel = null;

            try
            {
                connectionWorkers.gfxSocket().close();
            }
            catch (Exception e) { }

            if (alive)
            {
                connectionError();
            }
        }
    }

    public void recvCommand(int sageCommandID)
    {
        postSageCommandEvent(sageCommandID);
    }

    public void recvCommand(int sageCommandID, String payload) {
        postSageCommandEvent(sageCommandID);
    }

    public void recvCommand(int sageCommandID, String[] payloads) {
        postSageCommandEvent(sageCommandID);
    }

    public void recvInfrared(byte[] irCode) {
        int coded = 0;
        for (int i = 0; i < irCode.length; i += 4) {
            int currCoded = (irCode[i] & 0xFF) << 24;
            if (i + 1 < irCode.length)
                currCoded |= (irCode[i + 1] & 0xFF) << 16;
            if (i + 2 < irCode.length)
                currCoded |= (irCode[i + 2] & 0xFF) << 8;
            if (i + 3 < irCode.length)
                currCoded |= (irCode[i + 3] & 0xFF);
            coded = coded ^ currCoded;
        }
        postIREvent(coded);
    }

    public void recvKeystroke(char keyChar, int keyCode, int keyModifiers) {
        postKeyEvent(keyCode, keyModifiers, keyChar);
    }

    public void postIREvent(final int IRCode) {
//        if (MiniClient.irKillCode != null && MiniClient.irKillCode.intValue() == IRCode) {
//            System.out.println("IR Exit Code received...terminating");
//            close();
//            return;
//        }
        // if (myGfx != null)
        // myGfx.setHidden(false, false);
        // MiniClientPowerManagement.getInstance().kick();
        if (reconnectState.isReconnecting())
            return;

        if (eventRouterThread == null || eventRouterThread.queue == null) {
            return;
        }

        eventRouterThread.enqueue(new Runnable() {
            @Override
            public void run() {
                synchronized (eventChannel) {
                    try {
                        eventChannel.write(IR_EVENT_REPLY_TYPE); // ir event code
                        eventChannel.write(0);
                        eventChannel.writeShort(4);// 3 byte length of 4
                        eventChannel.writeInt(0); // timestamp
                        eventChannel.writeInt(replyCount++);
                        eventChannel.writeInt(0); // pad
                        if (encryptEvents && evtEncryptCipher != null) {
                            byte[] data = new byte[4];
                            data[0] = (byte) ((IRCode >> 24) & 0xFF);
                            data[1] = (byte) ((IRCode >> 16) & 0xFF);
                            data[2] = (byte) ((IRCode >> 8) & 0xFF);
                            data[3] = (byte) (IRCode & 0xFF);
                            eventChannel.write(evtEncryptCipher.doFinal(data));
                        } else {
                            eventChannel.writeInt(IRCode);
                        }
                        eventChannel.flush();
                    } catch (Exception e) {
                        log.logError("Error w/ event thread", e);
                        eventChannelError();
                    }
                }
            }
        });
    }

    public void postSageCommandEvent(final int sageCommand) {
        // if (myGfx != null)
        // myGfx.setHidden(false, false);
        // MiniClientPowerManagement.getInstance().kick();
        if (reconnectState.isReconnecting())
            return;

        if (eventRouterThread == null || eventRouterThread.queue == null) {
            return;
        }

        eventRouterThread.enqueue(new Runnable() {
            @Override
            public void run() {
                log.logDebug("Begin Sending SageTV Command: " + sageCommand);
                synchronized (eventChannel) {
                    try {
                        eventChannel.write(136); // SageTV Command event code
                        eventChannel.write(0);
                        eventChannel.writeShort(4);// 3 byte length of 4
                        eventChannel.writeInt(0); // timestamp
                        eventChannel.writeInt(replyCount++);
                        eventChannel.writeInt(0); // pad
                        if (encryptEvents && evtEncryptCipher != null) {
                            byte[] data = new byte[4];
                            data[0] = (byte) ((sageCommand >> 24) & 0xFF);
                            data[1] = (byte) ((sageCommand >> 16) & 0xFF);
                            data[2] = (byte) ((sageCommand >> 8) & 0xFF);
                            data[3] = (byte) (sageCommand & 0xFF);
                            eventChannel.write(evtEncryptCipher.doFinal(data));
                        } else {
                            eventChannel.writeInt(sageCommand);
                        }
                        eventChannel.flush();
                    } catch (Exception e) {
                        log.logError("Error w/ event thread", e);
                        eventChannelError();
                    }
                }
            }
        });
    }

    public void postKeyEvent(final int keyCode, final int keyModifiers, final char keyChar) {
        // MiniClientPowerManagement.getInstance().kick();
        if (reconnectState.isReconnecting())
            return;

        if (eventRouterThread == null || eventRouterThread.queue == null) {
            return;
        }

        eventRouterThread.enqueue(new Runnable() {
            @Override
            public void run() {
                synchronized (eventChannel) {
                    try {
                        eventChannel.write(KB_EVENT_REPLY_TYPE); // kb event code
                        eventChannel.write(0);
                        eventChannel.writeShort(10);// 3 byte length of 10
                        eventChannel.writeInt(0); // timestamp
                        eventChannel.writeInt(replyCount++);
                        eventChannel.writeInt(0); // pad
                        if (encryptEvents && evtEncryptCipher != null) {
                            byte[] data = new byte[10];
                            data[0] = (byte) ((keyCode >> 24) & 0xFF);
                            data[1] = (byte) ((keyCode >> 16) & 0xFF);
                            data[2] = (byte) ((keyCode >> 8) & 0xFF);
                            data[3] = (byte) (keyCode & 0xFF);
                            data[4] = (byte) ((keyChar >> 8) & 0xFF);
                            data[5] = (byte) (keyChar & 0xFF);
                            data[6] = (byte) ((keyModifiers >> 24) & 0xFF);
                            data[7] = (byte) ((keyModifiers >> 16) & 0xFF);
                            data[8] = (byte) ((keyModifiers >> 8) & 0xFF);
                            data[9] = (byte) (keyModifiers & 0xFF);
                            eventChannel.write(evtEncryptCipher.doFinal(data));
                        } else {
                            eventChannel.writeInt(keyCode);
                            eventChannel.writeChar(keyChar);
                            eventChannel.writeInt(keyModifiers);
                        }
                        eventChannel.flush();
                    } catch (Throwable e) {
                        log.logError("Error w/ event thread", e);
                        eventChannelError();
                    }
                }
            }
        });
    }

    public boolean hasEventChannel() {
        return eventChannel != null;
    }

    public void postResizeEvent(Dimension size) {
        if (reconnectState.isReconnecting())
            return;

        if (eventChannel == null) {
            return;
        }

        // NOTE: not sure this needs to use the eventRouterThread... resize events normally happen
        // in the background thread, so I think we are safe to leave this

        synchronized (eventChannel) {
            try {
                eventChannel.write(UI_RESIZE_EVENT_REPLY_TYPE); // resize event
                // code
                eventChannel.write(0);
                eventChannel.writeShort(8);// 3 byte length of 8
                eventChannel.writeInt(0); // timestamp
                eventChannel.writeInt(replyCount++);
                eventChannel.writeInt(0); // pad
                if (encryptEvents && evtEncryptCipher != null) {
                    byte[] data = new byte[8];
                    data[0] = (byte) ((size.width >> 24) & 0xFF);
                    data[1] = (byte) ((size.width >> 16) & 0xFF);
                    data[2] = (byte) ((size.width >> 8) & 0xFF);
                    data[3] = (byte) (size.width & 0xFF);
                    data[4] = (byte) ((size.height >> 24) & 0xFF);
                    data[5] = (byte) ((size.height >> 16) & 0xFF);
                    data[6] = (byte) ((size.height >> 8) & 0xFF);
                    data[7] = (byte) (size.height & 0xFF);
                    eventChannel.write(evtEncryptCipher.doFinal(data));
                } else {
                    eventChannel.writeInt(size.width);
                    eventChannel.writeInt(size.height);
                }
                eventChannel.flush();
            } catch (Exception e) {
                log.logError("Error w/ event thread", e);
                eventChannelError();
            }
        }
    }

    public void postRepaintEvent(final int x, final int y, final int w, final int h) {
        if (reconnectState.isReconnecting())
            return;

        if (eventRouterThread == null || eventRouterThread.queue == null || eventChannel == null) {
            return;
        }

        // Activity resume can request a repaint from Android's main thread. Keep every event-channel
        // socket write on the ordered event router so Android never rejects it as main-thread network I/O.
        eventRouterThread.enqueue(new Runnable() {
            @Override
            public void run() {
                synchronized (eventChannel) {
                    try {
                        eventChannel.write(UI_REPAINT_EVENT_REPLY_TYPE); // repaint event code
                        eventChannel.write(0);
                        eventChannel.writeShort(16);// 3 byte length of 16
                        eventChannel.writeInt(0); // timestamp
                        eventChannel.writeInt(replyCount++);
                        eventChannel.writeInt(0); // pad
                        if (encryptEvents && evtEncryptCipher != null) {
                            byte[] data = new byte[16];
                            data[0] = (byte) ((x >> 24) & 0xFF);
                            data[1] = (byte) ((x >> 16) & 0xFF);
                            data[2] = (byte) ((x >> 8) & 0xFF);
                            data[3] = (byte) (x & 0xFF);
                            data[4] = (byte) ((y >> 24) & 0xFF);
                            data[5] = (byte) ((y >> 16) & 0xFF);
                            data[6] = (byte) ((y >> 8) & 0xFF);
                            data[7] = (byte) (y & 0xFF);
                            data[8] = (byte) ((w >> 24) & 0xFF);
                            data[9] = (byte) ((w >> 16) & 0xFF);
                            data[10] = (byte) ((w >> 8) & 0xFF);
                            data[11] = (byte) (w & 0xFF);
                            data[12] = (byte) ((h >> 24) & 0xFF);
                            data[13] = (byte) ((h >> 16) & 0xFF);
                            data[14] = (byte) ((h >> 8) & 0xFF);
                            data[15] = (byte) (h & 0xFF);
                            eventChannel.write(evtEncryptCipher.doFinal(data));
                        } else {
                            eventChannel.writeInt(x);
                            eventChannel.writeInt(y);
                            eventChannel.writeInt(w);
                            eventChannel.writeInt(h);
                        }
                        eventChannel.flush();
                    } catch (Throwable e) {
                        log.logError("Error w/ event thread", e);
                        eventChannelError();
                    }
                }
            }
        });
    }

    public void postImageUnload(int handle) {
        if (reconnectState.isReconnecting())
            return;

        if (eventChannel==null) return;

        synchronized (eventChannel) {

            try {
                eventChannel.write(IMAGE_UNLOAD_REPLY_TYPE); // repaint event
                // code
                eventChannel.write(0);
                eventChannel.writeShort(4);// 3 byte length of 16
                eventChannel.writeInt(0); // timestamp
                eventChannel.writeInt(replyCount++);
                eventChannel.writeInt(0); // pad
                if (encryptEvents && evtEncryptCipher != null) {
                    byte[] data = new byte[4];
                    data[0] = (byte) ((handle >> 24) & 0xFF);
                    data[1] = (byte) ((handle >> 16) & 0xFF);
                    data[2] = (byte) ((handle >> 8) & 0xFF);
                    data[3] = (byte) (handle & 0xFF);
                    eventChannel.write(evtEncryptCipher.doFinal(data));
                } else {
                    eventChannel.writeInt(handle);
                }
                eventChannel.flush();
            } catch (Exception e) {
                log.logError("Error w/ event thread", e);
                eventChannelError();
            }
        }
    }

    public void postOfflineCacheChange(boolean addedToCache, String rezID) {
        if (reconnectState.isReconnecting())
            return;

        if (eventChannel==null) return;

        synchronized (eventChannel) {
            try {
                int strlen = rezID.length();
                eventChannel.write(OFFLINE_CACHE_CHANGE_REPLY_TYPE); // repaint
                // event
                // code
                eventChannel.write(0);
                eventChannel.writeShort(5 + strlen);// 3 byte length
                eventChannel.writeInt(0); // timestamp
                eventChannel.writeInt(replyCount++);
                eventChannel.writeInt(0); // pad
                byte[] strBytes = rezID.getBytes(MiniClient.BYTE_CHARSET);
                if (encryptEvents && evtEncryptCipher != null) {
                    byte[] data = new byte[5 + strlen];
                    data[0] = (byte) (addedToCache ? 1 : 0);
                    data[1] = (byte) ((strlen >> 24) & 0xFF);
                    data[2] = (byte) ((strlen >> 16) & 0xFF);
                    data[3] = (byte) ((strlen >> 8) & 0xFF);
                    data[4] = (byte) (strlen & 0xFF);
                    System.arraycopy(strBytes, 0, data, 5, strBytes.length);
                    eventChannel.write(evtEncryptCipher.doFinal(data));
                } else {
                    eventChannel.writeByte(addedToCache ? 1 : 0);
                    eventChannel.writeInt(strlen);
                    eventChannel.write(strBytes);
                }
                eventChannel.flush();
            } catch (Exception e) {
                log.logError("Error w/ event thread", e);
                eventChannelError();
            }
        }
    }

    public void postMouseEvent(final MouseEvent evt) {
        // MiniClientPowerManagement.getInstance().kick();
        if (reconnectState.isReconnecting())
            return;

        if (eventRouterThread==null || eventRouterThread.queue == null) {
            // ignore this, since we haven't fully started up yet.
            return;
        }

        eventRouterThread.enqueue(new Runnable() {
            @Override
            public void run() {
                synchronized (eventChannel) {
                    try {
                        if (evt.getID() == MouseEvent.MOUSE_CLICKED)
                            eventChannel.write(MCLICK_EVENT_REPLY_TYPE); // mouse click
                            // event
                            // code
                        else if (evt.getID() == MouseEvent.MOUSE_PRESSED)
                            eventChannel.write(MPRESS_EVENT_REPLY_TYPE); // mouse press
                            // event
                            // code
                        else if (evt.getID() == MouseEvent.MOUSE_RELEASED)
                            eventChannel.write(MRELEASE_EVENT_REPLY_TYPE); // mouse
                            // release
                            // event
                            // code
                        else if (evt.getID() == MouseEvent.MOUSE_DRAGGED)
                            eventChannel.write(MDRAG_EVENT_REPLY_TYPE); // mouse drag
                            // event code
                        else if (evt.getID() == MouseEvent.MOUSE_MOVED)
                            eventChannel.write(MMOVE_EVENT_REPLY_TYPE); // mouse move
                            // event code
                        else if (evt.getID() == MouseEvent.MOUSE_WHEEL)
                            eventChannel.write(MWHEEL_EVENT_REPLY_TYPE); // mouse wheel
                            // event
                            // code
                        else
                            return;
                        eventChannel.write(0);
                        eventChannel.writeShort(14);// 3 byte length of 14
                        eventChannel.writeInt(0); // timestamp
                        eventChannel.writeInt(replyCount++);
                        eventChannel.writeInt(0); // pad
                        if (encryptEvents && evtEncryptCipher != null) {
                            byte[] data = new byte[14];
                            data[0] = (byte) ((evt.getX() >> 24) & 0xFF);
                            data[1] = (byte) ((evt.getX() >> 16) & 0xFF);
                            data[2] = (byte) ((evt.getX() >> 8) & 0xFF);
                            data[3] = (byte) (evt.getX() & 0xFF);
                            data[4] = (byte) ((evt.getY() >> 24) & 0xFF);
                            data[5] = (byte) ((evt.getY() >> 16) & 0xFF);
                            data[6] = (byte) ((evt.getY() >> 8) & 0xFF);
                            data[7] = (byte) (evt.getY() & 0xFF);
                            data[8] = (byte) ((evt.getModifiers() >> 24) & 0xFF);
                            data[9] = (byte) ((evt.getModifiers() >> 16) & 0xFF);
                            data[10] = (byte) ((evt.getModifiers() >> 8) & 0xFF);
                            data[11] = (byte) (evt.getModifiers() & 0xFF);
                            if (evt.getID() == MouseEvent.MOUSE_WHEEL)
                                data[12] = (byte) (evt.getWheelRotation());
                            else
                                data[12] = (byte) evt.getClickCount();
                            data[13] = (byte) evt.getButton();
                            eventChannel.write(evtEncryptCipher.doFinal(data));
                        } else {
                            eventChannel.writeInt(evt.getX());
                            eventChannel.writeInt(evt.getY());
                            eventChannel.writeInt(evt.getModifiers());
                            if (evt.getID() == MouseEvent.MOUSE_WHEEL)
                                eventChannel.write(evt.getWheelRotation());
                            else
                                eventChannel.write(evt.getClickCount());
                            eventChannel.write(evt.getButton());
                        }
                        eventChannel.flush();
                    } catch (Throwable e) {
                        log.logError("Error w/ event thread", e);
                        eventChannelError();
                    }
                }
            }
        });

    }

    public void postMediaPlayerUpdateEvent() {
        if (reconnectState.isReconnecting())
            return;
        synchronized (eventChannel) {
            try {
                eventChannel.write(MEDIA_PLAYER_UPDATE_EVENT_REPLY_TYPE); // media
                // player
                // update
                // event
                // code
                eventChannel.write(0);
                eventChannel.writeShort(0);// 3 byte length of 0
                eventChannel.writeInt(0); // timestamp
                eventChannel.writeInt(replyCount++);
                eventChannel.writeInt(0); // pad
                eventChannel.flush();
            } catch (Exception e) {
                log.logError("Error w/ event thread", e);
                eventChannelError();
            }
        }
    }

    /** Last logical channel positively acknowledged by the Vibe SageTV server. */
    public String getVibeCurrentChannel() {
        return vibeCurrentChannel;
    }

    /**
     * Monotonic count of positive channel acknowledgements received on this
     * MiniClient connection. Unlike MediaCmd flush counters, this survives a
     * player replacement during a live channel change.
     */
    public long getVibeChannelAckSequence() {
        return vibeChannelAckSequence;
    }

    public void postSubtitleInfo(long pts, long duration, byte[] data, int flags) {
        if (!subSupport)
            return; // don't send events if the other end doesn't support it
        if (eventChannel == null || reconnectState.isReconnecting()
                || eventRouterThread == null || eventRouterThread.queue == null)
            return;
        final long eventPts = pts;
        final long eventDuration = duration;
        final int eventFlags = flags;
        final byte[] eventData = data == null ? null : data.clone();

        // Subtitle callbacks can originate from Android player/UI callbacks.
        // Serialize them with input and all other event-channel traffic instead
        // of performing socket I/O on the caller. Besides violating Android's
        // main-thread network policy, a synchronous failure tears down the GFX
        // socket and leaves the STV image/font cache partially reconstructed.
        eventRouterThread.enqueue(new Runnable() {
            @Override
            public void run() {
                if (eventChannel == null || reconnectState.isReconnecting())
                    return;
                synchronized (eventChannel) {
                    try {
                        eventChannel.write(SUBTITLE_UPDATE_REPLY_TYPE);
                        eventChannel.write(0);
                        eventChannel.writeShort((short) (14
                                + ((eventData == null) ? 0 : eventData.length)));
                        eventChannel.writeInt(0); // timestamp
                        eventChannel.writeInt(replyCount++);
                        eventChannel.writeInt(0); // pad
                        eventChannel.writeInt(eventFlags);
                        eventChannel.writeInt((int) eventPts);
                        eventChannel.writeInt((int) eventDuration);
                        if (eventData != null) {
                            eventChannel.writeShort((short) eventData.length);
                            eventChannel.write(eventData);
                        } else {
                            eventChannel.writeShort(0);
                        }
                        eventChannel.flush();
                        subtitleCallbackEventCount++;
                        subtitleCallbackByteCount += eventData == null ? 0 : eventData.length;
                    } catch (Exception e) {
                        log.logError("Error sending subtitle callback event", e);
                        eventChannelError();
                    }
                }
            }
        });
    }

    /** Whether SageTV accepted the negotiated legacy subtitle callback path. */
    public boolean isSubtitleCallbackEnabled() {
        return subSupport;
    }

    /** Read the already discovered immutable profile; never re-probe codecs. */
    public String getDiscoveredCodecCapabilitiesForDebug() {
        ConnectionCapabilityProfile profile = capabilityProfile;
        if (profile == null) return "discoveredCapabilityProfileReady=false;";
        return "discoveredCapabilityProfileReady=true;discoveredVideoCodecs=" + profile.videoCodecs()
                + ";discoveredAudioCodecs=" + profile.audioCodecs()
                + ";discoveredPushFormats=" + profile.pushFormats()
                + ";discoveredPullFormats=" + profile.pullFormats() + ";";
    }

    /** Successfully flushed legacy subtitle callback events on the event channel. */
    public long getSubtitleCallbackEventCount() {
        return subtitleCallbackEventCount;
    }

    /** Raw caption payload bytes successfully flushed on the event channel. */
    public long getSubtitleCallbackByteCount() {
        return subtitleCallbackByteCount;
    }

    public void postHotplugEvent(boolean insertion, String devPath, String devDesc) {
        if (eventChannel == null || fsSecurity == HIGH_SECURITY_FS)
            return;
        if (reconnectState.isReconnecting())
            return;
        synchronized (eventChannel) {
            if (encryptEvents && evtEncryptCipher != null) {
                // can't do this while encrypted'
                return;
            }
            try {
                eventChannel
                        .write(insertion ? REMOTE_FS_HOTPLUG_INSERT_EVENT_REPLY_TYPE : REMOTE_FS_HOTPLUG_REMOVE_EVENT_REPLY_TYPE);
                eventChannel.write(0);
                eventChannel.writeShort(4 + devPath.length() + devDesc.length());// 3
                // byte
                // length
                // of
                // the
                // 2
                // strings
                // +
                // count
                eventChannel.writeInt(0); // timestamp
                eventChannel.writeInt(replyCount++);
                eventChannel.writeInt(0); // pad
                eventChannel.writeShort(devPath.length());
                eventChannel.write(devPath.getBytes());
                eventChannel.writeShort(devDesc.length());
                eventChannel.write(devDesc.getBytes());
                eventChannel.flush();
            } catch (Exception e) {
                log.logError("Error w/ event thread", e);
                eventChannelError();
            }
        }
    }

    private void processFSCmd(int cmdType, int len, byte[] cmdData) throws java.io.IOException {
        if (encryptEvents && evtEncryptCipher != null) {
            // can't do this while encrypted'
            return;
        }
        // Filesystem commands should not even be seen in this security mode
        if (fsSecurity == HIGH_SECURITY_FS)
            return;
        // System.out.println("MiniClient processing FS Command: " + cmdType);
        byte[][] strRv = null;
        long longRv = 0;
        int intRv = 0;
        boolean isLongRv = false;
        String pathName;
        java.io.File theFile;
        switch (cmdType) {
            case FSCMD_CREATE_DIRECTORY:
                theFile = new java.io.File(getCmdString(cmdData, 4));
                // Check security
                if (fsSecurity == MED_SECURITY_FS && !theFile.isDirectory()) {
//				if (javax.swing.JOptionPane.showConfirmDialog(null,
//						"<html>Would you like to allow the server to create the local directory:<br>" + theFile + "</html>",
//						"File System Security", javax.swing.JOptionPane.YES_NO_OPTION,
//						javax.swing.JOptionPane.WARNING_MESSAGE) != javax.swing.JOptionPane.YES_OPTION) {
//					intRv = FS_RV_NO_PERMISSIONS;
//				}
                }
                if (intRv == 0)
                    intRv = (theFile.isDirectory() || theFile.mkdirs()) ? FS_RV_SUCCESS : FS_RV_ERROR_UNKNOWN;
                break;
            case FSCMD_GET_FILE_SIZE:
                isLongRv = true;
                longRv = new java.io.File(getCmdString(cmdData, 4)).length();
                break;
            case FSCMD_DELETE_FILE:
                theFile = new java.io.File(getCmdString(cmdData, 4));
                if (!theFile.exists())
                    intRv = FS_RV_PATH_DOES_NOT_EXIST;
                else {
                    // Check security
                    if (fsSecurity == MED_SECURITY_FS) {
//					if (javax.swing.JOptionPane.showConfirmDialog(null,
//							"<html>Would you like to allow the server to delete the local file:<br>" + theFile + "</html>",
//							"File System Security", javax.swing.JOptionPane.YES_NO_OPTION,
//							javax.swing.JOptionPane.WARNING_MESSAGE) != javax.swing.JOptionPane.YES_OPTION) {
//						intRv = FS_RV_NO_PERMISSIONS;
//					}
                    }
                    if (intRv == 0 && !theFile.delete())
                        intRv = FS_RV_ERROR_UNKNOWN;
                }
                break;
            case FSCMD_GET_PATH_ATTRIBUTES:
                theFile = new java.io.File(getCmdString(cmdData, 4));
                if (theFile.isHidden())
                    intRv = intRv | FS_PATH_HIDDEN;
                if (theFile.isFile())
                    intRv = intRv | FS_PATH_FILE;
                if (theFile.isDirectory())
                    intRv = intRv | FS_PATH_DIRECTORY;
                break;
            case FSCMD_GET_PATH_MODIFIED_TIME:
                isLongRv = true;
                longRv = new java.io.File(getCmdString(cmdData, 4)).lastModified();
                break;
            case FSCMD_DIR_LIST:
                theFile = new java.io.File(getCmdString(cmdData, 4));
                String[] list = theFile.list();
                strRv = new byte[(list == null) ? 0 : list.length][];
                for (int i = 0; i < strRv.length; i++)
                    strRv[i] = list[i].getBytes("UTF-8");
                break;
            case FSCMD_LIST_ROOTS:
                java.io.File[] rootFiles = java.io.File.listRoots();
                strRv = new byte[(rootFiles == null) ? 0 : rootFiles.length][];
                for (int i = 0; i < strRv.length; i++)
                    strRv[i] = rootFiles[i].toString().getBytes("UTF-8");
                break;
            case FSCMD_DOWNLOAD_FILE:
            case FSCMD_UPLOAD_FILE:
                int secureID = ((cmdData[4] & 0xFF) << 24) | ((cmdData[5] & 0xFF) << 16) | ((cmdData[6] & 0xFF) << 8)
                        | (cmdData[7] & 0xFF);
                long fileOffset = getCmdLong(cmdData, 8);
                long fileSize = getCmdLong(cmdData, 16);
                pathName = getCmdString(cmdData, 24);
                theFile = new java.io.File(pathName);
                if (cmdType == FSCMD_DOWNLOAD_FILE) {
                    // Make sure we're downloading to a valid file that we can write
                    // to
                    if (theFile.exists() && !theFile.canWrite())
                        intRv = FS_RV_NO_PERMISSIONS;
                    else if (theFile.getParentFile() != null && !theFile.getParentFile().isDirectory())
                        intRv = FS_RV_PATH_DOES_NOT_EXIST;
                    else {
                        // Check security
                        if (fsSecurity == MED_SECURITY_FS) {
//						if (javax.swing.JOptionPane.showConfirmDialog(null,
//								"<html>Would you like to allow the server to download to the local file:<br>" + theFile + "</html>",
//								"File System Security", javax.swing.JOptionPane.YES_NO_OPTION,
//								javax.swing.JOptionPane.WARNING_MESSAGE) != javax.swing.JOptionPane.YES_OPTION) {
//							intRv = FS_RV_NO_PERMISSIONS;
//						}
                        }
                        if (intRv == 0) {
                            // Try to create the pathname
                            try {
                                if (!theFile.createNewFile())
                                    intRv = FS_RV_NO_PERMISSIONS;
                            } catch (java.io.IOException e) {
                                intRv = FS_RV_NO_PERMISSIONS;
                            }
                        }
                    }
                } else {
                    // It's an upload; make sure the file is there and can be read
                    if (!theFile.exists())
                        intRv = FS_RV_PATH_DOES_NOT_EXIST;
                    else if (!theFile.canRead())
                        intRv = FS_RV_NO_PERMISSIONS;
                    else if (fsSecurity == MED_SECURITY_FS) {
//					if (javax.swing.JOptionPane.showConfirmDialog(null,
//							"<html>Would you like to allow the server to upload from the local file:<br>" + theFile + "</html>",
//							"File System Security", javax.swing.JOptionPane.YES_NO_OPTION,
//							javax.swing.JOptionPane.WARNING_MESSAGE) != javax.swing.JOptionPane.YES_OPTION) {
//						intRv = FS_RV_NO_PERMISSIONS;
//					}
                    }
                }
                if (intRv == 0) {
                    intRv = startAsyncFSOperation(cmdType == FSCMD_DOWNLOAD_FILE, secureID, fileOffset, fileSize, theFile);
                }
                break;
        }
        synchronized (eventChannel) {
            eventChannel.write(FS_CMD_TYPE);
            eventChannel.write(0);
            if (strRv != null) {
                // System.out.println("MiniClient returning file list of size "
                // + strRv.length);
                // find the total length
                int totalLen = 0;
                for (int i = 0; i < strRv.length; i++)
                    totalLen += strRv[i].length + 2;
                eventChannel.writeShort(totalLen + 2);// 3 byte length of 0
            } else if (isLongRv) {
                // System.out.println("MiniClient returning 64-bit FS RV of " +
                // longRv);
                eventChannel.writeShort(8);
            } else {
                // System.out.println("MiniClient returning 32-bit FS RV of " +
                // intRv);
                eventChannel.writeShort(4);
            }
            eventChannel.writeInt(0); // timestamp
            eventChannel.writeInt(replyCount++);
            eventChannel.writeInt(0); // pad
            if (strRv != null) {
                eventChannel.writeShort(strRv.length);
                for (int i = 0; i < strRv.length; i++) {
                    eventChannel.writeShort(strRv[i].length);
                    eventChannel.write(strRv[i]);
                }
            } else if (isLongRv)
                eventChannel.writeLong(longRv);
            else
                eventChannel.writeInt(intRv);
            eventChannel.flush();
        }
    }

    // Connects back to the server to initiate a remote FS operation; returns 0
    // if this starts up OK
    private int startAsyncFSOperation(boolean download, int secureID, long fileOffset, long fileSize, java.io.File theFile) {
        log.logDebug("Attempting to connect bak to server on FS channel");
        java.net.Socket sake = null;
        java.io.OutputStream fsOut = null;
        java.io.InputStream fsIn = null;
        java.io.RandomAccessFile raf = null;
        try {
            sake = EstablishServerConnection(2);
            sake.setSoTimeout(30000);
            fsOut = sake.getOutputStream();
            fsIn = sake.getInputStream();
            byte[] secureBytes = new byte[4];
            secureBytes[0] = (byte) ((secureID >> 24) & 0xFF);
            secureBytes[1] = (byte) ((secureID >> 16) & 0xFF);
            secureBytes[2] = (byte) ((secureID >> 8) & 0xFF);
            secureBytes[3] = (byte) (secureID & 0xFF);
            fsOut.write(secureBytes);
            raf = new java.io.RandomAccessFile(theFile, download ? "rw" : "r");
            if (fileOffset > 0)
                raf.seek(fileOffset);
            // Now start the real async operation
            if (!fileTransfers.start(download, sake, fsOut, fsIn, fileSize, raf))
                throw new java.io.IOException("Connection closed before remote FS transfer start");
        } catch (java.io.IOException e) {
            if (raf != null)
                try {
                    raf.close();
                } catch (Exception e1) {
                }
            if (sake != null)
                try {
                    sake.close();
                } catch (Exception e1) {
                }
            if (fsOut != null)
                try {
                    fsOut.close();
                } catch (Exception e1) {
                }
            if (fsIn != null)
                try {
                    fsIn.close();
                } catch (Exception e1) {
                }
            return FS_RV_ERROR_UNKNOWN;
        }
        return FS_RV_SUCCESS;
    }

    private void MediaThread() {
        byte[] cmdbuffer = new byte[65536];

        java.io.OutputStream os = null;
        java.io.DataInputStream is = null;
        while (alive) {
            myMedia = new MediaCmd(client);
            try {
                os = connectionWorkers.mediaSocket().getOutputStream();
                is = new java.io.DataInputStream(connectionWorkers.mediaSocket().getInputStream());
                final MediaTransportDiagnostics transport = connectionDiagnostics.mediaTransport;
                transport.socketOpened(connectionWorkers.mediaSocket());
                while (alive) {
                    byte[] cmd = new byte[4];
                    int command, len;
                    int retval;
                    byte[] retbuf = new byte[16];
                    // Reuse the existing diagnostics preference. No timer or
                    // protocol change; disabled mode keeps readFully unchanged.
                    final boolean observeTransport = client.properties().getBoolean(
                            PrefStore.Keys.automatic_push_stall_diagnostics, true);
                    transport.setEnabled(observeTransport);
                    transport.waitingForHeader();
                    is.readFully(cmd);

                    command = (cmd[0] & 0xFF);
                    len = ((cmd[1] & 0xFF) << 16) | ((cmd[2] & 0xFF) << 8) | (cmd[3] & 0xFF);
                    transport.headerReceived(command, len);
                    connectionDiagnostics.mediaCommand(command);
                    if (cmdbuffer.length < len) {
                        cmdbuffer = new byte[len];
                    }
                    transport.readPayload(is, cmdbuffer, len, observeTransport);
                    int pushBytes = observeTransport && command == MediaCmd.MEDIACMD_PUSHBUFFER && len >= 4
                            ? MediaTransportDiagnostics.firstWord(cmdbuffer) : -1;
                    transport.payloadCompleted(pushBytes);

                    retval = myMedia.ExecuteMediaCommand(command, len, cmdbuffer, retbuf);
                    transport.dispatchCompleted();

                    if (retval > 0) {
                        int pushFree = observeTransport && command == MediaCmd.MEDIACMD_PUSHBUFFER && retval >= 4
                                ? MediaTransportDiagnostics.firstWord(retbuf) : -1;
                        transport.replyStarted(retval, pushFree);
                        os.write(retbuf, 0, retval);
                        os.flush();
                        transport.replyCompleted();
                        connectionDiagnostics.mediaReply(command);
                    }
                    if (command == MediaCmd.MEDIACMD_FLUSH
                            && myMedia.takeRetainedPushRestartReconnect()) {
                        // FLUSH has been fully acknowledged above. Reuse the
                        // negotiated stock reconnect; VideoFrame captures its
                        // own pending seek position and recreates the reader.
                        // No guessed target, private event or MCP dependency.
                        boolean accepted = requestTransportRenegotiationReconnect();
                        PlaybackDebugEventBridge.recordAsyncDetailed(
                                "retained_push_restart_reconnect", null,
                                "accepted=" + accepted + ";serverOwnsPosition=true");
                    }
                    // SageTV closes the old player socket after it receives the DEINIT reply,
                    // then waits for a freshly registered MiniPlayer media socket before it
                    // can load the next file. Do not depend on TCP EOF delivery to wake this
                    // worker: some Fire OS builds leave readFully() blocked long enough for
                    // the server's player-socket wait to time out during a full file switch.
                    if (command == MediaCmd.MEDIACMD_DEINIT) {
                        PlaybackDebugEventBridge.recordAsync("media_socket_recycle_after_deinit", null);
                        break;
                    }
                }
            } catch (Exception e) {
                connectionDiagnostics.mediaTransport.failed();
                log.logError("Error w/ Media Thread", e);
            } finally {
                connectionDiagnostics.mediaTransport.socketClosed();
                try {
                    os.close();
                } catch (Exception e) {
                }
                os = null;
                try {
                    is.close();
                } catch (Exception e) {
                }
                is = null;
                connectionWorkers.closeAndClearMediaSocket();
            }
            if (!alive)
                break;
            try {
                connectionDiagnostics.reconnect("started");
                java.net.Socket reconnectSocket = EstablishServerConnection(1);
                if (!installMediaReconnectSocket(reconnectSocket))
                    break;
                connectionDiagnostics.reconnect("succeeded");
            } catch (Exception e) {
                connectionDiagnostics.reconnect("failed");
                connectionError();
            }
            if (connectionWorkers.mediaSocket() == null) {
                // System.out.println("couldn't connect to media server,
                // retrying in 1 secs.");
                // try{Thread.sleep(1000);}catch(InterruptedException e){}
                connectionError();
            }
        }
    }

    private void connectionError() {
        close();
    }

    private void eventChannelError() {
        if (reconnectState.canReconnect(alive, encryptEvents)) {
            // close the gfx sockets; this'll cause an error in the GFX loop
            // which'll then cause it to do a reconnect
            log.logWarning("Event channel error occurred...closing other sockets to force reconnect...");
            try {
                connectionWorkers.gfxSocket().close();
            } catch (Exception e) {
            }
        } else
            close();
    }

    /**
     * Reuse SageTV's established extender reconnect path after a client-side
     * transport policy changes. This preserves the server UI/watch session and
     * restores media without a private wire command. Stock renderers can keep
     * their cached codec capabilities: callers requiring a changed codec list
     * must use a fresh session instead of relying on this socket reconnect.
     */
    public boolean requestTransportRenegotiationReconnect() {
        if (!reconnectState.canReconnect(alive, encryptEvents))
            return false;
        java.net.Socket socket = connectionWorkers.gfxSocket();
        if (socket == null)
            return false;
        try {
            socket.close();
            return true;
        } catch (Exception error) {
            return false;
        }
    }

    public String getServerName() {
        return msi.address;
    }

    public void addTimerTask(java.util.TimerTask addMe, long delay, long period) {
        if (uiTimer == null)
            uiTimer = new java.util.Timer(true);
        if (period == 0)
            uiTimer.schedule(addMe, delay);
        else
            uiTimer.schedule(addMe, delay, period);
    }

    public MediaCmd getMediaCmd() {
        return myMedia;
    }
    public GFXCMD2 getGfxCmd() {
        return myGfx;
    }

    public boolean hasFontServer() {
        return fontServer;
    }

    public boolean isLocahostConnection() {
        return ("127.0.0.1".equals(msi.address) || "localhost".equals(msi.address));
    }


    public UIRenderer<?> getUiRenderer() {
        return uiRenderer;
    }

    public MiniPlayerPlugin newPlayerPlugin( String urlString) {
        return uiRenderer.newPlayerPlugin(this, urlString);
    }

    public boolean doesUseAdvancedImageCaching() {
        return usesAdvancedImageCaching;
    }

    public boolean isVideoCodecSupported(String codecName)
    {
        return true;
    }
    
    public boolean isAudioCodecSupported(String codecName)
    {
        return true;
    }

    private boolean isMimDirectTransportActive()
    {
        return MimDirectTransportPolicy.isActive(client.getMimDirectTransportMode());
    }
    
}
