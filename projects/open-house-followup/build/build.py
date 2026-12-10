"""Build the open-house follow-up film from the narration.

  .venv/bin/python projects/open-house-followup/build/voice.py      # Kokoro voice -> assets/voice.wav, build/lines.json
  .venv/bin/python scripts/transcribe.py projects/open-house-followup/assets/voice.wav projects/open-house-followup/build/words.raw.json
  .venv/bin/python projects/open-house-followup/build/build.py      # anchors, scenes, captions, index, sfx mix

Scene sources live in build/scenes/*.html with @@TOKENS@@; the files in compositions/ are generated. Edit the sources.
Every scene reads anchor times as at('L7.catches') = that word's start, in the scene's local clock.
"""
import json, re, subprocess
from pathlib import Path

P = Path(__file__).resolve().parent.parent
B = P / "build"
lines = json.loads((B / "lines.json").read_text())
raw = json.loads((B / "words.raw.json").read_text())

def norm(w):
    return re.sub(r"[^a-z0-9]", "", w.lower())

# ---------- word times per caption word (aligned inside each measured line) ----------
def owner(w):  # the line whose measured interval is nearest the word's midpoint
    m = (w["start"] + w["end"]) / 2
    return min(lines, key=lambda l: 0 if l["start"] <= m <= l["end"] else min(abs(m - l["start"]), abs(m - l["end"])))["id"]
def merged(cap, ws):
    out, j = [], 0
    for c in cap:
        want, got, s0, e0 = norm(c), "", None, None
        while j < len(ws) and len(got) < len(want):
            got += norm(ws[j]["text"]); s0 = ws[j]["start"] if s0 is None else s0; e0 = ws[j]["end"]; j += 1
        if got != want:
            return None
        out.append((s0, e0))
    return out if j == len(ws) else None
words = []  # {line, text, start, end}
for ln in lines:
    toks = ln["cap"].split()
    cap = [c for c in toks if c != "|"]
    brk_after = set()
    k = -1
    for c in toks:
        if c == "|": brk_after.add(k)
        else: k += 1
    brk_after.add(len(cap) - 1)
    ws = [w for w in raw if owner(w) == ln["id"]]
    if len(ws) == len(cap):
        times = [(w["start"], w["end"]) for w in ws]
    elif merged(cap, ws):  # whisper split a word ("p", ".m."): merge tokens until the text matches
        times = merged(cap, ws)
    else:  # spread the line's measured span by character count
        a = ws[0]["start"] if ws else ln["start"]
        b = ws[-1]["end"] if ws else ln["end"]
        n = [len(norm(c)) + 1 for c in cap]
        tot, acc, times = sum(n), 0, []
        for k in n:
            times.append((a + (b - a) * acc / tot, a + (b - a) * (acc + k) / tot)); acc += k
        print(f"  {ln['id']}: {len(ws)} whisper words vs {len(cap)} caption words -> spread by length")
    for i, (c, (s, e)) in enumerate(zip(cap, times)):
        words.append({"line": ln["id"], "text": c, "start": round(s, 3), "end": round(e, 3), "brk": i in brk_after})

T = {}
for ln in lines:
    T[f"{ln['id']}.start"] = ln["start"]; T[f"{ln['id']}.end"] = ln["end"]
for w in words:
    T.setdefault(f"{w['line']}.{norm(w['text'])}", w["start"])
L = {ln["id"]: ln for ln in lines}

# ---------- scene windows (absolute seconds) ----------
END = round(L["L17"]["end"] + 1.25, 2)
cut_old = round(L["L3"]["start"] - 0.3, 2)
cut_turn = round(L["L6"]["start"] - 0.25, 2)
cut_home = round(T["L14.one"] - 0.4, 2)
cut_outro = round(L["L15"]["start"] - 0.3, 2)
T.update({"cut_old": cut_old, "cut_turn": cut_turn, "cut_home": cut_home, "cut_outro": cut_outro, "END": END})
SCENES = [  # id, start, end, z
    ("hook", 0.0, cut_old + 0.02, 1),
    ("oldway", cut_old - 0.3, cut_turn + 0.4, 2),
    ("flow", cut_turn, cut_home + 0.5, 3),
    ("home", cut_home, cut_outro + 0.4, 4),
    ("outro", cut_outro, END, 5),
    ("clock", 0.0, cut_turn + 2.3, 8),
]

TOON = (B / "toon.js").read_text()
SORA = "@font-face { font-family: 'Sora'; src: url('assets/fonts/Sora-800.woff2') format('woff2'); font-weight: 800; font-style: normal; }"

# ---------- workflow canvas (flow scene) ----------
NODES = [  # id, section, x, y, w, label, sub, icon, kind
    ("n1", 1, 170, 330, 120, "Open-House Sign-In", "Door tablet", "tablet", "trigger"),
    ("n2", 1, 450, 330, 120, "Find Contact in CRM", "CRM", "search", "step"),
    ("n3", 2, 770, 330, 170, "AI Read Visitor Notes", "Budget · beds · timing", "spark", "ai"),
    ("n4", 2, 1060, 330, 120, "Match Listings", "Listings feed", "house", "step"),
    ("n5", 3, 1370, 330, 170, "AI Write Personal Email", "Mentions the home toured", "pen", "ai"),
    ("n6", 3, 1660, 330, 120, "Send at 6:00 PM", "Email", "send", "step"),
    ("n7", 4, 1970, 330, 120, "Update CRM", "Log the visit", "db", "step"),
    ("n8", 4, 2250, 330, 120, "Remind Agent", "Text message", "bell", "step"),
]
SECTIONS = [  # n, x0, x1, colour, title, dark text
    (1, 30, 590, "#1C398E", "1 · Catch the sign-in", False),
    (2, 630, 1200, "#246033", "2 · Understand the visitor", False),
    (3, 1240, 1800, "#D0D24B", "3 · Write the follow-up", True),
    (4, 1840, 2400, "#731386", "4 · Keep you in the loop", False),
]
ICONS = {
    "tablet": '<rect x="14" y="8" width="36" height="48" rx="6"/><path d="M22 20h20M22 28h20M22 36h12"/>',
    "search": '<circle cx="28" cy="28" r="13"/><path d="M38 38l12 12"/><circle cx="28" cy="25" r="4"/><path d="M21 35c2-4 12-4 14 0"/>',
    "spark": '<path d="M32 8l5 15 15 5-15 5-5 15-5-15-15-5 15-5z"/><path d="M50 44l2 6 6 2-6 2-2 6-2-6-6-2 6-2z"/>',
    "house": '<path d="M10 30L32 12l22 18"/><path d="M16 26v26h32V26"/><rect x="27" y="36" width="10" height="16"/>',
    "pen": '<path d="M14 50l4-14 24-24 10 10-24 24z"/><path d="M36 18l10 10"/>',
    "send": '<path d="M8 30L56 10 44 54 30 38z"/><path d="M30 38l26-28"/>',
    "db": '<ellipse cx="32" cy="16" rx="18" ry="7"/><path d="M14 16v32c0 4 8 7 18 7s18-3 18-7V16"/><path d="M14 32c0 4 8 7 18 7s18-3 18-7"/>',
    "bell": '<path d="M18 44V30a14 14 0 0 1 28 0v14l4 4H14z"/><path d="M27 52a5 5 0 0 0 10 0"/>',
}

def nodes_html():
    out = []
    for n, x0, x1, col, title, dark in SECTIONS:
        out.append(f'<div class="sec" id="f-sec{n}" style="left:{x0}px;top:160px;width:{x1-x0}px;height:380px;'
                   f'background:{col}38;border:2px solid {col}"><div class="sec-t" style="background:{col};color:{"#0F1B2D" if dark else "#FFFFFF"}">{title}</div></div>')
    for i, (nid, sec, x, y, w, label, sub, icon, kind) in enumerate(NODES):
        rad = "border-radius:40px 11px 11px 40px" if kind == "trigger" else ""
        badge = (f'<div class="ai-b">AI</div><svg class="nwork" id="f-{nid}-work" viewBox="0 0 26 26">'
                 '<path d="M13 3a10 10 0 0 1 10 10"/></svg>') if kind == "ai" else ""
        inp = "" if kind == "trigger" else '<div class="h h-in"></div>'
        out.append(
            f'<div class="node" id="f-{nid}" style="left:{x - w/2}px;top:{y-60}px;width:{w}px">'
            f'<div class="nbox" style="{rad}">{inp}<div class="h h-out"></div>{badge}'
            f'<svg class="nico" viewBox="0 0 64 64">{ICONS[icon]}</svg>'
            f'<div class="nring" id="f-{nid}-ring" style="{rad}"></div>'
            f'<div class="nchk" id="f-{nid}-chk"><svg viewBox="0 0 24 24"><path d="M6 12.5l4 4 8-9"/></svg></div></div>'
            f'<div class="nlab">{label}</div><div class="nsub">{sub}</div></div>')
    return "\n".join(out)

def wires_html():
    out = []
    for i in range(len(NODES) - 1):
        a, b = NODES[i], NODES[i + 1]
        x1, y1, x2, y2 = a[2] + a[4] / 2 + 6, a[3], b[2] - b[4] / 2 - 6, b[3]
        d = f"M{x1} {y1} C{x1+60} {y1} {x2-60} {y2} {x2} {y2}"
        out.append(f'<path class="wire" d="{d}"/><path class="wire-g" id="f-w{i+1}" d="{d}" pathLength="100"/>')
    return "\n".join(out)

FLOW = {n[0]: {"x": n[2], "y": n[3], "w": n[4]} for n in NODES}

# ---------- fill scene templates ----------
used = set()
for sid, s0, s1, z in SCENES:
    if sid == "captions":
        continue
    src = (B / "scenes" / f"{sid}.html").read_text()
    for k in re.findall(r"at\('([^']+)'\)", src):
        if k not in T:
            raise SystemExit(f"{sid}: unknown anchor {k}")
    rep = {
        "S0": f"{s0:.3f}", "DUR": f"{s1 - s0:.3f}", "T": json.dumps(T), "TOON": TOON, "SORA": SORA,
        "NODES": nodes_html(), "WIRES": wires_html(), "FLOWNODES": json.dumps(FLOW),
    }
    src = re.sub(r"@@([A-Z0-9]+)@@", lambda m: rep[m.group(1)], src)
    (P / "compositions" / f"{sid}.html").write_text(
        f"<!-- Generated by build/build.py from build/scenes/{sid}.html. Edit the source, not this file. -->\n" + src)

# ---------- captions ----------
KEY = {"22", "lose", "crm", "hand", "tuesday", "automated", "catches", "twice", "notes", "matches", "personal", "6",
       "reminds", "615", "wednesday", "evening", "replies", "door"}
groups, cur = [], []
for i, w in enumerate(words):
    cur.append(w)
    nxt = words[i + 1] if i + 1 < len(words) else None
    if w["brk"]:
        groups.append(cur); cur = []
cap_html, cap_js = [], []
for gi, g in enumerate(groups):
    s = max(0.1, g[0]["start"] - 0.06)
    nxt = groups[gi + 1][0]["start"] - 0.06 if gi + 1 < len(groups) else END
    e = min(nxt, g[-1]["end"] + 0.45)
    hit, spans = False, []
    for w in g:
        t = w["text"].upper().rstrip(",.?:")
        cls = ""
        if not hit and norm(w["text"]) in KEY:
            cls, hit = ' class="k"', True
        spans.append(f"<span{cls}>{t}</span>")
    cap_html.append(f'<div id="cg{gi}" class="clip cap" data-start="{s:.3f}" data-duration="{e - s:.3f}">'
                    f'<span id="cg{gi}-in" class="cap-in">{" ".join(spans)}</span></div>')
    cap_js.append(f'tl.fromTo("#cg{gi}-in",{{opacity:0,y:14,scale:0.94}},{{opacity:1,y:0,scale:1,duration:0.16,ease:"expo.out"}},{s:.3f});')
cap = (B / "scenes" / "captions.html").read_text()
cap = cap.replace("@@GROUPS@@", "\n    ".join(cap_html)).replace("@@JS@@", "\n    ".join(cap_js)).replace("@@END@@", f"{END:.3f}")
(P / "compositions" / "captions.html").write_text("<!-- Generated by build/build.py from build/scenes/captions.html. -->\n" + cap)

# ---------- sfx: one premixed track ----------
def A(k): return T[k]
SFX = [  # file, time, volume
    ("pop", 0.55, 0.5), ("pop", A("L1.22") - 0.05, 0.55),
    ("whoosh", cut_old - 0.32, 0.55),
    ("key-press", 8.35, 0.35), ("typing", 8.5, 0.35), ("key-press", 10.05, 0.3), ("typing", 10.2, 0.3),
    ("click-soft", A("L4.search"), 0.5), ("click-soft", A("L4.write"), 0.5), ("typing", A("L4.write") + 0.15, 0.32),
    ("pop", A("L5.11") + 0.05, 0.5), ("whoosh-short", A("L5.by"), 0.4),
    ("whoosh-short", cut_turn + 0.25, 0.45), ("whoosh-short", A("L6.same"), 0.4), ("pop", A("L6.open"), 0.5),
    ("whoosh-cinematic", A("L6.automated") - 0.15, 0.35),
    ("pop", A("L7.visitor"), 0.45),
    ("click-soft", A("L7.catches"), 0.65), ("click-soft", A("L8.nobodys"), 0.65),
    ("whoosh-short", A("L8.it") - 0.05, 0.3), ("whoosh-short", A("L9.it") - 0.1, 0.3),
    ("click-soft", A("L9.budget"), 0.65), ("whoosh-short", A("L10.then") - 0.1, 0.3), ("click-soft", A("L10.3"), 0.65),
    ("whoosh-short", A("L11.it") - 0.1, 0.3), ("typing", A("L11.writes") + 0.2, 0.25), ("typing", A("L11.writes") + 1.2, 0.25),
    ("click-soft", A("L11.toured"), 0.65), ("whoosh-short", A("L11.sends") - 0.5, 0.3), ("click-soft", A("L11.6"), 0.65),
    ("whoosh-short", A("L12.it") - 0.15, 0.3), ("click-soft", A("L12.visit"), 0.65),
    ("whoosh-short", A("L12.reminds") - 0.45, 0.3), ("click-soft", A("L12.second"), 0.65),
    ("whoosh", A("L13.start") - 0.45, 0.45), ("pop", A("L13.615"), 0.5), ("ping", A("L13.visitor") + 0.1, 0.45),
    ("whoosh", cut_home - 0.05, 0.5), ("notification", A("L14.wants"), 0.45), ("pop", A("L14.wednesday"), 0.5),
    ("whoosh", cut_outro - 0.05, 0.45), ("pop", A("L15.every"), 0.4), ("pop", A("L16.nothing"), 0.4), ("pop", A("L17.monday"), 0.4),
    ("ping", A("L17.replies"), 0.35),
]
cmd = ["ffmpeg", "-y", "-v", "error"]
flt = []
for i, (f, t, v) in enumerate(SFX):
    cmd += ["-i", str(P / "assets/sfx" / f"{f}.mp3")]
    ms = int(max(0, t) * 1000)
    flt.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,volume={v},adelay={ms}|{ms}[s{i}]")
flt.append("".join(f"[s{i}]" for i in range(len(SFX))) + f"amix=inputs={len(SFX)}:normalize=0,apad,atrim=0:{END}[out]")
cmd += ["-filter_complex", ";".join(flt), "-map", "[out]", "-c:a", "pcm_s16le", str(P / "assets/sfx-mix.wav")]
subprocess.run(cmd, check=True)

# ---------- index.html ----------
hosts = []
for sid, s0, s1, z in SCENES:
    hosts.append(f'''      <div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html"
        data-start="{s0:.3f}" data-duration="{s1 - s0:.3f}" data-track-index="{0 if sid != 'clock' and z % 2 else (1 if sid != 'clock' else 2)}"
        data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index: {z}"></div>''')
hosts.append(f'''      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html"
        data-start="0" data-duration="{END:.3f}" data-track-index="3" data-track-kind="captions"
        data-width="1920" data-height="1080" style="z-index: 20"></div>''')
voice_len = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                  str(P / "assets/voice.wav")], capture_output=True, text=True).stdout)
idx = (B / "scenes" / "index.html").read_text()
idx = idx.replace("@@END@@", f"{END:.3f}").replace("@@HOSTS@@", "\n".join(hosts)).replace("@@VOICE@@", f"{min(voice_len, END):.3f}")
(P / "index.html").write_text(idx)

(B / "timing.json").write_text(json.dumps({"scenes": SCENES, "anchors": T, "words": words}, indent=1))
print(f"END {END}  cuts old {cut_old} turn {cut_turn} home {cut_home} outro {cut_outro}  groups {len(groups)}  sfx {len(SFX)}")
