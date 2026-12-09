"""Optional source-audio routing must not reuse output-track identifiers."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
JAVA = ROOT / 'source/dev/android-shared/src/main/java/opensagetv/vibe/miniclient/android'


class SelectedAudioTransportTests(unittest.TestCase):
    def test_opt_in_is_negotiated_and_copy_preserved(self):
        source = (JAVA / 'video/MimDirectSessionClient.java').read_text(encoding='utf-8')
        self.assertIn('supportsOutputRevision(capabilities.body,"audioSelectionRevision")', source)
        self.assertIn('if(audioSelectionNegotiated&&outputNegotiated)', source)
        self.assertNotIn('audioSelectionNegotiated&&outputNegotiated&&!MimDirectTransportPolicy.COPY.equals(mode)', source)
        self.assertIn('PrefStore.Keys.preferred_audio_language', source)
        self.assertIn('audioIndex=pendingAudioIndex', source)
        self.assertIn('pendingAudioIndex=-2', source)

    def test_menu_uses_source_inventory_not_decoder_groups(self):
        menu = (JAVA / 'ActivePlayerAdjustmentsDialog.java').read_text(encoding='utf-8')
        self.assertIn('stockLabels=media.getServerAudioTrackLabels()', menu)
        self.assertIn('if(source!=null){ids=source.ids;labels=source.labels;}', menu)
        self.assertIn('media.requestServerAudioTrack(active,selected,ids.length)', menu)
        self.assertNotIn('direct.selectSourceAudio(active,ids[selected])', menu)
        self.assertIn('if(media.isDvdSessionPending())', menu)
        self.assertIn('active.setAudioTrack(ids[selected])', menu)
        base = (JAVA / 'video/BaseMediaPlayerImpl.java').read_text(encoding='utf-8')
        self.assertIn('!mimDirectController().audioSelectionPending(this)', base)

    def test_source_inventory_is_bounded_and_validated(self):
        parser = (JAVA / 'video/MimAudioTracks.java').read_text(encoding='utf-8')
        for guard in ('selection.getInt("revision")!=1', 'rows.length()>128',
                      'id<0||id>8191', 'ids[j]==id', 'found?new MimAudioTracks'):
            self.assertIn(guard, parser)

    def test_ijk_pull_menu_exposes_audio_ordinals_without_mutating_player(self):
        source=(JAVA/'video/ijkplayer/IJKMediaPlayerImpl.java').read_text(encoding='utf-8')
        for getter in ('getAudioTrackIds()','getAudioTrackLabels()','getSelectedAudioTrack()'):
            self.assertIn(getter,source)
        inventory=(JAVA/'video/ijkplayer/IjkAudioInventory.java').read_text(encoding='utf-8')
        for guard in ('tracks.length>256','labels.size()==32','i==nativeSelected','ids[i]=i'):
            self.assertIn(guard,inventory)
        self.assertNotIn('selectTrack(',inventory)

    def test_stock_selection_queues_until_cores_single_ordered_seek(self):
        direct = (JAVA / 'video/MimDirectSessionClient.java').read_text(encoding='utf-8')
        queue = direct.split('public boolean queueSourceAudio(',1)[1].split('private volatile String configurationError',1)[0]
        self.assertNotIn('player.seek(',queue)
        self.assertIn('pendingAudioIndex=index',queue)
        helper = (JAVA / 'video/ServerAudioSelection.java').read_text(encoding='utf-8')
        self.assertIn('direct.queueSourceAudio(player, source.ids[ordinal])',helper)
        self.assertIn('direct.usesDecoderAudioTracks(player)', helper)
        self.assertIn('MimDirectTransportPolicy.COPY.equals(activeMode)', direct)
        for relative in ('media3/Media3MediaPlayerImpl.java','exoplayer2/Exo2MediaPlayerImpl.java','ijkplayer/IJKMediaPlayerImpl.java'):
            self.assertIn('ServerAudioSelection.select(this, ordinal)',(JAVA/'video'/relative).read_text(encoding='utf-8'))

    def test_ijk_owned_replacement_eof_does_not_stop_pending_seek(self):
        source=(JAVA/'video/ijkplayer/IJKMediaPlayerImpl.java').read_text(encoding='utf-8')
        completion=source.split('public void onCompletion(',1)[1].split('player.setOnSeekCompleteListener',1)[0]
        self.assertLess(completion.index('mimSeekOutputSuspended && seekPending'),completion.index('stop();'))
        self.assertIn('&& mimDirectController().owns(IJKMediaPlayerImpl.this)',completion)
        self.assertIn('suspendMimDirectSeekOutput(boolean suspended)',source)
        self.assertIn('suspended && player.isPlaying()',source)
        self.assertIn('!suspended && state == PLAY_STATE',source)
        self.assertIn('!mimSeekOutputSuspended && !player.isPlaying()',source)
        self.assertIn('mimSeekOutputSuspended = false;',source.split('protected void releasePlayer()',1)[1])

    def test_legacy_exo_replaces_competing_overrides_and_preserves_subtitles(self):
        for relative in ('media3/Media3MediaPlayerImpl.java','exoplayer2/Exo2MediaPlayerImpl.java'):
            source=(JAVA/'video'/relative).read_text(encoding='utf-8')
            change=source.split('public void changeTrack(',1)[1]
            self.assertLess(change.index('clearOverridesOfType(trackType)'),change.index('parametersBuilder.addOverride(override)'))
            self.assertIn('if (trackType == C.TRACK_TYPE_TEXT)\n                                selectedSubtitleTrack = groupIndex;',change)


if __name__ == '__main__':
    unittest.main()
