from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
CONNECTION = ROOT / "source/dev/core/src/main/java/opensagetv/vibe/miniclient/MiniClientConnection.java"
WORKER_OWNER = ROOT / "source/dev/core/src/main/java/opensagetv/vibe/miniclient/ConnectionWorkerOwner.java"
EVENT_ROUTER = ROOT / "source/dev/core/src/main/java/opensagetv/vibe/miniclient/ConnectionEventRouter.java"
GFX_EXCHANGE = ROOT / "source/dev/core/src/main/java/opensagetv/vibe/miniclient/GfxFrameExchange.java"
FILE_TRANSFERS = ROOT / "source/dev/core/src/main/java/opensagetv/vibe/miniclient/ConnectionFileTransferOwner.java"
RECONNECT_STATE = ROOT / "source/dev/core/src/main/java/opensagetv/vibe/miniclient/ConnectionReconnectState.java"
PROTOCOL_STREAMS = ROOT / "source/dev/core/src/main/java/opensagetv/vibe/miniclient/ConnectionProtocolStreams.java"
GFX = ROOT / "source/dev/core/src/main/java/opensagetv/vibe/miniclient/GFXCMD2.java"
GFX_LIFECYCLE = ROOT / "source/dev/core/src/main/java/opensagetv/vibe/miniclient/GfxLifecycleFrameCommands.java"
GFX_DRAWING = ROOT / "source/dev/core/src/main/java/opensagetv/vibe/miniclient/GfxDrawingCommands.java"
GFX_SURFACE_VIDEO = ROOT / "source/dev/core/src/main/java/opensagetv/vibe/miniclient/GfxSurfaceVideoCommands.java"
GFX_FONT = ROOT / "source/dev/core/src/main/java/opensagetv/vibe/miniclient/GfxFontCommands.java"
GFX_TRANSFORM = ROOT / "source/dev/core/src/main/java/opensagetv/vibe/miniclient/GfxTransformBatchCommands.java"
GFX_IMAGE = ROOT / "source/dev/core/src/main/java/opensagetv/vibe/miniclient/GfxImageCacheCommands.java"
GFX_IMAGE_RECOVERY = ROOT / "source/dev/core/src/main/java/opensagetv/vibe/miniclient/GfxImageAllocationRecovery.java"
IMAGE_CACHE = ROOT / "source/dev/core/src/main/java/opensagetv/vibe/miniclient/ImageCache.java"
OPENGL_RENDERER = ROOT / "source/dev/android-shared/src/main/java/opensagetv/vibe/miniclient/android/opengl/OpenGLRenderer.java"
OPENGL_TEXTURE = ROOT / "source/dev/android-shared/src/main/java/opensagetv/vibe/miniclient/android/opengl/OpenGLTexture.java"
GDX_RENDERER = ROOT / "source/dev/android-shared/src/main/java/opensagetv/vibe/miniclient/android/gdx/MiniClientGDXRenderer.java"
MEDIA = ROOT / "source/dev/core/src/main/java/opensagetv/vibe/miniclient/MediaCmd.java"
MEDIA3 = ROOT / "source/dev/android-shared/src/main/java/opensagetv/vibe/miniclient/android/video/media3/Media3MediaPlayerImpl.java"
EXO2 = ROOT / "source/dev/android-shared/src/main/java/opensagetv/vibe/miniclient/android/video/exoplayer2/Exo2MediaPlayerImpl.java"
LIFECYCLE = ROOT / "source/dev/android-shared/src/main/java/opensagetv/vibe/miniclient/android/UIActivityLifeCycleHandler.java"
DOC = ROOT / "docs/CONNECTION_PROTOCOL_LIFECYCLE.md"


def assert_in_order(testcase, text, *needles):
    cursor = -1
    for needle in needles:
        location = text.find(needle, cursor + 1)
        testcase.assertNotEqual(location, -1, f"missing ordering marker: {needle}")
        testcase.assertGreater(location, cursor, f"out-of-order marker: {needle}")
        cursor = location


class ConnectionProtocolCharacterizationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.connection = CONNECTION.read_text(encoding="utf-8")
        cls.worker_owner = WORKER_OWNER.read_text(encoding="utf-8")
        cls.event_router = EVENT_ROUTER.read_text(encoding="utf-8")
        cls.gfx_exchange = GFX_EXCHANGE.read_text(encoding="utf-8")
        cls.file_transfers = FILE_TRANSFERS.read_text(encoding="utf-8")
        cls.reconnect_state = RECONNECT_STATE.read_text(encoding="utf-8")
        cls.protocol_streams = PROTOCOL_STREAMS.read_text(encoding="utf-8")
        cls.gfx = GFX.read_text(encoding="utf-8")
        cls.gfx_lifecycle = GFX_LIFECYCLE.read_text(encoding="utf-8")
        cls.gfx_drawing = GFX_DRAWING.read_text(encoding="utf-8")
        cls.gfx_surface_video = GFX_SURFACE_VIDEO.read_text(encoding="utf-8")
        cls.gfx_font = GFX_FONT.read_text(encoding="utf-8")
        cls.gfx_transform = GFX_TRANSFORM.read_text(encoding="utf-8")
        cls.gfx_image = GFX_IMAGE.read_text(encoding="utf-8")
        cls.gfx_image_recovery = GFX_IMAGE_RECOVERY.read_text(encoding="utf-8")
        cls.image_cache = IMAGE_CACHE.read_text(encoding="utf-8")
        cls.opengl_renderer = OPENGL_RENDERER.read_text(encoding="utf-8")
        cls.opengl_texture = OPENGL_TEXTURE.read_text(encoding="utf-8")
        cls.gdx_renderer = GDX_RENDERER.read_text(encoding="utf-8")
        cls.media = MEDIA.read_text(encoding="utf-8")
        cls.media3 = MEDIA3.read_text(encoding="utf-8")
        cls.exo2 = EXO2.read_text(encoding="utf-8")
        cls.lifecycle = LIFECYCLE.read_text(encoding="utf-8")
        cls.doc = DOC.read_text(encoding="utf-8")

    def test_connection_starts_media_before_gfx(self):
        connect = self.connection[
            self.connection.index("public void connect()") :
            self.connection.index("private void discoverCodecSupport()")
        ]
        assert_in_order(
            self,
            connect,
            "connectionWorkers.setMediaSocket(EstablishServerConnection(1))",
            "connectionWorkers.setGfxSocket(EstablishServerConnection(0))",
            "alive = true",
            "client.setCurrentConnection(this)",
            'new Thread("Media-"',
            "connectionWorkers.awaitMediaWorkerStarted(2000L)",
            'connectionDiagnostics.lifecycle("media_before_gfx_ready")',
            'new Thread("GFX-"',
        )
        self.assertNotIn("Thread.sleep(100)", connect)
        self.assertIn("mediaWorkerStarted.countDown()", self.worker_owner)

    def test_physical_ordering_gate_forces_home_close_policy(self):
        script = (ROOT / "scripts/mcp_connection_order_test.py").read_text(encoding="utf-8")
        self.assertIn('"keep_session_in_background": False', script)

    def test_gfx_framing_precedes_serial_dispatch(self):
        assert_in_order(
            self,
            self.connection,
            'new ConnectionEventRouter("EVTRouter"',
            "eventRouterThread.start()",
            "protocolStreams.open(connectionWorkers.gfxSocket())",
            'new Thread("GFXRead")',
            "myStream.readFully(gfxCmds)",
            "myStream.readFully(cmdbuffer, 0, len)",
            "gfxFrames.publish(gfxCmds, cmdbuffer",
            "GfxFrameExchange.Frame frame = gfxFrames.awaitFrame()",
            "cmd = frame.header",
            "myGfx.ExecuteGFXCommand",
            "gfxFrames.complete(frame)",
        )
        self.assertIn("while (pending != null)", self.gfx_exchange)
        self.assertIn("pending != frame", self.gfx_exchange)

    def test_event_writer_and_reconnect_contract_is_recorded(self):
        self.assertIn("new ArrayBlockingQueue<Runnable>(100)", self.event_router)
        self.assertIn("synchronized (eventChannel)", self.connection)
        self.assertIn("if (dispatchState.shouldDispatch())", self.event_router)
        self.assertIn("queue.take()", self.event_router)
        self.assertIn("command == GFXCMD_MEDIA_RECONNECT", self.connection)
        self.assertIn("installGfxReconnectSocket(reconnectSocket)", self.connection)
        self.assertIn("reconnectState.canReconnect(alive, encryptEvents)", self.connection)
        self.assertIn("return allowed && alive && firstFrameStarted && !encryptedEvents", self.reconnect_state)
        self.assertIn("return !reconnecting", self.reconnect_state)
        self.assertIn("protocolStreams.close()", self.connection)

    def test_stock_server_gfx_reconnect_has_a_bounded_acceptance_retry(self):
        reconnect = self.connection.split(
            "private java.net.Socket establishGfxReconnectSocket()", 1
        )[1].split("public void connect()", 1)[0]
        self.assertIn("final long[] delaysMs = { 0L, 150L, 350L };", reconnect)
        self.assertIn("if (!alive)", reconnect)
        self.assertIn("Thread.sleep(delaysMs[attempt])", reconnect)
        self.assertIn("Thread.currentThread().interrupt()", reconnect)
        self.assertIn("EstablishServerConnection(5)", reconnect)
        self.assertIn(
            "java.net.Socket reconnectSocket = establishGfxReconnectSocket();",
            self.connection,
        )

    def test_debug_build_can_force_the_first_reconnect_rejection_through_retry(self):
        self.assertIn("testGfxReconnectAttemptsToReject.compareAndSet(1, 0)", self.connection)
        rejection = self.connection.index(
            "testGfxReconnectAttemptsToReject.compareAndSet(1, 0)"
        )
        establish = self.connection.index("EstablishServerConnection(5)", rejection)
        self.assertLess(rejection, establish)
        self.assertIn('reconnect("test_first_attempt_rejected")', self.connection)
        debug_commands = (
            ROOT
            / "source/dev/android-tv/src/debug/java/opensagetv/vibe/miniclient/android/tv/debug/DebugSessionCommands.java"
        ).read_text(encoding="utf-8")
        self.assertIn('"reject_reconnect_attempts"', debug_commands)
        self.assertIn('"armGfxReconnectRejectForTest"', debug_commands)

    def test_interrupted_gfx_command_is_discarded_after_reconnect(self):
        reader = self.connection.split('new Thread("GFXRead")', 1)[1].split(
            'connectionWorkers.retainGfxRead(gfxReadThread)', 1
        )[0]
        self.assertIn('myStream.readFully(cmdbuffer, 0, len)', reader)
        assert_in_order(
            self,
            reader,
            'connectionDiagnostics.reconnect("succeeded")',
            'reconnectState.finish();',
            'continue;',
            'gfxFrames.publish(gfxCmds, cmdbuffer',
        )

    def test_debug_only_gfx_fault_closes_only_the_scoped_graphics_socket(self):
        debug_root = ROOT / "source/dev/android-tv/src/debug/java/opensagetv/vibe/miniclient/android/tv/debug"
        receiver = (debug_root / "DevTestReceiver.java").read_text(encoding="utf-8")
        session = (debug_root / "DebugSessionCommands.java").read_text(encoding="utf-8")
        release_root = ROOT / "source/dev/android-tv/src/main/java"
        self.assertIn('"gfx_read_fault".equals(op)', receiver)
        self.assertIn('"close_gfx_socket".equals(clean(intent.getStringExtra("confirm")))', session)
        self.assertIn('expectedServer.equals(server.address)', session)
        self.assertIn('Socket socket = (Socket) gfxSocket.invoke(workers)', session)
        self.assertIn('socket.close();', session)
        self.assertNotIn('gfx_read_fault', self.connection)
        self.assertFalse(any('gfx_read_fault' in path.read_text(encoding="utf-8")
                             for path in release_root.rglob("*.java")))

    def test_live_opengl_context_loss_uses_bounded_fresh_session(self):
        debug_root = ROOT / "source/dev/android-tv/src/debug/java/opensagetv/vibe/miniclient/android/tv/debug"
        receiver = (debug_root / "DevTestReceiver.java").read_text(encoding="utf-8")
        session = (debug_root / "DebugSessionCommands.java").read_text(encoding="utf-8")
        self.assertIn("if (surfaceCreated && client.getCurrentConnection() != null", self.opengl_renderer)
        self.assertIn("activity.requestGraphicsContextRecovery()", self.opengl_renderer)
        self.assertIn("GRAPHICS_RECOVERY_COOLDOWN_MS", self.lifecycle)
        self.assertIn("pendingReplacementActivity = replacement", self.lifecycle)
        self.assertIn("pendingReplacementActivity == null", self.lifecycle)
        self.assertIn('"gfx_context_recreated".equals(op)', receiver)
        self.assertIn('"recreate_gfx_context".equals(clean(intent.getStringExtra("confirm")))', session)
        self.assertIn("expectedServer.equals(server.address)", session)
        self.assertNotIn("gfx_context_recreated", self.connection)

    def test_image_allocation_recovery_is_single_attempt_and_fail_open_is_forbidden(self):
        self.assertIn("catch (OutOfMemoryError firstFailure)", self.gfx_image_recovery)
        self.assertEqual(2, self.gfx_image_recovery.count("allocation.allocate()"))
        self.assertIn("throw firstFailure", self.gfx_image_recovery)
        self.assertIn("throw terminalFailure", self.gfx_image_recovery)
        self.assertIn("evictOldestDisposableImage()", self.gfx_image)
        self.assertIn("activeConnection != null && activeConnection.isConnected()", self.image_cache)
        self.assertIn("long requestedBytes = imageBytes(width, height)", self.image_cache)
        self.assertIn("closeQuietly(oldInput)", self.protocol_streams)
        self.assertIn("closeQuietly(oldOutput)", self.protocol_streams)

    def test_texture_unload_is_renderer_owned_and_deferred_behind_queued_draws(self):
        unload = self.image_cache[
            self.image_cache.index("public void unloadImage(int handle)") :
            self.image_cache.index("public java.io.File getCachedImageFile", self.image_cache.index("public void unloadImage(int handle)"))
        ]
        self.assertNotIn("bi.dispose()", unload)
        self.assertIn("client.getUIRenderer().unloadImage(handle, bi)", unload)

        for renderer in (self.opengl_renderer, self.gdx_renderer):
            unload_start = renderer.index("public void unloadImage(")
            renderer_unload = renderer[unload_start:unload_start + 1600]
            assert_in_order(self, renderer_unload, "invokeLater(new Runnable()", "public void run()", "bi.dispose()")

            invoke_start = renderer.index("public void invokeLater(Runnable runnable)")
            invoke_end = renderer.index("@Override", invoke_start + 1)
            invoke = renderer[invoke_start:invoke_end]
            self.assertIn("synchronized (renderQueue)", invoke)
            self.assertIn("frameQueue.add(runnable)", invoke)

    def test_missing_texture_uses_stock_unload_then_repaint_protocol(self):
        draw = self.gfx_drawing.split("case GFXCMD2.GFXCMD_DRAWTEXTURED:", 1)[1].split(
            "case GFXCMD2.GFXCMD_DRAWLINE:", 1
        )[0]
        assert_in_order(
            self,
            draw,
            "client.getImageCache().get(handle)",
            "if (image == null)",
            "client.getImageCache().reportMissingDraw(handle)",
            "renderer.drawTexture(",
        )
        flip = self.gfx_lifecycle.split("case GFXCMD2.GFXCMD_FLIPBUFFER:", 1)[1].split(
            "case GFXCMD2.GFXCMD_STARTFRAME:", 1
        )[0]
        assert_in_order(self, flip, "renderer.flipBuffer()", "flushMissingDrawRepaint()")
        self.assertIn("activeConnection.postImageUnload(handle)", self.image_cache)
        self.assertIn("activeConnection.postRepaintEvent(0, 0, size.width, size.height)", self.image_cache)
        self.assertIn("eventChannel.write(IMAGE_UNLOAD_REPLY_TYPE)", self.connection)
        self.assertIn("eventChannel.write(UI_REPAINT_EVENT_REPLY_TYPE)", self.connection)

    def test_glyph_atlas_is_excluded_from_every_persistent_cache_boundary(self):
        for start,end in (("public java.io.File getCachedImageFile(String resourceID, boolean verify)","public void saveCacheData"),
                          ("public void saveCacheData", "public String getOfflineCacheList"),
                          ("public String getOfflineCacheList", "public void cleanupOfflineCache")):
            body=self.image_cache.split(start,1)[1].split(end,1)[0]
            self.assertIn("OfflineImageCachePolicy.mayPersist(",body)
        gfx=GFX_IMAGE.read_text(encoding='utf-8')
        self.assertIn('java.io.File.createTempFile("stv", "img")',gfx)
        self.assertIn("renderer.registerTexture(img)",gfx)

    def test_resume_repaint_uses_ordered_event_router(self):
        repaint = self.connection[
            self.connection.index("public void postRepaintEvent") :
            self.connection.index("public void postImageUnload")
        ]
        assert_in_order(
            self,
            repaint,
            "eventRouterThread == null || eventRouterThread.queue == null",
            "eventRouterThread.enqueue(new Runnable()",
            "synchronized (eventChannel)",
            "eventChannel.write(UI_REPAINT_EVENT_REPLY_TYPE)",
            "eventChannel.flush()",
        )
        self.assertIn("Activity resume can request a repaint from Android's main thread", repaint)

    def test_private_commissioning_and_runtime_seek_events_are_removed(self):
        self.assertNotIn("VIBE_WATCH_FILE_EVENT_REPLY_TYPE = 230", self.connection)
        self.assertNotIn("VIBE_WATCH_FILE_FROM_BEGINNING_EVENT_REPLY_TYPE = 232", self.connection)
        self.assertNotIn("VIBE_CHANNEL_SET_EVENT_REPLY_TYPE = 231", self.connection)
        self.assertNotIn("VIBE_SEEK_EVENT_REPLY_TYPE = 233", self.connection)
        self.assertNotIn("postVibeWatchFileEvent(String serverPath)", self.connection)
        self.assertNotIn("postVibeChannelSetEvent(String channel)", self.connection)
        self.assertNotIn("postVibeSeekEvent(final long targetMs)", self.connection)

    def test_server_channel_acknowledgement_remains_for_media_identity(self):
        self.assertIn("lastOpenChannel", self.media)
        self.assertIn("mediaContext.getChannelHint()", self.media)

    def test_close_unblocks_workers_without_clearing_a_newer_connection(self):
        close = self.connection[
            self.connection.index("public synchronized void close()") :
            self.connection.index("private void GFXThread()")
        ]
        assert_in_order(
            self,
            close,
            "alive = false",
            "client.clearCurrentConnection(this)",
            "uiTimer.cancel()",
            "connectionWorkers.closeGfxSocket()",
            "oldGfx.close()",
            "connectionWorkers.closeMediaSocket()",
            "connectionWorkers.interruptEventRouter()",
            "connectionWorkers.awaitStopped",
        )
        self.assertIn("if (!connectionWorkers.beginClose())", close)
        self.assertNotIn("private volatile java.net.Socket gfxSocket", self.connection)
        self.assertNotIn("private volatile java.net.Socket mediaSocket", self.connection)
        self.assertIn("private volatile Socket gfxSocket", self.worker_owner)
        self.assertIn("private volatile Socket mediaSocket", self.worker_owner)
        self.assertIn("worker == current", self.worker_owner)
        self.assertIn("deadline - System.nanoTime()", self.worker_owner)

    def test_reconnect_sockets_cannot_be_installed_after_shutdown(self):
        self.assertIn("private volatile boolean alive", self.connection)
        self.assertIn("private synchronized boolean installGfxReconnectSocket", self.connection)
        self.assertIn("private synchronized boolean installMediaReconnectSocket", self.connection)
        self.assertIn("if (!alive)", self.connection)
        self.assertIn("closeQuietly(socket)", self.connection)

    def test_remote_file_transfers_are_connection_owned(self):
        self.assertIn("fileTransfers.start", self.connection)
        self.assertIn("fileTransfers.close()", self.connection)
        self.assertIn('"SageTV-FS-Xfer-"', self.file_transfers)
        self.assertIn("active.remove(this)", self.file_transfers)
        self.assertIn("transfer.closeResources()", self.file_transfers)
        self.assertNotIn("private void asyncFSXfer", self.connection)

    def test_dvd_stream_selection_always_replies_and_runs_on_player_thread(self):
        dvd_streams = self.media[
            self.media.index("case MEDIACMD_DVD_STREAMS:") :
            self.media.index("default:", self.media.index("case MEDIACMD_DVD_STREAMS:"))
        ]
        self.assertIn("writeInt(streamResult, retbuf, 0)", dvd_streams)
        self.assertIn("return 4", dvd_streams)
        self.assertNotIn("return 0", dvd_streams)
        for player in (self.media3, self.exo2):
            audio = player[player.index("public void setAudioTrack") : player.index("public synchronized void flush")]
            self.assertIn("context.runOnUiThread", audio)
            subtitle = player[player.index("public void setSubtitleTrack") : player.index("public int getSelectedSubtitleTrack")]
            self.assertIn("context.runOnUiThread", subtitle)

    def test_media_state_url_capability_and_legacy_fallback_are_explicit(self):
        self.assertIn('"MEDIA_STATE_URL".equals(propName)', self.connection)
        self.assertIn('propVal = "TRUE";', self.connection)
        self.assertIn("MediaUrlContext.parse(urlString, legacyActive)", self.media)
        self.assertIn("mediaContext.getMajorTypeHint()", self.media)
        self.assertIn("mediaContext.getBufferSize()", self.media)
        self.assertIn("boolean isActive = mediaContext.isActive();", self.media)

    def test_unknown_properties_are_fail_safe(self):
        self.assertIn("unsupportedGetPropertyValue(propName)", self.connection)
        self.assertIn("unsupportedSetPropertyResult(propName)", self.connection)
        self.assertIn("return \"\";", self.connection)
        self.assertIn("Ignoring unsupported SetProperty", self.connection)

    def test_lifecycle_connect_and_pause_sequence_is_preserved(self):
        assert_in_order(
            self,
            self.lifecycle,
            "mgr = activityCallback.createUIRenderer(this)",
            "miniClientView = activityCallback.createAndConfigureUIView(this)",
            "startMiniClient(si)",
            "connectionExecutor.submit",
            "client.connectConnection(si, UIActivityLifeCycleHandler.this)",
            "isConnectionTaskActive(generation)",
            "client.publishConnectedIfCurrent(connection)",
        )
        self.assertIn("Executors.newSingleThreadExecutor", self.lifecycle)
        self.assertIn('new Thread(runnable, "ANDROID-MINICLIENT")', self.lifecycle)
        self.assertIn("connectionFuture.cancel(true)", self.lifecycle)
        pause = self.lifecycle[
            self.lifecycle.index("public void onPause(Activity activity)") :
            self.lifecycle.index("public void onCreate(Activity activity)")
        ]
        assert_in_order(
            self,
            pause,
            "client.eventbus().unregister(this)",
            ".getPlaya().pause()",
            "EventRouter.postCommand(client, SageCommand.STOP)",
            "cancelConnectionTask(false)",
            "client.closeConnection()",
            "finish()",
        )

        destroy = self.lifecycle[
            self.lifecycle.index("public void onDestroy()") :
            self.lifecycle.index("public void setConnectingIsVisible")
        ]
        assert_in_order(
            self,
            destroy,
            "cancelConnectionTask(true)",
            "client.closeConnection()",
        )

    def test_gfx_dispatch_remains_serial_and_renderer_owned(self):
        self.assertIn("public int ExecuteGFXCommand", self.gfx)
        self.assertIn("lifecycleFrameCommands.execute(cmd, hasret)", self.gfx)
        self.assertIn("renderer.startFrame()", self.gfx_lifecycle)
        self.assertIn("renderer.flipBuffer()", self.gfx_lifecycle)
        self.assertIn("drawingCommands.execute(cmd, len, cmddata)", self.gfx)
        self.assertIn("renderer.drawTexture", self.gfx_drawing)
        self.assertIn("registerImageAccess(handle)", self.gfx_drawing)
        self.assertIn("surfaceVideoCommands.execute(cmd, len, cmddata, hasret)", self.gfx)
        self.assertIn("renderer.setVideoBounds", self.gfx_surface_video)
        self.assertIn("fontCommands.execute(cmd, len, cmddata)", self.gfx)
        self.assertIn("saveCacheData", self.gfx_font)
        self.assertIn("transformBatchCommands.execute(cmd, len, cmddata)", self.gfx)
        self.assertIn("GFXCMD_PUSHTRANSFORM", self.gfx_transform)
        self.assertIn("imageCacheCommands.execute(cmd, len, cmddata, hasret)", self.gfx)
        self.assertIn("lastImageResourceID", self.gfx_image)
        self.assertIn("postOfflineCacheChange", self.gfx_image)
        self.assertNotIn("new Thread", self.gfx)

    def test_large_channel_logos_keep_logical_coordinates_with_smaller_gl_textures(self):
        self.assertIn("CHANNEL_LOGO_MAX_TEXTURE_EDGE = 256", self.opengl_renderer)
        self.assertIn("isChannelLogoCacheFile(file)", self.opengl_renderer)
        self.assertIn("options.inSampleSize = sampleSize", self.opengl_renderer)
        self.assertIn(
            "new ImageHolder<>(t, sourceWidth, sourceHeight)",
            self.opengl_renderer,
        )
        self.assertIn("private final int logicalWidth", self.opengl_texture)
        self.assertIn("(float) sx / (float) logicalWidth", self.opengl_texture)
        self.assertIn("(float) sy / (float) logicalHeight", self.opengl_texture)
        self.assertIn(
            "getLong(PrefStore.Keys.image_cache_size_mb, 128)",
            self.image_cache,
        )

    def test_document_records_migration_boundaries(self):
        for term in (
            "Startup sequence",
            "Command and reply ordering",
            "Reconnect behavior",
            "Teardown behavior and known gaps",
            "Required extraction order",
            "host-only characterization",
        ):
            self.assertIn(term, self.doc)


if __name__ == "__main__":
    unittest.main()
