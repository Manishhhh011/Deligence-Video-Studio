// Toon kit (ported from the Deligence Shorts kit: toon() / toonHead()), classic-script version.
// Pure functions of their arguments and t; build.py inlines this into every scene that draws a character.
// Change from the kit: the phone pose has no screen glow (house style bans glows).
// Added for listing-questions: hairStyle 'bun' and an 'earrings' colour option.
// Added for tenant-repairs: hairStyle 'bob' (shoulder-length, wavy ends) and a 'freckles' colour option.
var Toon = (function () {
  var ctx = null, TAU = Math.PI * 2;
  function setCtx(c) { ctx = c; }
  function lerp(a, b, t) { return a + (b - a) * t; }
  function rgba(hex, a) { var n = parseInt(hex.slice(1), 16); return 'rgba(' + (n >> 16) + ',' + ((n >> 8) & 255) + ',' + (n & 255) + ',' + a + ')'; }
  function rr(x, y, w, h, r) { ctx.beginPath(); ctx.roundRect(x, y, w, h, r); }
  function circle(x, y, r, fill) { ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fillStyle = fill; ctx.fill(); }
  function line(pts, color, w) {
    ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]);
    for (var i = 1; i < pts.length; i++) ctx.lineTo(pts[i][0], pts[i][1]);
    ctx.strokeStyle = color; ctx.lineWidth = w; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.stroke();
  }

  /** expr: neutral | happy | shock | worried | talk | sleep */
  function head(hx, hy, s, t, o) {
    o = o || {};
    var expr = o.expr || 'neutral', look = o.look || 0, skin = o.skin || '#F2C9A5', hair = o.hair || '#1E1A22',
      hairStyle = o.hairStyle || 'swoop', tilt = o.tilt || 0, talk = o.talk || 0;
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(tilt); ctx.scale(s, s);
    var sh = ctx.createLinearGradient(-90, 0, 95, 0); sh.addColorStop(0, skin); sh.addColorStop(0.65, skin); sh.addColorStop(1, o.shade || '#D9A37E');
    if (hairStyle === 'long') { ctx.fillStyle = hair; ctx.beginPath(); ctx.moveTo(-100, -40); ctx.quadraticCurveTo(-120, 120, -80, 150); ctx.lineTo(80, 150); ctx.quadraticCurveTo(120, 120, 100, -40); ctx.closePath(); ctx.fill(); }
    if (hairStyle === 'bob') {
      ctx.fillStyle = hair; ctx.beginPath(); ctx.moveTo(-98, -40); ctx.bezierCurveTo(-124, 20, -122, 70, -108, 92);
      ctx.quadraticCurveTo(-92, 108, -76, 92); ctx.quadraticCurveTo(-62, 108, -46, 94); ctx.lineTo(46, 94);
      ctx.quadraticCurveTo(62, 108, 76, 92); ctx.quadraticCurveTo(92, 108, 108, 92); ctx.bezierCurveTo(122, 70, 124, 20, 98, -40); ctx.closePath(); ctx.fill();
    }
    for (var e = -1; e <= 1; e += 2) { ctx.beginPath(); ctx.ellipse(e * 88, 8, 14, 22, 0, 0, TAU); ctx.fillStyle = e < 0 ? skin : (o.shade || '#D9A37E'); ctx.fill(); }
    ctx.beginPath(); ctx.moveTo(-86, -20); ctx.bezierCurveTo(-90, 60, -50, 105, 0, 108); ctx.bezierCurveTo(50, 105, 90, 60, 86, -20); ctx.bezierCurveTo(86, -110, -86, -110, -86, -20); ctx.fillStyle = sh; ctx.fill();
    ctx.fillStyle = hair; ctx.beginPath();
    if (hairStyle === 'bun') {
      // hair pulled back into a high bun: a smooth cap with a side part and a round bun on top
      ctx.beginPath(); ctx.arc(10, -128, 44, 0, TAU); ctx.fill();
      ctx.beginPath(); ctx.moveTo(-90, -4); ctx.bezierCurveTo(-104, -100, -30, -126, 12, -120); ctx.bezierCurveTo(70, -114, 106, -80, 90, -4);
      ctx.bezierCurveTo(80, -50, 52, -70, 14, -70); ctx.bezierCurveTo(-30, -70, -76, -50, -90, -4); ctx.fill();
      ctx.strokeStyle = 'rgba(0,0,0,0.18)'; ctx.lineWidth = 4; ctx.beginPath(); ctx.arc(10, -128, 26, 3.6, 5.6); ctx.stroke();
      ctx.beginPath();
    }
    else if (hairStyle === 'curly') {
      // short tight curls: a cap plus a ring of small bumps along the hairline
      ctx.moveTo(-90, -10); ctx.bezierCurveTo(-104, -96, -40, -124, 0, -122); ctx.bezierCurveTo(40, -124, 104, -96, 90, -10);
      ctx.bezierCurveTo(78, -48, 50, -62, 0, -60); ctx.bezierCurveTo(-50, -62, -78, -48, -90, -10); ctx.fill();
      for (var ci = 0; ci <= 12; ci++) { var ca = Math.PI * (1.02 + 0.96 * ci / 12); ctx.beginPath(); ctx.arc(Math.cos(ca) * 92, -30 + Math.sin(ca) * 86, 22, 0, TAU); ctx.fill(); }
      for (ci = 0; ci <= 8; ci++) { var cb = Math.PI * (1.12 + 0.76 * ci / 8); ctx.beginPath(); ctx.arc(Math.cos(cb) * 60, -46 + Math.sin(cb) * 74, 20, 0, TAU); ctx.fill(); }
      ctx.beginPath();
    }
    else if (hairStyle === 'long' || hairStyle === 'bob') { ctx.moveTo(-92, 10); ctx.bezierCurveTo(-100, -110, 100, -120, 94, 10); ctx.bezierCurveTo(70, -50, 0, -70, -30, -55); ctx.bezierCurveTo(-60, -40, -80, -20, -92, 10); }
    else { ctx.moveTo(-90, -5); ctx.bezierCurveTo(-110, -90, -40, -128, 20, -118); ctx.bezierCurveTo(80, -110, 108, -70, 92, -5); ctx.bezierCurveTo(80, -45, 60, -62, 30, -62); ctx.bezierCurveTo(10, -40, -40, -45, -62, -60); ctx.bezierCurveTo(-75, -40, -84, -25, -90, -5); }
    ctx.fill();
    if (o.freckles) { var FR = [[50, 22], [63, 16], [58, 32], [44, 34], [70, 28]]; for (var fe = -1; fe <= 1; fe += 2) for (var fi = 0; fi < FR.length; fi++) circle(fe * FR[fi][0], FR[fi][1], 2.8, o.freckles); }
    if (o.earrings) for (var ee = -1; ee <= 1; ee += 2) { circle(ee * 90, 36, 9, o.earrings); }
    var by = { shock: -54, worried: -44, happy: -42, neutral: -42, talk: -44, sleep: -38 }[expr]; if (by === undefined) by = -42;
    var inner = expr === 'worried' ? -8 : expr === 'shock' ? -4 : 2;
    ctx.strokeStyle = hair; ctx.lineWidth = 8; ctx.lineCap = 'round';
    for (e = -1; e <= 1; e += 2) { ctx.beginPath(); ctx.moveTo(e * 62, by + 4); ctx.lineTo(e * 20, by + inner); ctx.stroke(); }
    var blink = Math.abs(Math.sin(t * 1.1 + 0.7)) > 0.985;
    for (e = -1; e <= 1; e += 2) {
      var ex = e * 38, ey = -14;
      if (expr === 'sleep' || blink) { ctx.beginPath(); ctx.arc(ex, ey, 13, 0.15 * Math.PI, 0.85 * Math.PI); ctx.strokeStyle = '#2A1E1A'; ctx.lineWidth = 5; ctx.stroke(); continue; }
      if (expr === 'happy') { ctx.beginPath(); ctx.arc(ex, ey + 6, 14, 1.15 * Math.PI, 1.85 * Math.PI); ctx.strokeStyle = '#2A1E1A'; ctx.lineWidth = 6; ctx.stroke(); continue; }
      var big = expr === 'shock' ? 1.25 : 1;
      ctx.beginPath(); ctx.ellipse(ex, ey, 17 * big, 20 * big, 0, 0, TAU); ctx.fillStyle = '#FFFFFF'; ctx.fill();
      circle(ex + look * 6, ey + 2, 10 * (expr === 'shock' ? 0.8 : 1), '#231A18'); circle(ex + look * 6 + 3, ey - 2, 3, '#FFFFFF');
    }
    if (o.glasses) {
      ctx.strokeStyle = o.glasses; ctx.lineWidth = 5;
      for (e = -1; e <= 1; e += 2) { ctx.beginPath(); ctx.arc(e * 38, -12, 27, 0, TAU); ctx.stroke(); }
      ctx.beginPath(); ctx.moveTo(-12, -16); ctx.quadraticCurveTo(0, -24, 12, -16); ctx.stroke();
      for (e = -1; e <= 1; e += 2) { ctx.beginPath(); ctx.moveTo(e * 65, -16); ctx.lineTo(e * 84, -20); ctx.stroke(); }
    }
    ctx.beginPath(); ctx.moveTo(4, 8); ctx.quadraticCurveTo(14, 30, 0, 34); ctx.strokeStyle = 'rgba(120,70,45,0.6)'; ctx.lineWidth = 4; ctx.stroke();
    ctx.fillStyle = '#5A2321'; ctx.strokeStyle = '#5A2321'; ctx.lineWidth = 5;
    var m = talk > 0 ? 0.3 + 0.7 * Math.abs(Math.sin(t * 13)) : 0;
    if (expr === 'shock') { ctx.beginPath(); ctx.ellipse(0, 64, 15, 21, 0, 0, TAU); ctx.fill(); }
    else if (expr === 'happy') {
      ctx.beginPath(); ctx.moveTo(-30, 56); ctx.quadraticCurveTo(0, 90, 30, 56); ctx.closePath(); ctx.fill(); ctx.fillStyle = '#FFFFFF'; ctx.fillRect(-20, 57, 40, 7);
      for (e = -1; e <= 1; e += 2) { ctx.beginPath(); ctx.ellipse(e * 56, 34, 14, 8, 0, 0, TAU); ctx.fillStyle = 'rgba(240,120,120,0.35)'; ctx.fill(); }
    }
    else if (expr === 'worried') { ctx.beginPath(); ctx.moveTo(-22, 66); ctx.quadraticCurveTo(-8, 56, 0, 64); ctx.quadraticCurveTo(10, 72, 22, 62); ctx.stroke(); }
    else if (expr === 'sleep') { ctx.beginPath(); ctx.ellipse(4, 64, 8, 6, 0, 0, TAU); ctx.fill(); }
    else if (talk > 0) { ctx.beginPath(); ctx.ellipse(0, 62, 20, 6 + 14 * m, 0, 0, TAU); ctx.fill(); }
    else { ctx.beginPath(); ctx.moveTo(-18, 62); ctx.quadraticCurveTo(0, 70, 18, 62); ctx.stroke(); }
    ctx.restore();
  }

  /** waist-up person. pose: idle | phone | cheer | head | mug. y = waist line. p = pose progress 0..1 (cheer) */
  function toon(x, y, s, t, o) {
    o = o || {};
    var pose = o.pose || 'idle', a = o.a === undefined ? 1 : o.a, p = o.p === undefined ? 1 : o.p,
      skin = o.skin || '#F2C9A5', jacket = o.jacket || '#34497A', tee = o.tee || '#F4EFE6', screen = o.screen || '#FFFFFF';
    if (a <= 0) return;
    ctx.save(); ctx.globalAlpha *= a; ctx.translate(x, y); ctx.scale(s, s);
    var bob = Math.sin(t * 2) * 3;
    var arm = function (pts, w) { w = w || 62; line(pts, jacket, w); line(pts, 'rgba(0,0,0,0.12)', w * 0.25); };
    var hand = function (hx, hy, r) { circle(hx, hy, r || 30, skin); };
    if (pose === 'cheer') { for (var e = -1; e <= 1; e += 2) { arm([[e * 135, -200 + bob], [e * lerp(170, 230, p), lerp(-60, -330, p)], [e * lerp(160, 190, p), lerp(60, -470, p)]]); hand(e * lerp(160, 190, p), lerp(60, -480, p), 34); } }
    ctx.beginPath(); ctx.moveTo(-175, 40); ctx.lineTo(-170, -150 + bob); ctx.bezierCurveTo(-160, -205 + bob, -110, -222 + bob, -60, -228 + bob); ctx.lineTo(60, -228 + bob); ctx.bezierCurveTo(110, -222 + bob, 160, -205 + bob, 170, -150 + bob); ctx.lineTo(175, 40); ctx.closePath();
    var jg = ctx.createLinearGradient(-170, 0, 170, 0); jg.addColorStop(0, jacket); jg.addColorStop(1, o.jacketShade || '#15203A'); ctx.fillStyle = jg; ctx.fill();
    ctx.beginPath(); ctx.moveTo(-58, -228 + bob); ctx.lineTo(58, -228 + bob); ctx.lineTo(28, 40); ctx.lineTo(-28, 40); ctx.closePath(); ctx.fillStyle = tee; ctx.fill();
    for (e = -1; e <= 1; e += 2) { ctx.beginPath(); ctx.moveTo(e * 58, -228 + bob); ctx.lineTo(e * 30, -120); ctx.lineTo(e * 58, -90); ctx.lineTo(e * 34, 40); ctx.strokeStyle = 'rgba(255,255,255,0.12)'; ctx.lineWidth = 4; ctx.stroke(); }
    rr(-30, -262 + bob, 60, 50, 14); ctx.fillStyle = o.shade || '#E2B08C'; ctx.fill();
    head(0, -345 + bob, 1, t, { expr: o.expr, look: o.look, skin: skin, shade: o.shade, hair: o.hair, hairStyle: o.hairStyle, glasses: o.glasses, earrings: o.earrings, freckles: o.freckles, talk: o.talk, tilt: pose === 'head' ? 0 : Math.sin(t * 1.5) * 0.02 });
    if (pose === 'phone') {
      arm([[150, -170 + bob], [175, 20], [90, -95]]); hand(84, -100, 30);
      ctx.save(); ctx.translate(70, -150); ctx.rotate(-0.18); rr(-42, -78, 84, 150, 14); ctx.fillStyle = '#20242E'; ctx.fill();
      rr(-35, -70, 70, 134, 10); ctx.fillStyle = screen; ctx.fill(); ctx.restore();
      arm([[-150, -170 + bob], [-160, 30], [-10, -110]]); hand(-4, -112, 26); line([[10, -120], [36, -134]], skin, 14);
    } else if (pose === 'head') {
      for (e = -1; e <= 1; e += 2) { arm([[e * 140, -190 + bob], [e * 235, -290], [e * 110, -430]]); hand(e * 104, -432, 32); }
    } else if (pose === 'mug') {
      arm([[-150, -170 + bob], [-178, 40]]);
      rr(62, -262, 76, 86, 12); ctx.fillStyle = '#FFFFFF'; ctx.fill(); ctx.strokeStyle = '#C9D2DC'; ctx.lineWidth = 3; ctx.stroke();
      ctx.beginPath(); ctx.arc(142, -220, 18, -1.2, 1.2); ctx.strokeStyle = '#FFFFFF'; ctx.lineWidth = 9; ctx.stroke();
      rr(62, -262, 76, 18, 8); ctx.fillStyle = '#22D3EE'; ctx.fill();
      arm([[150, -170 + bob], [205, -60], [100, -190]]); hand(96, -196, 30);
    } else if (pose === 'idle') { for (e = -1; e <= 1; e += 2) arm([[e * 150, -170 + bob], [e * 178, 40]]); }
    ctx.restore();
  }
  return { setCtx: setCtx, toon: toon, head: head, rgba: rgba };
})();
