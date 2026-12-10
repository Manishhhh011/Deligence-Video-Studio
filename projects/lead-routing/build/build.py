"""Build the lead-routing Short (1080x1920) from the narration.

  .venv/bin/python projects/lead-routing/build/voice.py
  .venv/bin/python scripts/transcribe.py projects/lead-routing/assets/voice.wav projects/lead-routing/build/words.raw.json
  .venv/bin/python projects/lead-routing/build/build.py

Scene sources: build/scenes/*.html with @@TOKENS@@ -> compositions/*.html (generated; edit the sources).
Every scene reads anchor times as at('L8.catches') = that word's start in the scene's local clock.
Vertical safe layout: panels y 120-1000, captions y 1040-1130, people / cards below, nothing key past x 960.
"""
import json, re, subprocess
from pathlib import Path

P = Path(__file__).resolve().parent.parent
B = P / "build"
lines = json.loads((B / "lines.json").read_text())
raw = json.loads((B / "words.raw.json").read_text())
W, H = 1080, 1920

def norm(w):
    return re.sub(r"[^a-z0-9]", "", w.lower())

def owner(w):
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

words = []
for ln in lines:
    toks = ln["cap"].split()
    cap = [c for c in toks if c != "|"]
    brk_after, k = set(), -1
    for c in toks:
        if c == "|": brk_after.add(k)
        else: k += 1
    brk_after.add(len(cap) - 1)
    ws = [w for w in raw if owner(w) == ln["id"]]
    if len(ws) == len(cap):
        times = [(w["start"], w["end"]) for w in ws]
    elif merged(cap, ws):
        times = merged(cap, ws)
    else:
        a = ws[0]["start"] if ws else ln["start"]; b = ws[-1]["end"] if ws else ln["end"]
        n = [len(norm(c)) + 1 for c in cap]; tot, acc, times = sum(n), 0, []
        for kk in n:
            times.append((a + (b - a) * acc / tot, a + (b - a) * (acc + kk) / tot)); acc += kk
        print(f"  {ln['id']}: {len(ws)} whisper vs {len(cap)} caption words -> spread")
    for i, (c, (s, e)) in enumerate(zip(cap, times)):
        words.append({"line": ln["id"], "text": c, "start": round(s, 3), "end": round(e, 3), "brk": i in brk_after})

T = {}
for ln in lines:
    T[f"{ln['id']}.start"] = ln["start"]; T[f"{ln['id']}.end"] = ln["end"]
for w in words:
    T.setdefault(f"{w['line']}.{norm(w['text'])}", w["start"])
L = {ln["id"]: ln for ln in lines}

END = round(L["L19"]["end"] + 1.25, 2)
cut_old = round(L["L4"]["start"] - 0.3, 2)
cut_turn = round(L["L7"]["start"] - 0.25, 2)
cut_call = round(T["L16.diego"] - 0.3, 2)
cut_outro = round(L["L17"]["start"] - 0.3, 2)
T.update({"cut_old": cut_old, "cut_turn": cut_turn, "cut_call": cut_call, "cut_outro": cut_outro, "END": END})
SCENES = [  # id, start, end, z, lane
    ("hook", 0.0, cut_old + 0.02, 1, 0),
    ("oldway", cut_old - 0.3, cut_turn + 0.4, 2, 1),
    ("flow", cut_turn, cut_call + 0.45, 3, 0),
    ("call", cut_call, cut_outro + 0.45, 4, 1),
    ("outro", cut_outro, END, 5, 0),
    ("leadcard", 0.0, round(T["L7.automated"] + 1.2, 2), 8, 2),
]

PERSON = (B / "person.js").read_text()
SORA = "@font-face { font-family: 'Sora'; src: url('assets/fonts/Sora-800.woff2') format('woff2'); font-weight: 800; font-style: normal; }"
CAST = {
    "broker": {"skin": "#9A6440", "hair": "bob", "hairColor": "#2A1C16", "jacket": "#C8962E", "shirt": "#F4F1EA", "lashes": True, "seed": 1},
    "diego": {"skin": "#C08A62", "hair": "wavy", "hairColor": "#1E1714", "jacket": "#1E2E4F", "shirt": "#EAF1F8", "stubble": True, "seed": 2},
    "lucia": {"skin": "#E2B48E", "hair": "ponytail", "hairColor": "#4A2E1E", "jacket": "#E07A5F", "shirt": "#FFF7EE", "lashes": True, "seed": 3},
    "carmen": {"skin": "#D4A27A", "hair": "long", "hairColor": "#15100E", "jacket": "#9E2F3C", "shirt": "#F7EFE9", "lashes": True, "seed": 4},
    "ava": {"skin": "#F1CDB0", "hair": "bun", "hairColor": "#C9A46A", "jacket": "#6B7684", "shirt": "#FFFFFF", "lashes": True, "seed": 5},
    "dev": {"skin": "#7A4E33", "hair": "short", "hairColor": "#120D0B", "jacket": "#2F5D50", "shirt": "#E8EEF2", "seed": 6},
    "ben": {"skin": "#EAC3A0", "hair": "short", "hairColor": "#6B4A2E", "jacket": "#3E5C8A", "shirt": "#F2F4F7", "seed": 7},
}

# ---------- vertical workflow canvas ----------
NODES = [  # id, section, x, y, label, sub, icon, kind
    ("n1", 1, 0, 130, "Website Form Lead", "Trigger · new inquiry", "form", "trigger"),
    ("n2", 1, 0, 320, "Find Contact in CRM", "Already someone's lead?", "search", "step"),
    ("n3", 2, 0, 590, "AI Read the Request", "Area · home type · buyer type", "spark", "ai"),
    ("n4", 2, 0, 780, "Match Agents", "Area + first-time buyers", "people", "step"),
    ("n5", 3, 0, 1050, "Check Agent Calendars", "Who is free now?", "cal", "step"),
    ("n6", 3, 0, 1240, "Assign Agent", "Best free match", "user", "step"),
    ("n7", 4, 0, 1510, "Text Agent the Summary", "Text message", "msg", "step"),
    ("n8", 4, 0, 1700, "Wait for Accept", "Up to 5 minutes", "clock", "step"),
    ("n9", 4, 0, 1960, "Update CRM", "Owner + notes", "db", "step"),
]
BRANCH = ("n8b", 330, 1835, "Next Agent", "If no reply in 5 min", "next")
SECTIONS = [  # n, y0, y1, colour, title, dark text
    (1, 0, 420, "#1C398E", "1 · Catch the lead", False),
    (2, 460, 880, "#246033", "2 · Understand the request", False),
    (3, 920, 1340, "#D0D24B", "3 · Pick who's free", True),
    (4, 1380, 2080, "#731386", "4 · Hand it over", False),
]
ICONS = {
    "form": '<rect x="14" y="8" width="36" height="48" rx="5"/><path d="M22 20h20M22 30h20M22 40h12"/>',
    "search": '<circle cx="28" cy="28" r="13"/><path d="M38 38l12 12"/><circle cx="28" cy="25" r="4"/><path d="M21 35c2-4 12-4 14 0"/>',
    "spark": '<path d="M32 8l5 15 15 5-15 5-5 15-5-15-15-5 15-5z"/><path d="M50 44l2 6 6 2-6 2-2 6-2-6-6-2 6-2z"/>',
    "people": '<circle cx="24" cy="22" r="8"/><circle cx="42" cy="24" r="7"/><path d="M10 50c2-10 26-10 28 0M34 48c2-8 18-8 20 0"/>',
    "cal": '<rect x="10" y="14" width="44" height="40" rx="5"/><path d="M10 26h44M22 8v10M42 8v10M20 36h8M36 36h8M20 46h8"/>',
    "user": '<circle cx="32" cy="22" r="10"/><path d="M14 54c2-14 34-14 36 0"/><path d="M44 36l6 6 10-12"/>',
    "msg": '<path d="M10 14h44v30H28l-10 10V44h-8z"/><path d="M20 26h24M20 34h16"/>',
    "clock": '<circle cx="32" cy="32" r="22"/><path d="M32 18v14l10 6"/>',
    "db": '<ellipse cx="32" cy="16" rx="18" ry="7"/><path d="M14 16v32c0 4 8 7 18 7s18-3 18-7V16"/><path d="M14 32c0 4 8 7 18 7s18-3 18-7"/>',
    "next": '<path d="M12 32h34M36 20l12 12-12 12"/>',
}
NS = 110  # node box size (world px)

def node_html(nid, x, y, label, sub, icon, kind):
    rad = "border-radius:11px 11px 11px 11px" + (";border-top-left-radius:40px;border-bottom-left-radius:40px" if kind == "trigger" else "")
    badge = (f'<div class="ai-b">AI</div><svg class="nwork" id="f-{nid}-work" viewBox="0 0 26 26"><path d="M13 3a10 10 0 0 1 10 10"/></svg>'
             if kind == "ai" else "")
    inp = "" if kind == "trigger" else '<div class="h h-in"></div>'
    out = '<div class="h h-out"></div>'
    if nid == "n8":
        out += '<div class="h h-side"></div>'
    return (f'<div class="node" id="f-{nid}" style="left:{x - NS/2}px;top:{y - NS/2}px">'
            f'<div class="nbox" style="{rad}">{inp}{out}{badge}'
            f'<svg class="nico" viewBox="0 0 64 64">{ICONS[icon]}</svg>'
            f'<div class="nring" id="f-{nid}-ring" style="{rad}"></div>'
            f'<div class="nchk" id="f-{nid}-chk"><svg viewBox="0 0 24 24"><path d="M6 12.5l4 4 8-9"/></svg></div></div>'
            f'<div class="nlab">{label}</div><div class="nsub">{sub}</div></div>')

def nodes_html():
    out = []
    for n, y0, y1, col, title, dark in SECTIONS:
        out.append(f'<div class="sec" id="f-sec{n}" style="left:-120px;top:{y0}px;width:640px;height:{y1-y0}px;'
                   f'background:{col}38;border:2px solid {col}"><div class="sec-t" style="background:{col};color:{"#0F1B2D" if dark else "#FFFFFF"}">{title}</div></div>')
    for nid, sec, x, y, label, sub, icon, kind in NODES:
        out.append(node_html(nid, x, y, label, sub, icon, kind))
    bid, bx, by, bl, bs, bi = BRANCH
    out.append(node_html(bid, bx, by, bl, bs, bi, "step").replace('class="node"', 'class="node branch"'))
    return "\n".join(out)

def wires_html():
    out = []
    for i in range(len(NODES) - 1):
        a, b = NODES[i], NODES[i + 1]
        y1, y2 = a[3] + NS / 2 + 7, b[3] - NS / 2 - 7
        d = f"M0 {y1} C0 {y1 + 50} 0 {y2 - 50} 0 {y2}"
        out.append(f'<path class="wire" d="{d}"/><path class="wire-g" id="f-w{i+1}" d="{d}" pathLength="100"/>')
    n8 = NODES[7]
    x1, y1, x2, y2 = NS / 2 + 7, n8[3], BRANCH[1], BRANCH[2] - NS / 2 - 7
    out.append(f'<path class="wire dash" d="M{x1} {y1} C{x1 + 160} {y1} {x2} {y1 + 20} {x2} {y2}"/>')
    return "\n".join(out)

FLOW = {n[0]: {"x": n[2], "y": n[3]} for n in NODES}
FLOW["n8b"] = {"x": BRANCH[1], "y": BRANCH[2]}

for sid, s0, s1, z, lane in SCENES:
    src = (B / "scenes" / f"{sid}.html").read_text()
    for k in re.findall(r"at\('([^']+)'\)|at\(\"([^\"]+)\"\)", src):
        k = k[0] or k[1]
        if k not in T:
            raise SystemExit(f"{sid}: unknown anchor {k}")
    rep = {"S0": f"{s0:.3f}", "DUR": f"{s1 - s0:.3f}", "T": json.dumps(T), "PERSON": PERSON, "SORA": SORA,
           "CAST": json.dumps(CAST), "NODES": nodes_html(), "WIRES": wires_html(), "FLOWNODES": json.dumps(FLOW)}
    src = re.sub(r"@@([A-Z0-9]+)@@", lambda m: rep[m.group(1)], src)
    (P / "compositions" / f"{sid}.html").write_text(
        f"<!-- Generated by build/build.py from build/scenes/{sid}.html. Edit the source, not this file. -->\n" + src)

# ---------- captions ----------
KEY = {"inbox", "5", "nobody", "lose", "westside", "firsttime", "free", "waiting", "automated", "catches", "crm", "owns",
       "request", "agents", "calendars", "showing", "diego", "summary", "next", "914", "seconds", "calling", "right"}
groups, cur = [], []
for w in words:
    cur.append(w)
    if w["brk"]:
        groups.append(cur); cur = []
cap_html, cap_js = [], []
for gi, g in enumerate(groups):
    s = max(0.1, g[0]["start"] - 0.06)
    nxt = groups[gi + 1][0]["start"] - 0.06 if gi + 1 < len(groups) else END
    e = min(nxt, g[-1]["end"] + 0.45)
    hit, spans = False, []
    for i, w in enumerate(g):
        t = w["text"].upper().rstrip(",.?:")
        key = norm(w["text"]) in KEY or (norm(w["text"]) == "west" and i + 1 < len(g))
        cls = ' class="k"' if key and not hit else ""
        hit = hit or key
        spans.append(f"<span{cls}>{t}</span>")
    chars = len(" ".join(w["text"] for w in g))
    fs = int(min(60, 800 / (chars * 0.7)))
    cap_html.append(f'<div id="cg{gi}" class="clip cap" data-start="{s:.3f}" data-duration="{e - s:.3f}">'
                    f'<span id="cg{gi}-in" class="cap-in" style="font-size: {fs}px">{" ".join(spans)}</span></div>')
    cap_js.append(f'tl.fromTo("#cg{gi}-in",{{opacity:0,y:14,scale:0.94}},{{opacity:1,y:0,scale:1,duration:0.16,ease:"expo.out"}},{s:.3f});')
cap = (B / "scenes" / "captions.html").read_text()
cap = cap.replace("@@GROUPS@@", "\n    ".join(cap_html)).replace("@@JS@@", "\n    ".join(cap_js)).replace("@@END@@", f"{END:.3f}")
(P / "compositions" / "captions.html").write_text("<!-- Generated by build/build.py from build/scenes/captions.html. -->\n" + cap)

# ---------- sfx ----------
def A(k): return T[k]
SFX = [
    ("pop", 0.5, 0.5), ("notification", 0.75, 0.3),
    ("pop", A("L2.everyone") + 0.1, 0.35), ("pop", A("L2.someone") + 0.05, 0.35),
    ("pop", A("L3.nobody"), 0.5),
    ("whoosh", cut_old - 0.32, 0.5),
    ("click-soft", A("L5.checks"), 0.45), ("click-soft", A("L5.west"), 0.4), ("click-soft", A("L5.firsttime"), 0.4),
    ("click-soft", A("L5.whos"), 0.45), ("key-press", A("L5.whos") + 0.5, 0.35),
    ("whoosh-short", A("L6.by"), 0.4), ("pop", A("L6.waiting"), 0.45),
    ("whoosh-short", A("L7.same") - 0.1, 0.4), ("whoosh-cinematic", A("L7.automated") - 0.2, 0.35),
    ("click-soft", A("L8.catches"), 0.65), ("whoosh-short", A("L9.it") - 0.1, 0.3), ("click-soft", A("L9.owns"), 0.65),
    ("whoosh-short", A("L10.it") - 0.1, 0.3), ("click-soft", A("L10.west"), 0.65),
    ("whoosh-short", A("L11.it") - 0.1, 0.3), ("click-soft", A("L11.firsttime"), 0.65),
    ("whoosh-short", A("L12.checks") - 0.1, 0.3), ("click-soft", A("L12.diego"), 0.65),
    ("click-soft", A("L13.assigns") + 0.1, 0.65), ("whoosh-short", A("L13.texts") - 0.2, 0.3), ("click-soft", A("L13.summary"), 0.65),
    ("whoosh-short", A("L14.no") - 0.1, 0.3),
    ("whoosh-short", A("L15.then") - 0.1, 0.3), ("click-soft", A("L15.crm"), 0.65),
    ("whoosh", A("L15.end") - 0.05, 0.4), ("pop", A("L16.914"), 0.5),
    ("whoosh", cut_call - 0.05, 0.45), ("notification", A("L16.calling"), 0.35),
    ("whoosh", cut_outro - 0.05, 0.45), ("pop", A("L17.every"), 0.4), ("pop", A("L18.nobody"), 0.4), ("pop", A("L19.each"), 0.4),
    ("ping", A("L19.right"), 0.35),
]
cmd, flt = ["ffmpeg", "-y", "-v", "error"], []
for i, (f, t, v) in enumerate(SFX):
    cmd += ["-i", str(P / "assets/sfx" / f"{f}.mp3")]
    ms = int(max(0, t) * 1000)
    flt.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,volume={v},adelay={ms}|{ms}[s{i}]")
flt.append("".join(f"[s{i}]" for i in range(len(SFX))) + f"amix=inputs={len(SFX)}:normalize=0,apad,atrim=0:{END}[out]")
cmd += ["-filter_complex", ";".join(flt), "-map", "[out]", "-c:a", "pcm_s16le", str(P / "assets/sfx-mix.wav")]
subprocess.run(cmd, check=True)

# ---------- index ----------
hosts = []
for sid, s0, s1, z, lane in SCENES:
    hosts.append(f'''      <div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html"
        data-start="{s0:.3f}" data-duration="{s1 - s0:.3f}" data-track-index="{lane}"
        data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {z}"></div>''')
hosts.append(f'''      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html"
        data-start="0" data-duration="{END:.3f}" data-track-index="3" data-track-kind="captions"
        data-width="{W}" data-height="{H}" style="z-index: 20"></div>''')
voice_len = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                  str(P / "assets/voice.wav")], capture_output=True, text=True).stdout)
idx = (B / "scenes" / "index.html").read_text()
idx = idx.replace("@@END@@", f"{END:.3f}").replace("@@HOSTS@@", "\n".join(hosts)).replace("@@VOICE@@", f"{min(voice_len, END):.3f}")
(P / "index.html").write_text(idx)
(B / "timing.json").write_text(json.dumps({"scenes": SCENES, "anchors": T, "words": words}, indent=1))
print(f"END {END}  cuts old {cut_old} turn {cut_turn} call {cut_call} outro {cut_outro}  groups {len(groups)}  sfx {len(SFX)}")
