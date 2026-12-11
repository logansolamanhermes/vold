---
title: Typography & Hierarchy
updated: v1.0
file: 04-typography.md
---
# TYPOGRAPHY & HIERARCHY

Two typefaces, one attitude. Display type carries the voice; mono carries the evidence. Nothing in between is licensed.

<div class="indexbar"><span>TYPE CLASSES</span><span class="fill"></span><span>DISPLAY · TECHNICAL</span></div>

## PRIMARY DISPLAY — NEUE HAAS GROTESK

Set exclusively in **ALL-CAPS** with **−3%** tracking. Sentence case is strictly banned across headlines, as lowercase letters lack architectural weight.

| Role | Weight | Size (print) | Tracking | Case |
| --- | --- | --- | --- | --- |
| H1 / Section title | Bold (700) | 48 pt | −3% | ALL-CAPS |
| H2 | Bold (700) | 24 pt | −3% | ALL-CAPS |
| H3 | Bold (700) | 14 pt | −1% | ALL-CAPS |
| Lede / standfirst | Book (400) | 11 pt | 0 | Sentence case |
| Body | Book (400) | 9.5 pt | 0 | Sentence case |
| Caption | Book (400) | 7 pt | +2% | Sentence case |

<figure>
  <div class="figslot" data-asset="type-specimen.svg" data-ref="Fig 04.1" data-size="1600 × 900">
    Type specimen — H1 through caption ladder, tracking annotations at the margin.
  </div>
  <figcaption><span class="fig-no">Fig 04.1</span><span>Display ladder with tracking annotations. Slot: <code>type-specimen.svg</code></span></figcaption>
</figure>

### Headline Doctrine

- **ALL-CAPS** for every headline, at every level. No exceptions for "friendlier" channels.
- **−3% tracking** on display sizes ≥ 24 pt; **−1%** below that. The tightening is the confidence.
- **Line height** 1.05 for H1, 1.12 for H2, 1.2 for H3. Headlines breathe in millimetres, not paragraphs.
- **Never** use a hyphen to break a headline. If it does not fit, the container is wrong.
- **Never** set a headline in a colour outside the brand volume in force (§05).

<pre><code>SEALED AT 4,200 METRES   ← correct: caps, −3%, no shadow
Sealed at 4,200 Metres   ← prohibited: sentence case
SEALED  AT  4,200 METRES ← prohibited: positive tracking
SEALED AT 4,200 METRES™  ← prohibited: wrong mark for the rights held</code></pre>

## TECHNICAL & CARE SPECS — IBM PLEX MONO

Reserved for garment care tags, coordinates, timestamps, index bars, and technical footnotes. Mono is the voice of the instrument; display is the voice of the architect.

| Use | Size | Tracking | Case |
| --- | --- | --- | --- |
| Broadcast Index Bar | 9 pt | +18% | ALL-CAPS |
| Care tag | 7 pt | +8% | ALL-CAPS |
| Coordinates | 6 pt | +6% | Numerals + caps |
| Legal footnote | 6 pt | +4% | Sentence case |
| Web UI / captions | 10–11 px | +10% | ALL-CAPS |

<div class="note"><span class="notelabel">Footnote floor</span>
<p><code>6 pt monospace</code> is the smallest permitted credit size — the exact size at which a construction note must be set when it appears on a garment.</p></div>

## HIERARCHY RULES

1. **One H1 per page.** It is a claim, not a label.
2. **No heading skips.** H1 → H2 → H3, never H1 → H3.
3. **Headlines never carry body copy weight.** If a subordinate clause is needed, it belongs in the lede.
4. **Rules over whitespace.** Section breaks are marked with a hairline, not a blank field. Blank fields are for the summit.
5. **Numbers in mono.** Every figure, ratio, code, and measurement is set in IBM Plex Mono — including the `0.5X`, the `2 pt`, the `−3%`.

## FALLBACK STACK

Where licensed faces are unavailable (web, low-fidelity print), the fallback is declared, never improvised:

<pre><code>--font-display: "Neue Haas Grotesk", "Archivo", "Helvetica Neue", Arial, sans-serif;
--font-mono:    "IBM Plex Mono", ui-monospace, SFMono-Regular, Menlo, monospace;</code></pre>

Fallbacks preserve **weight, tracking, and CASE** — the three attributes that carry meaning. They do not preserve spacing metrics, so re-check line breaks at every fallback level.
