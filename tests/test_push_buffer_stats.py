"""Ordinary-Push statistics describe existing load controls, not new tuning."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
JAVA = ROOT / "source/dev/android-shared/src/main/java/opensagetv/vibe/miniclient/android"


class PushBufferStatsTests(unittest.TestCase):
    def test_graph_panel_fits_reserved_monospace_columns_with_viewport_cap(self):
        source = (JAVA / "ActivePlayerProcessOverlay.java").read_text(encoding="utf-8")
        self.assertIn("panel.fixedWidthPx()", source)
        self.assertIn("int desired = fixedWidthPx()", source)
        width = source.split("int fixedWidthPx()", 1)[1].split("private void resizeForDisplay", 1)[0]
        self.assertIn("getDisplayMetrics().widthPixels", width)
        self.assertIn("int desired = dp(900)", width)
        self.assertIn("android.text.Layout.getDesiredWidth", width)
        self.assertIn("screenWidth * 0.65f", width)
        self.assertIn("row.root.getVisibility() == View.VISIBLE", width)
        self.assertIn("root.getPaddingRight() + dp(24)", width)
        self.assertNotIn("widestContentPx", source)
        self.assertIn("view.setGravity(Gravity.START | Gravity.TOP)", source)
        self.assertIn("view.setTextAlignment(View.TEXT_ALIGNMENT_VIEW_START)", source)
        self.assertIn('new TypefaceSpan("monospace")', source)
        self.assertIn("label.setSingleLine(true)", source)
        self.assertIn("label.setTypeface(Typeface.MONOSPACE)", source)
        self.assertIn('new SpannableStringBuilder("CPU - ")', source)
        self.assertIn('name + " - "', source)
        self.assertIn('new SpannableStringBuilder("ACT: ")', source)
        self.assertIn('value.append(" • AVG: ")', source)
        self.assertIn('value.append(" • PEAK: ")', source)
        self.assertIn('new SpannableStringBuilder("Health: ")', source)
        self.assertNotIn('value.append(" / Target: ")', source)
        self.assertIn('PlaybackStatsColumns.durationPair(snapshot.bufferedAheadMs,targetMs)', source)
        self.assertIn('PlaybackStatsColumns.duration(snapshot.bufferedAheadMs)', source)
        self.assertIn('value.append(" • Total: ")', source)
        self.assertIn('activity.update("Network", value,', source)
        self.assertIn('buffer.update("Buffer", value,', source)

    def test_cpu_labels_and_values_share_the_matching_bar_color(self):
        source = (JAVA / "ActivePlayerProcessOverlay.java").read_text(encoding="utf-8")
        cpu = source.split("void updateCpu(", 1)[1].split("private void appendColored", 1)[0]
        for label, metric, color in (("Vibe", "vibePercent", "vibeColor"),
                                     ("Other", "otherPercent", "otherColor")):
            self.assertIn('appendColored(value, new SpannableStringBuilder("' + label + ': ").append(\n'
                          '                        columnValue(ActivePlayerStatsSnapshot.percent(' + metric + '), 1)), ' + color + ');', cpu)
        self.assertIn('new SpannableStringBuilder("CPU - ")', cpu)
        self.assertIn('value.append(" • Total: ")', cpu)
        self.assertIn('1_000, vibe, total, 0xFF42A5F5, 0xFFFFB74D', source)
        self.assertIn('value.append(" • ");', cpu)
        self.assertNotIn('value.append("•', cpu)
        self.assertNotIn('value.append("  •', cpu)

    def test_all_value_fields_reserve_their_unit_columns_in_monospace(self):
        source = (JAVA / "ActivePlayerProcessOverlay.java").read_text(encoding="utf-8")
        for metric in ("activityKbps", "peakActivityKbps"):
            self.assertIn('columnValue(ActivePlayerStatsSnapshot.rate(' + metric + '), 4)', source)
        self.assertNotIn('monospaceValue(PlaybackStatsColumns.bytes(snapshot.bufferBytes))', source)
        self.assertNotIn('columnValue(ActivePlayerStatsSnapshot.bytes(', source)
        self.assertNotIn('"  •  "', source)
        self.assertIn('return monospaceValue(PlaybackStatsColumns.value(formatted, unitColumns))', source)
        self.assertEqual(3, source.count('columnValue(null, 4)'))

    def test_recent_wire_samples_replace_lifetime_push_average(self):
        source = (JAVA / "ActivePlayerProcessOverlay.java").read_text(encoding="utf-8")
        self.assertIn('networkRate.sample(current.bufferEpoch, current.capturedMs,', source)
        self.assertIn('current.mediaBytes >= 0 ? recent : current.reportedActivityKbps', source)
        self.assertIn('networkRate.averageKbps()', source)
        self.assertNotIn('if (current.reportedActivityKbps >= 0) return', source)

    def test_both_exo_backends_report_their_actual_default_push_ceiling(self):
        for relative in ("video/media3/Media3MediaPlayerImpl.java",
                         "video/exoplayer2/Exo2MediaPlayerImpl.java"):
            with self.subTest(backend=relative):
                source = (JAVA / relative).read_text(encoding="utf-8")
                getter = source.split("public long getBufferTargetMillis()", 1)[1].split("public long getConfiguredHttpBufferTargetMillis", 1)[0]
                self.assertNotIn("-1L", getter)
                self.assertIn("bufferTargetMs", getter)
                self.assertIn("PlaybackBufferPolicy.DEFAULT_TARGET_MS", source)
                # The query must not install a different load control or mutate it.
                self.assertNotIn("setLoadControl", getter)
                self.assertNotIn("setBufferDurations", getter)
        media3 = (JAVA / "video/media3/Media3MediaPlayerImpl.java").read_text(encoding="utf-8")
        getter = media3.split("public long getBufferTargetMillis()", 1)[1].split("public long getConfiguredHttpBufferTargetMillis", 1)[0]
        self.assertIn("dvdPushMode ? DvdPushLoadControl.MAX_BUFFER_MS", getter)

    def test_graph_uses_duration_ceiling_and_keeps_free_bytes_in_diagnostics_only(self):
        source = (JAVA / "ActivePlayerProcessOverlay.java").read_text(encoding="utf-8")
        self.assertIn("long targetMs = snapshot.bufferTargetMs", source)
        self.assertIn("snapshot.bufferedAheadMs * 1_000L / targetMs", source)
        self.assertNotIn('" • Free: "', source)
        self.assertNotIn("target unavailable", source)
        snapshot = (JAVA / "ActivePlayerStatsSnapshot.java").read_text(encoding="utf-8")
        self.assertIn("out.bufferBytes = out.push ? top.getBufferLeft() : -1L", snapshot)

    def test_video_bitrate_target_requires_an_owned_transcoding_session(self):
        source = (JAVA / "video/MimDirectSessionClient.java").read_text(encoding="utf-8")
        self.assertIn('qualitySupported=MimDirectTransportPolicy.TRANSCODE.equals(requested)', source)
        self.assertIn('return owner!=null&&qualitySupported?acceptedVideoKbps:0', source)
        overlay = (JAVA / "ActivePlayerProcessOverlay.java").read_text(encoding="utf-8")
        self.assertIn('if (snapshot.videoTargetKbps > 0)', overlay)
        self.assertIn('value.append(" • Bitrate: ")', overlay)
        self.assertIn('PlaybackStatsColumns.bitrateRange(snapshot.videoTargetKbps, snapshot.videoCeilingKbps)', overlay)
        self.assertNotIn('append(snapshot.qualityState)', overlay)

    def test_pro_upgrade_guard_exempts_only_exact_generated_connect_receipt(self):
        source = (ROOT / "scripts/mcp_push_stall_probe_gate.py").read_text(encoding="utf-8")
        self.assertIn("connection_receipt_key='servers/'+server['address']+'/last_connect_time'", source)
        self.assertIn("key!=connection_receipt_key", source)
        self.assertIn("changedConnectionReceiptKeys", source)
        self.assertNotIn("key.startswith('servers/')", source)
        self.assertIn("'client_diagnostics_web/status'", source)
        self.assertNotIn("key.startswith('client_diagnostics_web/')", source)


if __name__ == "__main__":
    unittest.main()
