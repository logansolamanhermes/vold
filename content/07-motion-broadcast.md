---
title: Motion & Broadcast
updated: v1.0
file: 07-motion-broadcast.md
---
# MOTION & BROADCAST

For digital promos, social reels, and investor pitch decks. Motion in this system is not animation; it is instrumentation — the visible behaviour of a device that is always measuring.

<div class="indexbar"><span>BROADCAST SPEC</span><span class="fill"></span><span>X-AXIS FRICTION · Z-DEPTH</span></div>

## THE INDEX GLIDE

Broadcast Index Bar tick-marks move continuously along the X-axis, decelerating smoothly without ever coming to a complete stop — the telemetry never rests while the wearer is on the ridge.

<figure>
  <div class="figslot" data-asset="index-glide-storyboard.svg" data-ref="Fig 07.1" data-size="1600 × 700">
    Six-frame storyboard, tick-mark positions, easing curve overlay.
  </div>
  <figcaption><span class="fig-no">Fig 07.1</span><span>Index-glide storyboard with friction curve. Slot: <code>index-glide-storyboard.svg</code></span></figcaption>
</figure>

### Physics

| Property | Value |
| --- | --- |
| Axis | X only. Never Y, never diagonal. |
| Easing | `cubic-bezier(0.22, 0.61, 0.36, 1)` — friction, not spring |
| Minimum velocity | 4% of cruise; never 0 |
| Cruise duration | 2.4 s per screen width |
| Loop | Seamless; no visible reset frame |
| Tick-mark weight | 2 pt, Signal Orange, no glow |

<pre><code>@keyframes indexGlide {
  from { transform: translateX(0); }
  to   { transform: translateX(-50%); }
}
.glide { animation: indexGlide 4.8s cubic-bezier(.22,.61,.36,1) infinite; }</code></pre>

<div class="note"><span class="notelabel">Never ease-out to a stop</span>
<p>A stop implies the measurement is complete. The measurement is never complete. Decelerate into the next loop, not into stillness.</p></div>

## MAPPING TRANSITIONS

Video cuts softly tile across the screen like unfolding topographic trail maps. Each cut is a survey panel replacing the last, aligned to a shared contour.

- **Tile:** 3 × 2 grid, gutters equal to one Slash-height.
- **Reveal order:** left-to-right, top-to-bottom, 120 ms stagger.
- **Blend:** 200 ms cross-dissolve, no wipes, no whip-pans.
- **Contour continuity:** a contour line leaving one tile must enter the adjacent tile at the same y-coordinate.

## Z-DEPTH FRAMING IN MOTION

- Camera pushes **into** the Slash portal, never away from it. Reversal reads as retreat.
- Depth-of-field follows the subject; the portal stays soft until the final frame, then snaps sharp.
- No parallax on type. Type is a claim; claims do not drift.

## BROADCAST DELIVERABLES

| Deliverable | Aspect | Length | Notes |
| --- | --- | --- | --- |
| Reel / vertical | 9:16 | 6–15 s | Index Glide in the lower third |
| Feed / horizontal | 16:9 | 15–30 s | Mapping transition between scenes |
| Pitch loop | 16:9 | 8 s loop | Seamless Index Glide, no copy |
| Product page loop | 1:1 | 4 s loop | Contour drift only, ≤ 6% opacity |

## AUDIO

- **No music with lyrics.** A lyric is a phrase someone else measured.
- **Permitted:** field recordings — wind, gravel footfall, zipper, storm. Logged with location and date.
- **Signature sound:** a single 40 ms tick at the start of every loop, in tempo with the Index Glide. It is the sound of a measurement being taken.

## MISUSE

- Do not bounce, spring, overshoot, or add squash-and-stretch to any brand element.
- Do not animate the Slash itself. The portal does not open on schedule.
- Do not use slow-motion of fabric as a substitute for terrain.
- Do not add kinetic typography to the wordmark. The wordmark is already moving.
