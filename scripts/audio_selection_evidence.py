"""Read-only audio inventory/witness domain for old and owned-transcode clients."""


def audio_track_count(state):
    source = int(state.get('mimDirectSourceAudioCount') or 0)
    return source if source > 0 else int(state.get('audioTrackCount') or 0)


def audio_selection_field(reply):
    domain = reply.get('selectionDomain', 'decoder')
    if domain == 'source':
        return 'mimDirectSourceAudioSelected'
    if domain == 'decoder':
        return 'selectedAudioTrack'
    raise ValueError('Unknown audio selection domain; never guess a track identity')
