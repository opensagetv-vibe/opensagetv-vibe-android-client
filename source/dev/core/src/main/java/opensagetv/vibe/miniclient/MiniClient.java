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

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

import java.io.IOException;
import java.util.Date;
import java.util.List;
import java.util.Properties;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;

import opensagetv.vibe.miniclient.events.ConnectedEvent;
import opensagetv.vibe.miniclient.logging.ILogger;
import opensagetv.vibe.miniclient.prefs.PrefStore;

/**
 * MiniClient is the central access point to all things MiniClient.
 */
public class MiniClient
{
    //public static final Logger log = LoggerFactory.getLogger(MiniClient.class);
    public ILogger log;
    public static final String BYTE_CHARSET = "ISO8859_1";

    private final MiniClientOptions options;

    ServerDiscovery serverDiscovery;
    Servers servers;
    Thread connectionThread = null;
    private String MACAddress;
    private volatile MiniClientConnection currentConnection;
    private opensagetv.vibe.miniclient.uibridge.UIRenderer<?> UIRenderer;
    private SageTVLocatorService locatorService;
    private String cryptoFormats;
    private boolean initialized = false;
    private IBus eventBus;
    private ExecutorService backgroundService = null;
    private ServerInfo connectedServer;
    private ImageCache imageCache;
    private volatile String mimDirectTransportMode = MimDirectTransportPolicy.OFF;
    private volatile String continuousPushFormat="";
    public void setContinuousPushFormat(String format){continuousPushFormat=format==null?"":format;}
    public String getContinuousPushFormat(){return continuousPushFormat;}
    private volatile boolean mimDirectSourceAcceptance;
    public interface PlaybackIntentListener { void onCommand(SageCommand command); }
    private volatile PlaybackIntentListener playbackIntentListener;

    public MiniClient(MiniClientOptions options, ILogger logger)
    {
        this.log = logger;
        this.options = options;
        eventBus = options.getBus();
        if (eventBus == null)
        {
            log.logWarning("Using a DeadBus for the event bus, since a bus was not provided in the MiniClientOptions");
            eventBus = DeadBus.INSTANCE;
        }
        this.backgroundService = Executors.newFixedThreadPool(5);
        this.serverDiscovery = new ServerDiscovery();
        this.servers = new Servers(this);
        init();
    }

    public ServerInfo getConnectedServerInfo() {
        return connectedServer;
    }

    public void setMimDirectTransportMode(String mode)
    {
        mimDirectTransportMode = MimDirectTransportPolicy.isActive(mode)
                ? mode : MimDirectTransportPolicy.OFF;
        if (!MimDirectTransportPolicy.TRANSCODE.equals(mimDirectTransportMode))
            mimDirectSourceAcceptance=false;
    }

    /** Hosted source acceptance is negotiated separately from native inventory. */
    public void setMimDirectSourceAcceptance(boolean available) {
        mimDirectSourceAcceptance=available && MimDirectTransportPolicy.TRANSCODE.equals(mimDirectTransportMode);
    }
    public boolean isMimDirectSourceAcceptance() { return mimDirectSourceAcceptance; }
    public void setPlaybackIntentListener(PlaybackIntentListener listener) { playbackIntentListener=listener; }
    public void observePlaybackCommand(SageCommand command) {
        PlaybackIntentListener listener=playbackIntentListener;
        if (listener !=null) listener.onCommand(command);
    }

    public String getMimDirectTransportMode()
    {
        return mimDirectTransportMode;
    }

    /**
     * Returns the Executor Service used for submitting background tasks
     *
     * @return
     */
    public ExecutorService getBackgroundService() {
        return backgroundService;
    }

    public ServerDiscovery getServerDiscovery() {
        return serverDiscovery;
    }

    public Servers getServers() {
        return servers;
    }

    private void init()
    {
        if (initialized)
        {
            destroy();
        }

        options.getCacheDir().mkdirs();
        options.getConfigDir().mkdirs();

        log.logInfo("MiniClient starting on date/time " + new Date());
        log.logInfo("MiniClient cacheDir: " + options.getCacheDir());


        try
        {
            javax.crypto.Cipher.getInstance("RSA");
            cryptoFormats = "RSA,Blowfish,DH,DES";
        }
        catch (Exception e)
        {
            // If we don't do RSA, then we use DH for the key exchange and DES
            // for the secret stuff
            cryptoFormats = "DH,DES";
        }
        log.logInfo("Detecting cryptography support.  Formats " + cryptoFormats);

        initialized = true;
    }

    private void destroy()
    {
        shutdown();
        initialized = false;
    }

    public PrefStore properties()
    {
        return options.getPrefs();
    }

    public MiniClientOptions options()
    {
        return options;
    }

    public IBus eventbus() {
        return eventBus;
    }

    public String getCryptoFormats() {
        return cryptoFormats;
    }

    public String getMACAddress()
    {
        log.logWarning("TODO: Implement getMACAddress()");
        return MACAddress;
    }

    public MiniClientConnection getCurrentConnection() {
        return currentConnection;
    }

    public void setCurrentConnection(MiniClientConnection currentConnection)
    {
        this.currentConnection = currentConnection;
    }

    /**
     * Clear the active connection only when it is still owned by the caller.
     * A superseded connection may finish shutting down after its replacement
     * has connected; it must not disconnect that newer session.
     */
    public synchronized void clearCurrentConnection(MiniClientConnection expectedConnection)
    {
        if (currentConnection == expectedConnection)
            currentConnection = null;
    }

    public boolean isConnected()
    {
        return currentConnection != null && currentConnection.isConnected();
    }

    public opensagetv.vibe.miniclient.uibridge.UIRenderer<?> getUIRenderer() {
        return UIRenderer;
    }

    public void setUIRenderer(opensagetv.vibe.miniclient.uibridge.UIRenderer<?> UIRenderer)
    {
        this.UIRenderer = UIRenderer;
    }

    public void connect(ServerInfo si, MACAddressResolver macAddressResolver) throws IOException
    {
        MiniClientConnection connection = connectConnection(si, macAddressResolver);
        publishConnectedIfCurrent(connection);
    }

    /**
     * Establish a connection without publishing the ConnectedEvent yet.
     * Lifecycle-owned clients use this so a cancelled/stale activity can close
     * its exact connection before any UI subscriber observes it.
     */
    public MiniClientConnection connectConnection(ServerInfo si, MACAddressResolver macAddressResolver) throws IOException
    {
        if (si.isLocatorOnly() || si.forceLocator)
        {
            log.logDebug("Resolving Server Address from GUID " + si);
            String address = SageTVLocatorService.lookupIPForGuid(si.locatorID);
            si = si.clone();
            si.address = address;
            log.logDebug("Server Address Lookup complete " + si);
        }

        this.connectedServer=si;

        if (imageCache!=null)
        {
            imageCache.cleanUp();
        }

        imageCache = new ImageCache(this, log.getLoggerInstance(ImageCache.class));
        MiniClientConnection connection = new MiniClientConnection(this, macAddressResolver.getMACAddress(), si, log.getLoggerInstance(MiniClientConnection.class));
        connection.connect();
        return connection;
    }

    /** Publish connection completion only while the exact connection is current. */
    public boolean publishConnectedIfCurrent(MiniClientConnection connection)
    {
        if (connection == null || currentConnection != connection || !connection.isConnected())
            return false;
        eventbus().post(new ConnectedEvent());
        return true;
    }

    public void closeConnection()
    {
        MiniClientConnection connection = currentConnection;
        if (connection != null)
            connection.close();
        if (imageCache!=null)
        {
            imageCache.cleanUp();
        }
    }

    public void shutdown()
    {
        if (serverDiscovery != null)
        {
            serverDiscovery.shutdown();
        }
        if (backgroundService != null)
        {
            backgroundService.shutdownNow();
        }
        if (currentConnection != null)
        {
            closeConnection();
        }
        if (this.UIRenderer != null)
        {
            this.UIRenderer.close();
            this.UIRenderer = null;
        }
    }

    public MiniPlayerPlugin getPlayer()
    {
        return currentConnection.getMediaCmd().getPlaya();
    }

    public boolean isVideoPlaying()
    {
        return isVideoVisible() && currentConnection.getMediaCmd().getPlaya().getState() == MiniPlayerPlugin.PLAY_STATE;
    }

    public boolean isVideoPaused()
    {
        if(currentConnection.getMediaCmd().getPlaya() != null)
        {
            log.logDebug("isVideoPaused: " + " isVideoVisible: " + isVideoVisible() + " player state:" + currentConnection.getMediaCmd().getPlaya().getState() + " PAUSE: MiniPlayerPlugin.PAUSE_STATE;");
        }

        return isVideoVisible() && currentConnection.getMediaCmd().getPlaya().getState() == MiniPlayerPlugin.PAUSE_STATE;
    }

    public boolean isVideoVisible()
    {
        return currentConnection != null && currentConnection.getMediaCmd() != null && currentConnection.getMediaCmd().getPlaya() != null;
    }

    public void prepareCodecs(List<String> videoCodecs, List<String> audioCodecs, List<String> pushFormats, List<String> pullFormats)
    {
        options.prepareCodecs(videoCodecs, audioCodecs, pushFormats, pullFormats);
    }

    public ImageCache getImageCache()
    {
        return imageCache;
    }

    public boolean isReady()
    {
        return isConnected() && getCurrentConnection().hasEventChannel();
    }
}
