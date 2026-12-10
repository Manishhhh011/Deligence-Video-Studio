"""Markup for the five-stage map. Each stage shows a crop of a real still from the recording."""
STAGES = [  # title, still, crop centre x, y, crop width (source px)
    ("Find companies", "S01", 1460, 380, 900),
    ("Filter &amp; qualify", "S06", 1185, 600, 1000),
    ("Find an email", "S10", 1120, 520, 1200),
    ("Draft a message", "S14", 1000, 560, 1000),
    ("Save the results", "S14", 1547, 300, 640),
]
XS = [230, 595, 960, 1325, 1690]
CSS = r'''
    .st { position: absolute; width: 320px; opacity: 0; }
    .st .th { position: relative; width: 320px; height: 200px; overflow: hidden; border-radius: 18px; border: 2px solid #2c3442; background: #0b0e13; }
    .st .th img { position: absolute; }
    .st .ring { position: absolute; left: -4px; top: -4px; width: 328px; height: 208px; border-radius: 20px; border: 4px solid #ff6d5a; opacity: 0;
                box-shadow: 0 0 26px rgba(255,109,90,0.5); }
    .st .nm { margin-top: 18px; text-align: center; font-size: 34px; font-weight: 800; }
    .st .no { position: absolute; left: 12px; top: 10px; width: 44px; height: 44px; border-radius: 12px; background: #ff6d5a; color: #0b0e13;
              font-weight: 900; font-size: 28px; text-align: center; line-height: 44px; }
    .st-line { position: absolute; left: 230px; top: 0; height: 4px; width: 1460px; background: #2c3442; transform-origin: 0 50%; }
'''
def markup(prefix, top=330):
    out = [f'    <div id="{prefix}-line" class="st-line" style="top:{top + 100}px"></div>']
    for i, ((name, img, cx, cy, rw), x) in enumerate(zip(STAGES, XS)):
        s = 320 / rw
        w = 1920 * s
        left = 160 - cx * s
        tp = 100 - cy * s
        out.append(
            f'    <div id="{prefix}-s{i}" class="st" style="left:{x - 160}px;top:{top}px">'
            f'<div class="th"><img src="assets/stills/{img}.png" alt="" style="width:{w:.1f}px;left:{left:.1f}px;top:{tp:.1f}px" />'
            f'<div class="no">{i + 1}</div></div><div id="{prefix}-r{i}" class="ring"></div><div class="nm">{name}</div></div>')
    return "\n".join(out)
