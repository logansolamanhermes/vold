#!/usr/bin/env python3
"""Build the 11 VØLD SVG diagrams. Palette only: Glacial Black #0B0B0B,
Archival Paper #F5F3EC, Signal Orange #FF4500, Storm Slate #5A626A.
Fonts: Archivo/Neue Haas Grotesk (display, ALL-CAPS, -3% tracking), IBM Plex Mono (technical).
No shadows, no gradients, no rounded container strokes.
The portal icon is the Slash: a parallelogram bar at 45 deg, width 0.18X,
height = cap-height; in lockups its height is 0.9X where X = wordmark cap-height."""
import pathlib, math
OUT = pathlib.Path.home() / "workspace/brands/vold/assets/img"
OUT.mkdir(parents=True, exist_ok=True)
INK="#0B0B0B"; PAPER="#F5F3EC"; SIGNAL="#FF4500"; SLATE="#5A626A"
MUT="#5A626A"; FAINT="#9A978D"; LINE="#DDD9CB"; GREY="#8F8B80"; GREY2="#C9C5B6"; GREY3="#6E6A60"
DISP="Archivo, 'Neue Haas Grotesk', 'Helvetica Neue', Arial, sans-serif"
MONO="'IBM Plex Mono', ui-monospace, SFMono-Regular, Menlo, monospace"

def svg(w,h,body,bg=PAPER):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">
<rect width="{w}" height="{h}" fill="{bg}"/>
{body}
</svg>
'''

def figlabel(x,y,txt):
    return f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="15" letter-spacing="2.5" fill="{SIGNAL}">{esc(txt)}</text>'

def mono(x,y,s,size=16,fill=INK,anchor="start",ls="1.5",weight="400"):
    return f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="{size}" letter-spacing="{ls}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{esc(s)}</text>'

def disp(x,y,s,size=100,fill=INK,anchor="start",ls="-3",weight="700"):
    return f'<text x="{x}" y="{y}" font-family="{DISP}" font-size="{size}" letter-spacing="{ls}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{esc(s)}</text>'

def esc(s):
    return s.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")

def slash(trx, try_, h, fill=INK):
    """Parallelogram slash bar at 45 deg. (trx, try_) = top-right corner, h = height."""
    w = 0.18 * h
    pts = f"{trx-w:.0f},{try_} {trx:.0f},{try_} {trx-h:.0f},{try_+h:.0f} {trx-h-w:.0f},{try_+h:.0f}"
    return f'<polygon points="{pts}" fill="{fill}"/>'

# ---- 02.1 slash-lockup 1600x500 ----
# X = cap-height = 122 (font 170). Slash h = 0.9X = 110, offset 0.5X = 61.
b=[]
b.append(figlabel(64,52,"FIG 02.1 — PRIMARY HORIZONTAL LOCKUP"))
b.append('<rect x="217" y="86" width="929" height="330" fill="none" stroke="#9A978D" stroke-width="1" stroke-dasharray="6 5"/>')
b.append(mono(217,78,"CLEAR SPACE — 1 SLASH-HEIGHT",13,FAINT))
b.append(slash(459,196,110))
b.append(disp(520,312,"VØLD",170).replace("<text ","<text textLength=\"480\" lengthAdjust=\"spacingAndGlyphs\" "))
b.append(f'<text x="1016" y="222" font-family="{MONO}" font-size="42" fill="{INK}">®</text>')
# 0.5X dimension between slash right (459) and wordmark left (520)
b.append(f'<line x1="459" y1="345" x2="520" y2="345" stroke="{SIGNAL}" stroke-width="2"/><line x1="459" y1="339" x2="459" y2="351" stroke="{SIGNAL}" stroke-width="2"/><line x1="520" y1="339" x2="520" y2="351" stroke="{SIGNAL}" stroke-width="2"/>')
b.append(mono(490,372,"0.5X",15,SIGNAL,"middle"))
# 0.9X vertical dimension left of slash (x=300, y 196-306)
b.append(f'<line x1="300" y1="196" x2="300" y2="306" stroke="{SIGNAL}" stroke-width="2"/><line x1="294" y1="196" x2="306" y2="196" stroke="{SIGNAL}" stroke-width="2"/><line x1="294" y1="306" x2="306" y2="306" stroke="{SIGNAL}" stroke-width="2"/>')
b.append(f'<text x="278" y="251" font-family="{MONO}" font-size="15" letter-spacing="1.5" fill="{SIGNAL}" text-anchor="middle" transform="rotate(-90 278 251)">0.9X = SLASH HEIGHT</text>')
b.append(mono(64,478,"SLASH 0.5X LEFT OF WORDMARK · OPTICALLY CENTRED TO CAP-CENTRE · MIN. 16 PX / 6 MM",13,MUT))
(OUT/"slash-lockup.svg").write_text(svg(1600,500,"\n".join(b)))

# ---- 02.2 slash-mantra-lockup 1600x420 ----
# X=82, font 114, slash h=74, offset 41
b=[]
b.append(figlabel(64,52,"FIG 02.2 — MANTRA LOCKUP"))
b.append(slash(335,164,74))
b.append(disp(376,242,"VØLD",114).replace("<text ","<text textLength=\"330\" lengthAdjust=\"spacingAndGlyphs\" "))
b.append(f'<text x="720" y="180" font-family="{MONO}" font-size="34" fill="{INK}">®</text>')
# divider: 2pt signal, full cap-height (cap top 160, baseline 242), x=770
b.append(f'<rect x="770" y="160" width="3" height="82" fill="{SIGNAL}"/>')
b.append(mono(771,300,"2 PT",13,SIGNAL,"middle"))
# mantra mono +14% tracking, font 44, letter-spacing 6.2
b.append(f'<text x="812" y="228" font-family="{MONO}" font-size="44" letter-spacing="6.2" fill="{INK}">SEALED.</text>')
b.append(mono(64,380,"DIVIDER FULL CAP-HEIGHT · 0.5X OFFSET · TERMINAL FULL STOP MANDATORY",13,MUT))
(OUT/"slash-mantra-lockup.svg").write_text(svg(1600,420,"\n".join(b)))

# ---- 02.3 misuse grid 1600x900, 3x2 ----
panels=[
 ("1 · TILT (8°)","tilt"),
 ("2 · HORIZONTAL STRETCH","stretch"),
 ("3 · DROP SHADOW","shadow"),
 ("4 · NEXT TO THE WORD “WARM”","warm"),
 ("5 · USED AS A BULLET POINT","bullet"),
 ("6 · RE-COLOURED SIGNAL ORANGE","signal"),
]
b=[figlabel(64,52,"FIG 02.3 — LOCKUP MISUSE · SIX VIOLATIONS")]
pw,ph=480,360; ox,oy=64,88
for i,(cap,kind) in enumerate(panels):
    x=ox+(i%3)*(pw+32); y=oy+(i//3)*(ph+32)
    b.append(f'<rect x="{x}" y="{y}" width="{pw}" height="{ph}" fill="#FBFAF6" stroke="{INK}" stroke-width="1"/>')
    b.append(f'<rect x="{x}" y="{y}" width="72" height="10" fill="{SIGNAL}"/>')
    cx,cy=x+pw//2, y+150
    if kind=="tilt":
        b.append(f'<g transform="rotate(8 {cx} {cy})">{slash(cx-70,cy-34,68)}<text x="{cx-60}" y="{cy+16}" font-family="{DISP}" font-size="44" letter-spacing="-1.3" font-weight="700" fill="{INK}">VØLD</text></g>')
    elif kind=="stretch":
        b.append(f'<g transform="translate({cx-150} {cy-20}) scale(1.3 1)">{slash(55,0,68)}<text x="100" y="34" font-family="{DISP}" font-size="40" letter-spacing="-1.2" font-weight="700" fill="{INK}">VØLD</text></g>')
    elif kind=="shadow":
        b.append(slash(cx-68,cy-26,68,GREY2))
        b.append(slash(cx-70,cy-34,68))
        b.append(f'<text x="{cx-60}" y="{cy+16}" font-family="{DISP}" font-size="44" letter-spacing="-1.3" font-weight="700" fill="{INK}">VØLD</text>')
    elif kind=="warm":
        b.append(slash(cx-180,cy-30,60))
        b.append(f'<text x="{cx-125}" y="{cy+14}" font-family="{DISP}" font-size="38" letter-spacing="-1.1" font-weight="700" fill="{INK}">VØLD</text><text x="{cx+60}" y="{cy+14}" font-family="{DISP}" font-size="38" fill="{MUT}">Warm</text>')
    elif kind=="bullet":
        b.append(slash(x+84,cy-54,28))
        b.append(f'<text x="{x+100}" y="{cy-32}" font-family="{DISP}" font-size="24" fill="{INK}">SEALED</text>')
        b.append(slash(x+84,cy-4,28))
        b.append(f'<text x="{x+100}" y="{cy+18}" font-family="{DISP}" font-size="24" fill="{INK}">MEASURED</text>')
        b.append(f'<text x="{x+70}" y="{cy+70}" font-family="{MONO}" font-size="13" fill="{MUT}">BULLET USE — PROHIBITED</text>')
    elif kind=="signal":
        b.append(slash(cx-70,cy-34,68,SIGNAL))
        b.append(f'<text x="{cx-60}" y="{cy+16}" font-family="{DISP}" font-size="44" letter-spacing="-1.3" font-weight="700" fill="{SIGNAL}">VØLD</text>')
    b.append(mono(x+16,y+ph-18,cap.lower(),15,INK))
(OUT/"lockup-misuse-grid.svg").write_text(svg(1600,900,"\n".join(b)))

# ---- 03.1 index-anatomy 1600x520 ----
b=[figlabel(64,52,"FIG 03.1 — BROADCAST INDEX BAR · ANATOMY")]
b.append(f'<line x1="300" y1="130" x2="300" y2="202" stroke="{SIGNAL}" stroke-width="3"/>')
b.append(f'<line x1="1180" y1="130" x2="1180" y2="202" stroke="{SIGNAL}" stroke-width="3"/>')
b.append(f'<line x1="300" y1="166" x2="1180" y2="166" stroke="{INK}" stroke-width="1"/>')
b.append(f'<text x="740" y="190" font-family="{MONO}" font-size="40" letter-spacing="7" fill="{INK}" text-anchor="middle">SEALED</text>')
b.append(mono(300,120,"2 PT",13,SIGNAL,"middle"))
b.append(mono(1180,120,"2 PT",13,SIGNAL,"middle"))
b.append(mono(740,110,"CAP-HEIGHT + 20%",13,MUT,"middle"))
b.append(f'<line x1="312" y1="230" x2="480" y2="230" stroke="{SIGNAL}" stroke-width="1.5"/>')
b.append(mono(396,258,"0.5X MIN PADDING",13,SIGNAL,"middle"))
b.append(f'<rect x="64" y="310" width="1472" height="64" fill="none" stroke="{INK}" stroke-width="1"/>')
b.append(f'<line x1="96" y1="326" x2="96" y2="358" stroke="{SIGNAL}" stroke-width="3"/><line x1="1504" y1="326" x2="1504" y2="358" stroke="{SIGNAL}" stroke-width="3"/>')
b.append(f'<text x="800" y="355" font-family="{MONO}" font-size="28" letter-spacing="5" fill="{INK}" text-anchor="middle">| 4,200 M · −8°C · OVERCAST |</text>')
b.append(mono(64,400,"CORRECT — ONE MEASUREMENT PER CLAIM",13,INK))
b.append(f'<rect x="64" y="424" width="1472" height="64" fill="none" stroke="{FAINT}" stroke-width="1"/>')
b.append(f'<line x1="96" y1="440" x2="96" y2="472" stroke="{SIGNAL}" stroke-width="3"/><line x1="800" y1="440" x2="800" y2="472" stroke="{SIGNAL}" stroke-width="3"/><line x1="1504" y1="440" x2="1504" y2="472" stroke="{SIGNAL}" stroke-width="3"/>')
b.append(f'<text x="800" y="469" font-family="{MONO}" font-size="28" letter-spacing="5" fill="{MUT}" text-anchor="middle">| 4,200 M · −8°C · OVERCAST |</text>')
b.append(f'<line x1="120" y1="456" x2="1480" y2="456" stroke="{SIGNAL}" stroke-width="3"/>')
b.append(mono(64,512,"WRONG — INTRUSIVE TICK-MARK INSIDE THE BAR",13,SIGNAL))
(OUT/"index-anatomy.svg").write_text(svg(1600,520,"\n".join(b)))

# ---- 03.2 topographic-overlay 1600x900 ----
b=[figlabel(64,52,"FIG 03.2 — TOPOGRAPHIC OVERLAY · CONTOUR SPECIMEN")]
paths=[]
for k in range(9):
    y0=180+k*70
    pts=[]
    for x in range(64,1537,64):
        y=y0+38*math.sin((x/220)+k*0.9)+18*math.sin(x/97+k)
        pts.append(f"{x},{y:.0f}")
    d="M "+" L ".join(pts)
    b.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="1" opacity="0.12"/>')
for k in range(5):
    cx,cy=1150,650
    rx=120+k*55; ry=55+k*28
    b.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{INK}" stroke-width="1" opacity="0.12"/>')
# masked clear field upper third: dashed circle diameter 180 (2 slash-heights) at (800,300), slash inside
b.append(f'<circle cx="800" cy="300" r="90" fill="{PAPER}" stroke="{INK}" stroke-width="1" stroke-dasharray="5 4"/>')
b.append(slash(845,255,90))
b.append(mono(800,420,"CLEAR FIELD — 1 SLASH-HEIGHT",13,INK,"middle"))
b.append(mono(64,860,"0.5 PT GLACIAL BLACK HAIRLINES · 10–14% OPACITY · NO ISLAND SMALLER THAN A SLASH-HEIGHT · CONTOURS BEHIND TYPE",13,MUT))
(OUT/"topographic-overlay.svg").write_text(svg(1600,900,"\n".join(b)))

# ---- 04.1 type-specimen 1600x900 ----
rows=[
 ("H1 — 48 PT · −3% · ALL-CAPS","SEALED AT 4,200 METRES",64,INK),
 ("H2 — 24 PT · −3% · ALL-CAPS","MEASURED TO THE MILLIMETRE",40,INK),
 ("H3 — 14 PT · −1% · ALL-CAPS","FIELD RECORD 014",28,INK),
 ("LEDE — 11 PT · 0 · SENTENCE","To seal the wearer against high-altitude weather.",22,MUT),
 ("BODY — 9.5 PT · 0 · SENTENCE","The garment is the structure; the seam tape is the proof.",20,MUT),
 ("CAPTION — 7 PT · +2% · SENTENCE","| FIELD RECORD 014 | −8.0°C · 4,200 M · OVERCAST | 06:14",16,MUT),
]
b=[figlabel(64,52,"FIG 04.1 — TYPE SPECIMEN · DISPLAY LADDER")]
y=130
for ann,txt,size,fill in rows:
    b.append(disp(64,y,txt,size,fill))
    b.append(mono(1536,y,ann,13,MUT,"end"))
    y+= 95 if size>=40 else 62
b.append(f'<line x1="64" y1="640" x2="1536" y2="640" stroke="{INK}" stroke-width="1"/>')
b.append(mono(64,680,"PROHIBITED",15,SIGNAL))
prohib=[
 ("Sealed at 4,200 Metres","sentence case"),
 ("SEALED  AT  4,200 METRES","positive tracking"),
 ("SEALED AT 4,200 METRES™","wrong trademark"),
]
yy=730
for txt,note in prohib:
    b.append(f'<text x="64" y="{yy}" font-family="{DISP}" font-size="30" letter-spacing="-0.9" font-weight="700" fill="{MUT}">{txt}</text>')
    b.append(f'<line x1="64" y1="{yy-10}" x2="980" y2="{yy-10}" stroke="{SIGNAL}" stroke-width="3"/>')
    b.append(mono(1020,yy,note.upper(),14,SIGNAL))
    yy+=62
b.append(mono(64,880,"DISPLAY: NEUE HAAS GROTESK BOLD · TECHNICAL: IBM PLEX MONO · NUMBERS IN MONO",13,MUT))
(OUT/"type-specimen.svg").write_text(svg(1600,900,"\n".join(b)))

# ---- 05.1 volume-tiers 1600x700 ----
tiers=[
 ("LOW","90% PHOTOGRAPHY / 10% GLACIAL BLACK","LOOKBOOK",[(0.90,GREY),(0.10,INK)]),
 ("MEDIUM","60% ARCHIVAL PAPER / 30% GLACIAL BLACK / 10% SIGNAL ORANGE","COMMERCE",[(0.60,PAPER),(0.30,INK),(0.10,SIGNAL)]),
 ("HIGH","80% SIGNAL ORANGE / 20% GLACIAL BLACK","ALERT",[(0.80,SIGNAL),(0.20,INK)]),
]
b=[figlabel(64,52,"FIG 05.1 — COLOR & BRAND VOLUME · THREE TIERS")]
y=110
for name,ratio,ctx,segs in tiers:
    b.append(mono(64,y+28,name,20,INK))
    b.append(mono(64,y+58,ratio,14,MUT))
    b.append(mono(1536,y+28,ctx,14,MUT,"end"))
    x=64; bw=1472
    for frac,col in segs:
        w=bw*frac
        stroke = INK if col==PAPER else "none"
        b.append(f'<rect x="{x:.0f}" y="{y+72}" width="{w:.0f}" height="72" fill="{col}" stroke="{stroke}" stroke-width="1"/>')
        x+=w
    x=64
    for frac,col in segs:
        pct=int(round(frac*100))
        tc = PAPER if col in (INK,SIGNAL) else INK
        if frac>=0.10:
            b.append(mono(x+12,y+118,f"{pct}%",16,tc))
        x+=bw*frac
    y+=200
b.append(mono(64,680,"VOLUME ESCALATES, IT DOES NOT BLEND — A HIGH-VOLUME ALERT BECOMES A SIGNAL ORANGE PAGE",13,MUT))
(OUT/"volume-tiers.svg").write_text(svg(1600,700,"\n".join(b)))

# ---- 06.2 zdepth-framing 1600x900 ----
b=[figlabel(64,52,"FIG 06.2 — Z-DEPTH FRAMING · THREE PLANES")]
b.append(f'<path d="M64 300 L400 240 L700 290 L1000 230 L1300 285 L1536 250 L1536 900 L64 900 Z" fill="#E9E6DC"/>')
b.append(f'<path d="M64 300 L400 240 L700 290 L1000 230 L1300 285 L1536 250" fill="none" stroke="{INK}" stroke-width="2"/>')
b.append(mono(1536,280,"BACKGROUND: RIDGE + PAPER SKY",13,MUT,"end"))
b.append(f'<rect x="700" y="330" width="200" height="360" fill="{GREY2}"/>')
b.append(f'<circle cx="800" cy="300" r="42" fill="{GREY2}"/>')
b.append(f'<rect x="730" y="380" width="140" height="180" fill="{GREY}"/>')
b.append(mono(800,620,"MIDGROUND — SUBJECT, SHARP",13,INK,"middle"))
# slash portal overlapping midground shoulders: height 180, top-right (816,340)
b.append(slash(816,340,180))
b.append(f'<text x="700" y="430" font-family="{MONO}" font-size="16" letter-spacing="2" fill="{PAPER}" text-anchor="middle" transform="rotate(-45 700 430)">SLASH</text>')
b.append(mono(980,430,"PORTAL HEIGHT = 0.9X",14,INK))
b.append(f'<line x1="830" y1="430" x2="970" y2="430" stroke="{INK}" stroke-width="1"/>')
b.append(f'<path d="M64 700 L300 640 L520 690 L760 630 L1020 690 L1240 640 L1536 700 L1536 900 L64 900 Z" fill="{GREY3}"/>')
b.append(f'<path d="M64 700 L300 640 L520 690 L760 630 L1020 690 L1240 640 L1536 700" fill="none" stroke="{INK}" stroke-width="2"/>')
b.append(mono(64,760,"FOREGROUND — RIDGE, OUT OF FOCUS",13,PAPER))
b.append(mono(64,790,"FOREGROUND ≥ 18% OF FRAME",13,PAPER))
b.append(mono(64,880,"SLASH APPLIED IN-CAMERA AS FRAMING REFERENCE, REPLACED IN POST AT 0.5X OFFSET",13,MUT))
(OUT/"zdepth-framing.svg").write_text(svg(1600,900,"\n".join(b)))

# ---- 07.1 storyboard 1600x700 ----
b=[figlabel(64,52,"FIG 07.1 — INDEX GLIDE · STORYBOARD")]
b.append(f'<path d="M120 120 C 400 120, 520 180, 1480 180" fill="none" stroke="{SIGNAL}" stroke-width="2"/>')
b.append(mono(120,100,"CUBIC-BEZIER(.22, .61, .36, 1) — FRICTION, NOT SPRING",13,SIGNAL))
b.append(mono(1536,100,"MIN VELOCITY 4% · NEVER 0",13,INK,"end"))
positions=[40,95,155,200,230,245]
for i,pos in enumerate(positions):
    x=64+i*248
    b.append(f'<rect x="{x}" y="220" width="224" height="280" fill="#FBFAF6" stroke="{INK}" stroke-width="1"/>')
    b.append(f'<line x1="{x+24}" y1="360" x2="{x+200}" y2="360" stroke="{INK}" stroke-width="1"/>')
    tx=x+pos
    b.append(f'<rect x="{tx-2}" y="320" width="4" height="80" fill="{SIGNAL}"/>')
    b.append(mono(x+112,540,f"FRAME {i+1}",14,INK,"middle"))
    b.append(mono(x+112,566,f"X +{pos}",12,MUT,"middle"))
    if i==5:
        b.append(f'<rect x="{x+224}" y="220" width="8" height="280" fill="{SIGNAL}"/>')
        b.append(mono(x+224,200,"LOOP SEAM",12,SIGNAL,"middle"))
b.append(mono(64,640,"X-AXIS ONLY · 2.4 S PER SCREEN WIDTH · SEAMLESS LOOP, NO VISIBLE RESET",13,MUT))
b.append(mono(64,670,"TICK WEIGHT 2 PT, SIGNAL ORANGE, NO GLOW",13,MUT))
(OUT/"index-glide-storyboard.svg").write_text(svg(1600,700,"\n".join(b)))

# ---- 08.1 labels-exploded 1600x1100 ----
b=[figlabel(64,52,"FIG 08.1 — APPAREL & LABELING · EXPLODED VIEW")]
b.append(f'<path d="M650 120 L760 120 L800 90 L840 120 L950 120 L1040 190 L990 260 L950 240 L950 420 L650 420 L650 240 L610 260 L560 190 Z" fill="none" stroke="{INK}" stroke-width="2"/>')
b.append(mono(800,470,"GARMENT — 3-LAYER GORE-TEX SHELL",13,MUT,"middle"))
b.append(f'<line x1="700" y1="180" x2="420" y2="540" stroke="{INK}" stroke-width="1" stroke-dasharray="4 4"/>')
b.append(f'<line x1="800" y1="420" x2="800" y2="540" stroke="{INK}" stroke-width="1" stroke-dasharray="4 4"/>')
b.append(f'<line x1="920" y1="400" x2="1180" y2="540" stroke="{INK}" stroke-width="1" stroke-dasharray="4 4"/>')
# (a) neck label
b.append(mono(64,580,"(A) SATIN NECK LABEL — 40 × 18 MM",15,INK))
b.append(f'<rect x="64" y="600" width="440" height="180" fill="{INK}"/>')
b.append(slash(112,632,30,PAPER))
b.append(f'<text x="130" y="662" font-family="{DISP}" font-size="30" letter-spacing="-0.9" font-weight="700" fill="{PAPER}">VØLD®</text>')
b.append(f'<text x="64" y="740" font-family="{MONO}" font-size="16" letter-spacing="1.5" fill="{PAPER}">YOU ARE NOW SEALED.</text>')
b.append(mono(64,820,"DAMASK 2/2 TWILL · ARCHIVAL PAPER THREAD · BAR-TACK, 6 STITCHES",13,MUT))
# (b) tagless
b.append(mono(580,580,"(B) TAGLESS HEAT-TRANSFER",15,INK))
b.append(f'<rect x="580" y="600" width="440" height="180" fill="#FBFAF6" stroke="{INK}" stroke-width="1"/>')
lines=["WASH COLD. DO NOT COMPROMISE THE SEAL.","SEALED AT 4,200 METRES.","3-LAYER GORE-TEX. TAPED SEAMS.","MADE FOR THE RIDGE, NOT THE LOBBY."]
for j,ln in enumerate(lines):
    b.append(f'<text x="600" y="{640+j*32}" font-family="{MONO}" font-size="14" letter-spacing="0.8" fill="{INK}">{esc(ln)}</text>')
b.append(mono(580,820,"6 PT MONO · +4% · 30 MM BELOW COLLAR SEAM · 4 LINES MAX.",13,MUT))
# (c) hem tab
b.append(mono(1096,580,"(C) EXTERIOR HEM TAB — 12 × 12 MM",15,INK))
b.append(f'<rect x="1096" y="600" width="180" height="180" fill="{SIGNAL}"/>')
b.append(slash(1222,654,72,PAPER))
b.append(mono(1096,820,"SIGNAL ORANGE GROUND · 6 MM PAPER SLASH",13,MUT))
b.append(mono(1096,850,"BOTTOM LEFT HEM · 25 MM FROM SIDE SEAM",13,MUT))
b.append(f'<line x1="64" y1="900" x2="1536" y2="900" stroke="{INK}" stroke-width="1"/>')
b.append(mono(64,940,"STITCH: 12 PER INCH · FLATLOCK AT SEAMS · BARTACK INDICATED BY HAIRLINES",13,MUT))
b.append(mono(64,970,"QUALITY GATE: LABEL CENTRED ±1 MM · HEM SLASH STRAIGHT AT 45°, NOT SKEWED · NO THREAD TAIL",13,MUT))
b.append(mono(64,1040,"CARE: WASH COLD · LINE DRY · NO SOFTENER",13,MUT))
(OUT/"labels-exploded.svg").write_text(svg(1600,1100,"\n".join(b)))

# ---- 09.1 cobrand-lockup 1600x700 ----
b=[figlabel(64,52,"FIG 09.1 — CO-BRAND LOCKUP")]
b.append(mono(64,120,"CORRECT — HORIZONTAL",14,INK))
b.append(slash(150,154,72))
b.append(disp(200,222,"VØLD",96).replace("<text ","<text textLength=\"300\" lengthAdjust=\"spacingAndGlyphs\" "))
b.append(f'<text x="512" y="180" font-family="{MONO}" font-size="28" fill="{INK}">®</text>')
b.append(f'<rect x="560" y="145" width="2" height="90" fill="{INK}"/>')
b.append(mono(561,270,"1 PT · 1 SLASH-HEIGHT",12,MUT,"middle"))
b.append(f'<rect x="610" y="160" width="70" height="70" fill="none" stroke="{INK}" stroke-width="2"/>')
b.append(disp(700,215,"PARTNER",64))
b.append(mono(64,320,"VØLD AT 1.2X · PARTNER AT 1.0X · VØLD FIRST, ALWAYS",13,MUT))
# stacked variant (allowed)
b.append(mono(64,380,"STACKED VARIANT — VØLD TOP",14,INK))
b.append(slash(110,406,48))
b.append(disp(150,446,"VØLD",64))
b.append(f'<line x1="64" y1="480" x2="500" y2="480" stroke="{INK}" stroke-width="1"/>')
b.append(f'<rect x="64" y="510" width="48" height="48" fill="none" stroke="{INK}" stroke-width="2"/>')
b.append(disp(130,544,"PARTNER",48))
# equal sizing prohibited
b.append(mono(900,380,"EQUAL SIZING — PROHIBITED",14,SIGNAL))
b.append(slash(940,406,48))
b.append(disp(980,446,"VØLD",48))
b.append(f'<rect x="1300" y="410" width="40" height="40" fill="none" stroke="{INK}" stroke-width="2"/>')
b.append(disp(1350,444,"PARTNER",48))
b.append(f'<line x1="880" y1="400" x2="1536" y2="580" stroke="{SIGNAL}" stroke-width="4"/>')
b.append(mono(900,620,"PROHIBITED — EQUAL SIZING",14,SIGNAL))
b.append(mono(64,680,"MIN. WIDTH 120 PX DIGITAL / 40 MM PRINT · CLEAR SPACE 1 SLASH-HEIGHT AROUND COMPOSITE",13,MUT))
(OUT/"cobrand-lockup.svg").write_text(svg(1600,700,"\n".join(b)))

print("wrote", len(list(OUT.glob('*.svg'))), "svgs")
for p in sorted(OUT.glob('*.svg')):
    print(p.name, p.stat().st_size)
