"""Build the tenant-repairs Short (1080x1920) from the narration.

  .venv/bin/python projects/tenant-repairs/build/voice.py
  .venv/bin/python projects/tenant-repairs/build/est_words.py   (no Whisper model: word times estimated inside measured line times)
  .venv/bin/python projects/tenant-repairs/build/build.py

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

# repeated words in a line: "L6.voicemail#2"
from collections import Counter
for ln in lines:
    seen = Counter()
    for w in words:
        if w["line"] == ln["id"]:
            k = norm(w["text"]); seen[k] += 1; T[f"{ln['id']}.{k}#{seen[k]}"] = w["start"]

END = round(L["L19"]["end"] + 1.3, 2)
cut_old = round(L["L4"]["start"] - 0.3, 2)
cut_turn = round(L["L7"]["start"] - 0.25, 2)
cut_pay = round(T["L16.water"] - 0.15, 2)
cut_outro = round(L["L17"]["start"] - 0.3, 2)
T.update({"cut_old": cut_old, "cut_turn": cut_turn, "cut_pay": cut_pay, "cut_outro": cut_outro, "END": END})
SCENES = [  # id, start, end, z, lane
    ("hook", 0.0, cut_old + 0.02, 1, 0),
    ("oldway", cut_old - 0.3, cut_turn + 0.4, 2, 1),
    ("flow", cut_turn, cut_pay + 0.45, 3, 0),
    ("pay", cut_pay, cut_outro + 0.45, 4, 1),
    ("outro", cut_outro, END, 5, 0),
    ("clock", 0.0, round(T["L7.automated"] + 1.2, 2), 8, 2),
]

TOON = (B / "toon.js").read_text()
SORA = "@font-face { font-family: 'Sora'; src: url('assets/fonts/Sora-800.woff2') format('woff2'); font-weight: 800; font-style: normal; }"
CAST = {  # toon kit looks (new for this video)
    "manager": {"skin": "#F3D3BC", "shade": "#DDB298", "hair": "#7B3F1E", "hairStyle": "bob", "freckles": "#B9774F",
                "jacket": "#6E9ACB", "jacketShade": "#4C76A6", "tee": "#FFFFFF"},
    "plumber": {"skin": "#C68B5E", "shade": "#A46D44", "hair": "#2A221C", "hairStyle": "swoop",
                "jacket": "#24364F", "jacketShade": "#16233A", "tee": "#E8EDF2"},
}

# ---------- vertical workflow canvas ----------
NODES = [  # id, section, x, y, label, sub, icon, kind
    ("n1", 1, 0, 130, "Tenant Text", "Trigger · text message", "chat", "trigger"),
    ("n2", 1, 0, 320, "Find Unit in CRM", "Unit 3B · lease · tenant", "house", "step"),
    ("n3", 2, 0, 590, "AI Read Text + Photo", "What, where, how bad", "spark", "ai"),
    ("n4", 2, 0, 780, "Urgent or Routine?", "Plumbing leak · urgent", "list", "step"),
    ("n5", 3, 0, 1050, "Send Shut-off Steps", "Saved steps for Unit 3B", "note", "step"),
    ("n6", 3, 0, 1240, "Book On-call Plumber", "First open slot", "cal", "step"),
    ("n7", 3, 0, 1430, "Text Tenant the Time", "Plumber at 8:15 AM", "phone", "step"),
    ("n8", 4, 0, 1700, "Schedule Small Repairs", "Door + bulb · Thursday", "cal", "step"),
    ("n9", 4, 0, 1890, "Log Work Orders", "All 3 in the CRM", "db", "step"),
]
SECTIONS = [  # n, y0, y1, colour, title, dark text
    (1, 0, 420, "#1C398E", "1 · Catch the request", False),
    (2, 460, 880, "#246033", "2 · Sort it", False),
    (3, 920, 1530, "#D0D24B", "3 · Handle the urgent one", True),
    (4, 1570, 1990, "#731386", "4 · Everything else", False),
]
ICONS = {
    "chat": '<path d="M10 14h44v28H30l-12 10v-10h-8z"/><path d="M20 24h24M20 32h16"/>',
    "house": '<path d="M10 30L32 12l22 18"/><path d="M16 26v28h32V26"/><path d="M28 54V40h8v14"/>',
    "folder": '<path d="M8 16h18l5 6h25v32H8z"/><path d="M8 28h48"/>',
    "doc": '<path d="M14 8h26l12 12v36H14z"/><path d="M40 8v12h12M22 30h22M22 38h16"/><path d="M21 49c4-6 7-6 8-2s4 3 7-1 5-2 7 1"/>',
    "cal": '<rect x="10" y="14" width="44" height="40" rx="5"/><path d="M10 26h44M22 8v12M42 8v12M20 36h6M30 36h6M40 36h6M20 45h6M30 45h6"/>',
    "pen": '<path d="M42 10l12 12-26 26-14 4 4-14z"/><path d="M36 16l12 12M10 58h44"/>',
    "phone": '<rect x="20" y="6" width="24" height="52" rx="5"/><path d="M28 50h8"/><path d="M26 20h12M26 28h8"/>',
    "mic": '<rect x="23" y="8" width="18" height="30" rx="9"/><path d="M14 30c0 10 8 17 18 17s18-7 18-17M32 47v9M22 56h20"/>',
    "text": '<path d="M10 14h44M10 26h44M10 38h30M10 50h20"/>',
    "search": '<circle cx="28" cy="28" r="13"/><path d="M38 38l12 12"/><circle cx="28" cy="25" r="4"/><path d="M21 35c2-4 12-4 14 0"/>',
    "spark": '<path d="M32 8l5 15 15 5-15 5-5 15-5-15-15-5 15-5z"/><path d="M50 44l2 6 6 2-6 2-2 6-2-6-6-2 6-2z"/>',
    "db": '<ellipse cx="32" cy="16" rx="18" ry="7"/><path d="M14 16v32c0 4 8 7 18 7s18-3 18-7V16"/><path d="M14 32c0 4 8 7 18 7s18-3 18-7"/>',
    "note": '<path d="M14 8h26l12 12v36H14z"/><path d="M40 8v12h12M22 32h22M22 42h16"/>',
    "list": '<path d="M12 16l4 4 8-8M12 34l4 4 8-8M12 52l4 4 8-8M30 16h24M30 34h24M30 52h18"/>',
    "bell": '<path d="M18 44V30c0-9 6-16 14-16s14 7 14 16v14l5 5H13z"/><path d="M27 53c1 3 3 5 5 5s4-2 5-5M32 8v6"/>',
}
NS = 110  # node box size (world px)

def node_html(nid, x, y, label, sub, icon, kind):
    rad = "border-radius:11px 11px 11px 11px" + (";border-top-left-radius:40px;border-bottom-left-radius:40px" if kind == "trigger" else "")
    badge = (f'<div class="ai-b">AI</div><svg class="nwork" id="f-{nid}-work" viewBox="0 0 26 26"><path d="M13 3a10 10 0 0 1 10 10"/></svg>'
             if kind == "ai" else "")
    inp = "" if kind == "trigger" else '<div class="h h-in"></div>'
    out = '<div class="h h-out"></div>'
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
    return "\n".join(out)

def wires_html():
    out = []
    for i in range(len(NODES) - 1):
        a, b = NODES[i], NODES[i + 1]
        y1, y2 = a[3] + NS / 2 + 7, b[3] - NS / 2 - 7
        d = f"M0 {y1} C0 {y1 + 50} 0 {y2 - 50} 0 {y2}"
        dash = ""
        out.append(f'<path class="wire" d="{d}"{dash}/><path class="wire-g" id="f-w{i+1}" d="{d}" pathLength="100"/>')
    return "\n".join(out)

FLOW = {n[0]: {"x": n[2], "y": n[3]} for n in NODES}

for sid, s0, s1, z, lane in SCENES:
    src = (B / "scenes" / f"{sid}.html").read_text()
    for k in re.findall(r"at\('([^']+)'\)|at\(\"([^\"]+)\"\)", src):
        k = k[0] or k[1]
        if k not in T:
            raise SystemExit(f"{sid}: unknown anchor {k}")
    rep = {"S0": f"{s0:.3f}", "DUR": f"{s1 - s0:.3f}", "T": json.dumps(T), "TOON": TOON, "SORA": SORA,
           "CAST": json.dumps(CAST), "NODES": nodes_html(), "WIRES": wires_html(), "FLOWNODES": json.dumps(FLOW)}
    src = re.sub(r"@@([A-Z0-9]+)@@", lambda m: rep[m.group(1)], src)
    (P / "compositions" / f"{sid}.html").write_text(
        f"<!-- Generated by build/build.py from build/scenes/{sid}.html. Edit the source, not this file. -->\n" + src)

# ---------- captions ----------
KEY = {"3", "8", "squeaky", "bulb", "leak", "floor", "thread", "noon", "plumbers", "voicemail", "automated",
       "texts", "catches", "crm", "photo", "urgent", "shutoff", "books", "oncall", "time", "thursday", "logged",
       "720", "off", "way", "repairs", "line", "small", "slot", "request", "lost"}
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
        key = norm(w["text"]) in KEY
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
    ("whoosh-short", 0.25, 0.35),
    ("notification", A("L1.texts"), 0.35),
    ("pop", A("L2.squeaky"), 0.35), ("pop", A("L2.dead"), 0.35), ("pop", A("L2.leak"), 0.4),
    ("click-soft", A("L3.floor"), 0.4), ("ping", A("L3.floor") + 0.15, 0.25),
    ("whoosh", cut_old - 0.05, 0.45),
    ("click-soft", A("L4.thread"), 0.35), ("click-soft", A("L5.noon"), 0.35),
    ("typing", A("L5.and"), 0.3), ("click-soft", A("L5.calling"), 0.35),
    ("notification", A("L6.voicemail#1"), 0.35), ("notification", A("L6.voicemail#2"), 0.4),
    ("whoosh-short", A("L7.same") - 0.1, 0.4), ("pop", A("L7.with") - 0.1, 0.4), ("whoosh", A("L7.automated") - 0.2, 0.4),
    ("pop", A("L8.tenant"), 0.35), ("click-soft", A("L9.catches"), 0.45),
    ("click-soft", A("L10.crm"), 0.45), ("click-soft", A("L11.photo"), 0.45), ("click-soft", A("L11.plumbing"), 0.45),
    ("click-soft", A("L12.sink"), 0.45), ("click-soft", A("L13.slot"), 0.45), ("click-soft", A("L13.time"), 0.45),
    ("click-soft", A("L14.thursday"), 0.45), ("click-soft", A("L15.logged"), 0.45),
    ("whoosh", cut_pay - 0.05, 0.45), ("ping", A("L16.off"), 0.35), ("pop", A("L16.way"), 0.4),
    ("whoosh", cut_outro - 0.05, 0.45), ("pop", A("L17.urgent"), 0.4), ("pop", A("L18.small"), 0.4), ("pop", A("L19.and"), 0.4),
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
print(f"END {END}  cuts old {cut_old} turn {cut_turn} pay {cut_pay} outro {cut_outro}  groups {len(groups)}  sfx {len(SFX)}")
