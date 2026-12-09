# Optional native continuous transcoding

TRANSPORT-007/008/009 reuse the installed FFmpeg/MIM provider, not a WebView,
Web Client encoder, private MiniClient extension or replacement Sage.jar.
Normal HLS remains the default. Source paths and watched state still come from
stock SageTV. The provider authorizes that source through the public library
boundary and owns exactly one encoded representation, its caption reservation
and file-relative start. Neither HTTP nor WebSocket starts another encoder.

Under Fixed Playback Settings, select the MIM HLS Transcode processing path,
then Transcode Delivery: HLS, Continuous HTTP TS (Experimental), or Continuous
WebSocket TS (Experimental). Delivery is shared with the long-press settings
catalog and requires reconnect. Saved choices survive updates; Reset Transcoding
Settings restores HLS without deleting identities, credentials or server entries.
Only Media3/legacy Exo and their explicit GSY delegates are eligible. An old or
missing provider or unsupported explicit choice is explained/refused, not
reported as a successful requested transport. Ordinary stock modes still work.

## Ownership and recovery

The separately installed provider advertises continuousTsRevision1 and a
connection-lifetime media port. This optional listener uses the configured
caption API bind address, an OS-assigned port, bounded independent socket workers,
8KiB request headers and bounded read/write waits. It is trusted-LAN/VPN HTTP,
not an Internet-facing authenticated web service; do not forward its ports
publicly. A firewall permitting only the original API port needs an explicit
deployment policy before this optional transport can work remotely.

An owned TS pipe feeds a2MiB retained-byte ring, with backpressure rather than
an unbounded recording-sized spool. A single read lease can be replaced only
at an available, already-issued byte offset. HTTP attests the exact producer
epoch and byte start; WebSocket first attests the same closed metadata before
any binary TS payload. Headers/framing never enter the decoder/caption parser.
On an eligible I/O loss the native input may take over through HTTP once at
the number of bytes actually returned to its caller. Wrong identities, invalid
protocol, retired offsets/owners and strict failures are not replay permission.
Normal WS close is explicit; HTTP EOF is checked against the exact owned tail.
Stop/source replacement cancels the producer, byte owner and read leases.

The existing HLS caption observer, real-body counters, current-session clocks,
generation fences and decoder backends wrap this datasource unchanged. Selected
delivery and observed actual delivery are separate diagnostics. A WS request
that takes over HTTP is http_ts_takeover, not a WS qualification PASS.

## Adaptation and qualification boundary

Native continuous adjustment uses the same optional shared MIM buffer-only
controller and qualified in-place encoder control. Stream-switch handover for
this representation is deliberately refused until separately qualified. Off
continues at Maximum; absence of actual in-place support is not evidence that
adaptation works. HLS keeps its existing qualified handover path.

Shared adaptiveStartupRevision1 allows the provider to choose the existing
range-bounded conservative seed and recent safe same-source seek rate. Android
does not duplicate that policy or estimate bandwidth. Plain Fixed remains at
Maximum, older providers retain their existing startup, and every returned
initial rate/ceiling must be acknowledged within the user's range.

Buffered-forward HLS seeking remains independently qualified. The new progressive
TS representation does not claim HLS's retained buffered-seek contract; server-
owned representation replacement remains its safe seek path.
Negotiated responsive TS shares the bounded250ms startup reserve, not HLS
playlist-window clock mapping or completed-playlist refill eligibility.
Compare actual first-frame phases, reserve and failures, not a verifier's discovery/control wall
time or browser timings. Non-Pro physical, constrained-link, old-provider,
caption, Stop and cancellation qualification is recorded by the owning tasks;
local unit/protocol passes alone are not device or WAN certification.
