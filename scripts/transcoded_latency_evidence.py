"""Within-device frame evidence, independent of slow test-control round trips."""


def qualified_target(device_alias, serial, expected_serial, server, task):
    """A separate225 gate must not silently retarget established232 tools."""
    expected=('192.168.10.176' if task in ('TRANSPORT-040','TRANSPORT-042','TRANSPORT-043') else '192.168.10.185' if task=='TRANSPORT-039' else '192.168.10.226' if task=='TRANSPORT-038' else
              '192.168.10.225' if task in ('TRANSPORT-031','TRANSPORT-032','TRANSPORT-033','TRANSPORT-034','TRANSPORT-044') else '192.168.10.232')
    # Same enrolled RX5500/SSH host moved DHCP after the2026-12-08 reboot.
    # Only the new043 scope accepts it; historical/native rows stay exact.
    address_ok=server=='192.168.10.172' if task=='TRANSPORT-045' else server==expected or task=='TRANSPORT-043' and server=='192.168.10.172'
    return device_alias == 'firetv-non-pro' and serial == expected_serial and address_ok


def qualified_processing(task, value):
    return value=='hls' or task in ('TRANSPORT-032','TRANSPORT-038','TRANSPORT-043','TRANSPORT-044') and value=='transcode'


STOCK_TERMINAL_TAIL_MS = 200

def growing_continuation_witness(media_id,old_edge_ms,stock,before,after):
    """Public file clock plus new decoded A/V; never use Push's local epoch."""
    raw=stock.get('rawMediaTimeMs')
    if (stock.get('media',{}).get('mediaFileId')!=media_id
            or type(raw) not in (int,float) or raw<=old_edge_ms+3000
            or after.get('health_isPlaying') is not True
            or after.get('health_playerError')
            or after.get('health_videoRendered',0)<=before.get('health_videoRendered',0)+30
            or after.get('health_audioRendered',0)<=before.get('health_audioRendered',0)+30):
        return None
    return dict(mediaFileId=media_id,previousWriteHeadMs=old_edge_ms,
                rawFilePositionMs=raw,videoFrames=after['health_videoRendered']-before.get('health_videoRendered',0),
                audioFrames=after['health_audioRendered']-before.get('health_audioRendered',0))


def terminal_pause_candidate(state):
    """Stock may pause a completed owned decoder a few milliseconds before EOS."""
    position=state.get('health_playerPositionMs');duration=state.get('health_durationMs')
    return (state.get('health_playbackState')==3 and state.get('health_isPlaying') is False
            and state.get('health_playWhenReady') is False and state.get('health_isLoading') is False
            and type(position) is int and type(duration) is int and duration>0
            and -100<=duration-position<=STOCK_TERMINAL_TAIL_MS
            and state.get('health_videoRendered',0)>0 and state.get('health_audioRendered',0)>0)


def stock_terminal_pause_witness(state,file_ms,duration_ms,events,fence):
    """Distinct from decoder EOS: exact stock clock + current ordered Pause."""
    if not terminal_pause_candidate(state) or not duration_ms>10000 or not duration_ms-1500<=file_ms<=duration_ms+2000:
        raise RuntimeError('No stock terminal-pause boundary')
    current=[e for e in events if e.get('monotonicMs',-1)>=fence]
    pauses=[e for e in current if e.get('event')=='server_pause_command']
    frames=[e for e in current if e.get('event')=='first_video_frame' and e.get('videoRendered',0)>0]
    if not pauses or not frames:raise RuntimeError('No current decoded frame/stock Pause')
    pause,frame=pauses[-1],frames[-1]
    keys=('connectionGeneration','playbackSessionGeneration')
    if (pause['monotonicMs']<frame['monotonicMs'] or any(type(frame.get(k)) is not int or frame[k]<0 or pause.get(k)!=frame[k] for k in keys)
            or abs(pause.get('playerPositionMs',-10000)-state['health_durationMs'])>STOCK_TERMINAL_TAIL_MS
            or any(e.get('event')=='server_openurl_command' and e['monotonicMs']>pause['monotonicMs'] for e in current)):
        raise RuntimeError('Terminal Pause crosses playback ownership or is not at its end')
    return dict(kind='stock_terminal_pause',decoderEnded=False,filePositionMs=file_ms,
                remainingDecoderMs=state['health_durationMs']-state['health_playerPositionMs'],
                frameSequence=frame.get('sequence'),pauseSequence=pause.get('sequence'),
                **{k:frame[k] for k in keys})


def owned_growing_idle(activity, job, media_id):
    """Consumer isolation only; an owned recording is NEVER restart-idle proof."""
    return (type(media_id) is int and media_id > 0 and job.get('recording') is True
            and job.get('mediaFileId') == media_id and job.get('stopSubmitted') is False
            and activity.get('recordingCount') == 1 and activity.get('uiContextCount') == 0
            and activity.get('connectedClientCount') == 0)


def qualified_other_target(server, task, modes):
    if task=='TRANSPORT-044':
        selected=modes.split(',')
        return (server=='192.168.10.225' and bool(modes) and len(selected)==len(set(selected))
                and all(v in ('push','pull','fixed','copy','direct','hls','smb') for v in selected))
    if task=='TRANSPORT-040':
        selected=modes.split(',')
        return (server=='192.168.10.176' and bool(modes) and len(selected)==len(set(selected))
                and all(v in ('push','pull','fixed','copy','direct','hls','smb') for v in selected))
    if task=='TRANSPORT-032':return server=='192.168.10.225' and modes=='fixed'
    if task=='TRANSPORT-037':return server=='192.168.10.226' and modes=='fixed'
    if task=='TRANSPORT-038':return server=='192.168.10.226' and modes in ('fixed','pull,fixed','push,pull,fixed')
    if task=='TRANSPORT-039':
        selected=modes.split(',')
        return (server=='192.168.10.185' and bool(modes) and len(selected)==len(set(selected))
                and all(v in ('push','pull','fixed','copy','direct','hls','smb') for v in selected))
    return task in ('TRANSPORT-027','SETTINGS-006') and server=='192.168.10.232'


def hls_processing_witness(processing, state):
    if state.get('mimDirectNegotiatedMode')!='transcode' or state.get('mimDirectSessionState')!='active_transcode':
        raise RuntimeError('Missing active transcode ownership')
    if processing=='transcode' and state.get('mimHlsProfile')=='off' and not state.get('mimHlsOwned'):
        return 'legacy_direct_not_owned_hls'
    if processing=='hls' and state.get('mimHlsProfile')=='responsive' and state.get('mimHlsOwned') is True:
        return 'responsive_owned_hls'
    raise RuntimeError('Selected processing profile was not observed')


def events_after_checkpoint(events, checkpoint):
    """Persistent traces survive reboot; a monotonic fence alone cannot isolate them.

    Select the exact appended suffix after the independently exported last
    record. Never delete old user diagnostics, guess a wall-clock offset or
    confuse another process/boot's larger monotonic value with a new event.
    Missing/rotated/ambiguous checkpoints fail closed.
    """
    matches=[i for i,e in enumerate(events) if e==checkpoint]
    if len(matches)!=1:raise RuntimeError('Trace append checkpoint missing or ambiguous')
    return events[matches[0]+1:]


def optional_seek_frame_phases(events, after_ms, target_ms):
    """A retained-buffer seek need not emit a new decoder first-frame callback."""
    current=sorted((e for e in events if e.get('monotonicMs',-1)>=after_ms),
                   key=lambda e:(e['monotonicMs'],e.get('sequence',0)))
    frame=next((e for e in current if e.get('event')=='first_video_frame' and e.get('videoRendered',0)>0),None)
    buffered=next((e for e in current if e.get('event')=='direct_hls_buffered_forward_seek'),None)
    if buffered is not None and (frame is None or buffered['monotonicMs']<frame['monotonicMs']):
        proof=buffered_seek_witness(current,target_ms,after_ms)
        by_sequence={e.get('sequence'):e for e in current}
        action=by_sequence[proof['requestSequence']];frame=by_sequence[proof['frameSequence']]
        identity=('connectionGeneration','playbackSessionGeneration')
        if any(type(action.get(k)) is not int or action[k]<0 or frame.get(k)!=action[k] for k in identity):
            raise RuntimeError('Buffered seek frame crosses playback ownership')
        return dict(proof,command='direct_hls_buffered_forward_seek',buffered=True,
                    commandToFrameMs=proof['requestToFrameMs'],
                    **{k:action[k] for k in identity})
    if frame is None:raise RuntimeError('Missing replacement seek frame')
    return dict(path_frame_phases([e for e in current if e['monotonicMs']<=frame['monotonicMs']],after_ms,startup=False),buffered=False)


def path_frame_phases(events, after_ms, *, startup):
    """Frame-callback comparison across native and optional delivery paths.

    The read-only fence precedes the command; requestBracketMs is deliberately
    not claimed as the exact public-API request time. No stale/pending marker
    substitutes for a real new frame; replacement owners must be unambiguous.
    """
    if type(after_ms) is not int or after_ms <= 0:
        raise RuntimeError('Positive same-clock fence required')
    window = sorted((e for e in events if e.get('monotonicMs', -1) >= after_ms),
                    key=lambda e: (e['monotonicMs'], e.get('sequence', 0)))
    command = 'server_openurl_command' if startup else 'server_seek_command'
    actions = [e for e in window if e.get('event') == command]
    if not actions and not startup:
        # Basic Fixed exposes FLUSH, not an absolute client-visible SEEK.
        actions = [e for e in window if e.get('event') == 'server_flush_command']
    if len(actions) != 1:
        raise RuntimeError('Ambiguous/missing current path command')
    action = actions[0]
    identity = ('connectionGeneration', 'playbackSessionGeneration')
    frames = [e for e in window if e.get('event') == 'first_video_frame'
              and e['monotonicMs'] >= action['monotonicMs']
              and e.get('videoRendered', 0) > 0]
    if not frames:
        raise RuntimeError('Missing new rendered-frame callback')
    frame = frames[0]
    if any(type(frame.get(k)) is not int or frame[k] < 0 for k in identity):
        raise RuntimeError('Missing frame ownership')
    middle = [e for e in window if action['monotonicMs'] <= e['monotonicMs'] <= frame['monotonicMs']]
    if startup:
        # OPENURL is captured before replacing/creating the player, so its
        # snapshot can legitimately have no owner or the previously retired one.
        binds = [e for e in middle if e.get('event') in
                 ('server_push_epoch_payload', 'transcode_open_provider_begin', 'push_player_create_after')
                 and all(e.get(k) == frame.get(k) for k in identity)]
        if not binds:
            raise RuntimeError('Startup frame has no fresh preparation/payload owner')
    elif any(frame.get(k) != action.get(k) for k in identity):
        raise RuntimeError('Cross-owner seek frame')
    if any(e.get('event') == 'server_openurl_command' and e is not action for e in middle):
        raise RuntimeError('Superseded by another source')
    return dict(command=action['event'], commandToFrameMs=frame['monotonicMs']-action['monotonicMs'],
                requestBracketMs=action['monotonicMs']-after_ms,
                commandSequence=action.get('sequence'), frameSequence=frame.get('sequence'),
                framePlayerPositionMs=frame.get('playerPositionMs'),
                connectionGeneration=frame['connectionGeneration'],
                playbackSessionGeneration=frame['playbackSessionGeneration'],
                phases=[{k: e[k] for k in ('event', 'monotonicMs', 'detail') if k in e} for e in middle])


def push_startup_phases(events, after_ms):
    """Initial OPENURL/payload/frame, all on the client's monotonic clock.

    The preceding read-only snapshot is an upper-bound request bracket, not
    the server Watch timestamp. OPENURL precedes creation of the new player;
    bind ownership at the actual first payload and rendered frame instead.
    """
    if type(after_ms) is not int or after_ms<=0:raise RuntimeError('Missing positive same-clock startup fence')
    window=sorted((event for event in events if event.get('monotonicMs',-1)>=after_ms),
                  key=lambda event:(event['monotonicMs'],event.get('sequence',0)))
    opened=payload=initial_flush=None
    for event in window:
        kind=event.get('event')
        if kind=='server_openurl_command':
            if opened is not None:raise RuntimeError('Another OPENURL superseded startup')
            opened=event
        elif opened is not None and kind=='server_seek_command':
            raise RuntimeError('Startup crossed a public seek')
        elif opened is not None and kind=='server_flush_command':
            if payload is not None or initial_flush is not None:raise RuntimeError('Startup crossed a replacement FLUSH')
            # Stock opens an empty Push epoch with one initial FLUSH. It is
            # not evidence that a user issued another seek during startup.
            initial_flush=event
        elif opened is not None and kind=='server_push_epoch_payload':
            if payload is not None:raise RuntimeError('Ambiguous initial Push payload')
            payload=event
        elif opened is not None and kind=='first_video_frame':
            if payload is None or event.get('videoRendered',0)<1:
                raise RuntimeError('Startup frame lacks fresh initial payload')
            identity=('connectionGeneration','playbackSessionGeneration')
            if any(type(payload.get(key)) is not int or payload[key]<0 or event.get(key)!=payload[key] for key in identity):
                raise RuntimeError('Startup payload/frame crosses playback owner')
            phase_window=[value for value in window if opened['monotonicMs']<=value['monotonicMs']<=event['monotonicMs']]
            def span(before,after):
                starts=[value['monotonicMs'] for value in phase_window if value.get('event')==before]
                ends=[value['monotonicMs'] for value in phase_window if value.get('event')==after]
                if not starts and not ends:return None
                if len(starts)!=1 or len(ends)!=1 or ends[0]<starts[0]:raise RuntimeError('Ambiguous initial preparation span')
                return ends[0]-starts[0]
            audio=next((value for value in window if value.get('event')=='audio_position_advancing'
                        and payload['monotonicMs']<=value['monotonicMs']<=event['monotonicMs']+5000
                        and all(value.get(key)==payload[key] for key in identity)),None)
            return dict(snapshotToOpenUrlUpperBracketMs=opened['monotonicMs']-after_ms,
                        openUrlToPayloadMs=payload['monotonicMs']-opened['monotonicMs'],
                        payloadToFrameMs=event['monotonicMs']-payload['monotonicMs'],
                        openUrlToFrameMs=event['monotonicMs']-opened['monotonicMs'],
                        openUrlSequence=opened.get('sequence'),payloadSequence=payload.get('sequence'),frameSequence=event.get('sequence'),
                        initialFlushToPayloadMs=payload['monotonicMs']-initial_flush['monotonicMs'] if initial_flush else None,
                        playerCreationMs=span('push_player_create_before','push_player_create_after'),
                        initialLoadMs=span('push_initial_load_before','push_initial_load_after'),
                        videoDecoderInitializationEvents=[value.get('detail','') for value in phase_window if value.get('event')=='video_decoder_initialized'],
                        openUrlToAudioAdvancingMs=audio['monotonicMs']-opened['monotonicMs'] if audio else None,
                        openUrlToAvCallbacksMs=max(event['monotonicMs'],audio['monotonicMs'])-opened['monotonicMs'] if audio else None,
                        connectionGeneration=payload['connectionGeneration'],playbackSessionGeneration=payload['playbackSessionGeneration'])
    raise RuntimeError('Missing initial Push OPENURL/payload/frame witness')


def push_seek_witness(events, after_ms):
    if type(after_ms) is not int or after_ms<=0:raise RuntimeError('Missing positive seek fence')
    flush = None
    payload = None
    for event in sorted(events,key=lambda value:(value.get('monotonicMs',-1),value.get('sequence',0))):
        if event.get('monotonicMs', -1) < after_ms:
            continue
        kind = event.get('event')
        if kind == 'server_flush_command':
            if flush is not None:
                raise RuntimeError('Another FLUSH superseded the required Push frame')
            flush = event
        elif flush is not None and kind == 'server_push_epoch_payload':
            if payload is not None:
                raise RuntimeError('Ambiguous first Push payload for one FLUSH')
            payload = event
        elif flush is not None and kind == 'first_video_frame':
            if payload is None or event.get('videoRendered', 0) < 1:
                raise RuntimeError('No fresh Push payload/rendered frame after FLUSH')
            return dict(flushToFrameMs=event['monotonicMs']-flush['monotonicMs'],
                        payloadToFrameMs=event['monotonicMs']-payload['monotonicMs'],
                        flushSequence=flush.get('sequence'), payloadSequence=payload.get('sequence'),
                        frameSequence=event.get('sequence'))
    raise RuntimeError('Missing current Push FLUSH/payload/frame witness')


def push_seek_phases(events, after_ms):
    """Separate upstream wait from client rendering; never call wall RPC time latency.

    Reuse the strict current-epoch witness first. Missing decoder callbacks mean
    no initialization was observed, not proof of a particular hardware API call.
    """
    witness = push_seek_witness(events, after_ms)
    by_sequence = {event.get('sequence'): event for event in events}
    flush = by_sequence[witness['flushSequence']]
    payload = by_sequence[witness['payloadSequence']]
    frame = by_sequence[witness['frameSequence']]
    identity = ('connectionGeneration', 'playbackSessionGeneration')
    if any(type(flush.get(key)) is not int or flush[key]<0 for key in identity):
        raise RuntimeError('Push phase witness lacks playback ownership')
    for event in (payload, frame):
        if any(event.get(key) != flush.get(key) for key in identity):
            raise RuntimeError('Push phase witness crosses playback ownership')
    window = [event for event in events
              if flush['monotonicMs'] <= event.get('monotonicMs', -1) <= frame['monotonicMs']
              and all(event.get(key) == flush.get(key) for key in identity)]
    preparations = {}
    for kind in ('flush_reprepare_before', 'flush_reprepare_after'):
        values = [event['monotonicMs'] for event in window if event.get('event') == kind]
        if len(values) > 1:
            raise RuntimeError('Ambiguous Push preparation phases')
        preparations[kind] = values[0] if values else None
    before, after = preparations.values()
    if before is not None and after is not None and after < before:
        raise RuntimeError('Out-of-order Push preparation phases')
    return dict(witness,
                flushToPayloadMs=payload['monotonicMs']-flush['monotonicMs'],
                preparationMs=after-before if before is not None and after is not None else None,
                videoDecoderInitializationEvents=[event.get('detail', '') for event in window
                    if event.get('event') == 'video_decoder_initialized'],
                connectionGeneration=flush.get('connectionGeneration'),
                playbackSessionGeneration=flush.get('playbackSessionGeneration'))


def buffered_seek_witness(events, target_ms, after_ms):
    expected = 'requestedMs=' + str(target_ms) + ';presented=false'
    requested = None
    for event in events:
        if event.get('monotonicMs', -1) < after_ms:
            continue
        kind = event.get('event')
        if requested is None:
            if kind == 'direct_hls_buffered_forward_seek' and event.get('detail') == expected:
                requested = event
            continue
        if kind in ('direct_seek_provider_begin', 'direct_hls_buffered_forward_seek'):
            raise RuntimeError('Another seek superseded the required buffered frame')
        if kind == 'direct_seek_first_frame_complete':
            if event.get('videoRendered', 0) < 1:
                raise RuntimeError('No rendered video at the seek frame')
            return {'requestedMs': target_ms,
                    'requestToFrameMs': event['monotonicMs'] - requested['monotonicMs'],
                    'framePlayerPositionMs': event.get('playerPositionMs'),
                    'requestSequence': requested.get('sequence'),
                    'frameSequence': event.get('sequence')}
    raise RuntimeError('Missing current buffered-seek first-frame witness')
