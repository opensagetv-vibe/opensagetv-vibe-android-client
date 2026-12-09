# CAST-001: video-only Web-to-Vibe receiver feasibility

2026-12-01. This is a design/boundary result, not an implemented casting
receiver, a Google Cast registration or a successful physical cast.

## Existing implementation

The Android Vibe app has no Cast receiver registration, media-URL launch
activity or authenticated production playback-control listener. The existing
`DiagnosticWebServer` is intentionally read-only: non-GET requests return405,
cross-site requests are restricted and no playback routes exist. Keep that
diagnostic boundary intact. The exported/transitive audit deliberately excludes
Cast and MediaRouter dependencies; their historical presence was not receiver
functionality. MCP/debug broadcasts are testing controls, not a production
casting implementation.

The Web Client's existing AirPlay/Remote Playback picker can select only a
receiver supported by that browser/platform. It cannot turn the installed
Android app into such a receiver. AFTMM/Non-Pro native transport qualification
does not prove AirPlay, Google Cast or Matter Casting support.

## Platform findings

- Apple's Safari media picker targets AirPlay; it does not define a universal
  Fire TV receiver protocol. [Apple media picker documentation](https://developer.apple.com/documentation/webkitjs/adding_an_airplay_button_to_your_safari_media_controls).
- Google Cast separates sender and receiver applications and requires a
  Cast-enabled receiver; Cast Connect is an integration, not an ordinary
  Android activity automatically receiving browser media. [Google Cast overview](https://developers.google.com/cast/docs/overview),
  [Android TV integration](https://developers.google.com/cast/codelabs/cast-connect-atv).
- Amazon's current Matter Casting integration requires both mobile-framework
  and Fire TV content-app integration/commissioning. That is not a JavaScript
  API already provided by the Vibe PWA. [Amazon integration](https://developer.amazon.com/docs/fire-tv/matter-casting-integration),
  [platform overview](https://developer.amazon.com/docs/fire-tv/overview-of-matter-casting).

These are capability boundaries, not evidence that an arbitrary website can
silently launch Vibe on this Non-Pro. No third-party receiver app was installed,
no security policy weakened and no native sender dependency was added.

## Feasible Vibe-specific design

A paired **Play on Vibe** action is feasible independently of universal Cast.
It would be a separately implemented optional production feature:

1. The TV app explicitly opts in and displays a short-lived pairing challenge.
   Bind a confirmed sender to this receiver, SageTV server and user identity;
   provide revocation, expiry and bounded attempts. Do not share Web Basic
   credentials, diagnostics access or an unscoped URL bearer.
2. The authenticated Web server mediates a bounded receiver control channel.
   Prefer receiver-initiated connection custody so browser LAN/CORS restrictions
   do not require a new unauthenticated Android HTTP control port.
3. Permit only authorized SageTV media/airing identities and explicit position
   or live intent. Reject arbitrary paths, URLs, other servers and stale commands.
4. The receiver uses its own stock SageTV client identity and existing Watch,
   clock, transport, captions and player lifecycle. The phone remains a remote
   browser, not a screen mirror or an encoder. Ordinary native playback stays
   independent of the optional Web plugin.
5. Acknowledge exact receiver/source/generation before retiring phone playback;
   bound any transition overlap and preserve the user's configured bitrate range.
   Disconnect, cancellation and duplicate commands must not replay Watch.

Before enablement, implementation would need pair/revoke/auth/source-isolation,
duplicate/Stop/reconnect, stock/no-plugin fallback, actual Non-Pro HDMI A/V,
live/completed seek/caption and both browser sender gates. This feasibility
review does not claim those implementation gates or universal casting passed.
