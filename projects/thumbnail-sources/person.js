// Person kit: semi-realistic illustrated people, waist-up, drawn on canvas. Pure function of (args, t).
// Origin = centre of the waist. At s = 1 the figure is ~500 px tall (waist to crown).
// expr: neutral | happy | smile | worried | shock | talk     pose: idle | desk | phone | head | hold | cheer | wave
// look: {x,y} pupils -1..1.  hair: short | wavy | bob | long | ponytail | bun
var Person = (function () {
  var c = null, TAU = Math.PI * 2;
  function setCtx(x) { c = x; }
  function mix(h1, h2, k) {
    var a = parseInt(h1.slice(1), 16), b = parseInt(h2.slice(1), 16);
    var r = Math.round(((a >> 16) & 255) * (1 - k) + ((b >> 16) & 255) * k),
      g = Math.round(((a >> 8) & 255) * (1 - k) + ((b >> 8) & 255) * k),
      bl = Math.round((a & 255) * (1 - k) + (b & 255) * k);
    return 'rgb(' + r + ',' + g + ',' + bl + ')';
  }
  function dark(h, k) { return mix(h, '#000000', k); }
  function light(h, k) { return mix(h, '#FFFFFF', k); }
  function ell(x, y, rx, ry, fill, rot) { c.beginPath(); c.ellipse(x, y, rx, ry, rot || 0, 0, TAU); c.fillStyle = fill; c.fill(); }
  function limb(pts, w, col) {
    c.beginPath(); c.moveTo(pts[0][0], pts[0][1]);
    if (pts.length === 3) c.quadraticCurveTo(pts[1][0], pts[1][1], pts[2][0], pts[2][1]);
    else for (var i = 1; i < pts.length; i++) c.lineTo(pts[i][0], pts[i][1]);
    c.lineCap = 'round'; c.lineJoin = 'round'; c.lineWidth = w; c.strokeStyle = col; c.stroke();
  }
  // an arm: shoulder -> elbow -> wrist, sleeve + hand
  function arm(sh, el, wr, o, hand) {
    limb([sh, el], 48, o.jacket);
    limb([el, wr], 42, o.jacket);
    limb([[el[0] + 6, el[1]], [wr[0] + 6, wr[1]]], 10, dark(o.jacket, 0.18));
    // cuff
    var dx = wr[0] - el[0], dy = wr[1] - el[1], L = Math.hypot(dx, dy) || 1;
    var cx = wr[0] - dx / L * 4, cy = wr[1] - dy / L * 4;
    ell(cx, cy, 20, 20, o.shirt);
    if (hand !== false) {
      var hx = wr[0] + dx / L * 22, hy = wr[1] + dy / L * 22, ang = Math.atan2(dy, dx);
      ell(hx, hy, 19, 24, o.skin, ang + Math.PI / 2);
      ell(hx + Math.cos(ang - 1.2) * 16, hy + Math.sin(ang - 1.2) * 16, 7, 12, dark(o.skin, 0.06), ang);
    }
  }
  function hairBack(o, s) {
    var h = o.hairColor;
    c.fillStyle = h; c.beginPath();
    if (o.hair === 'long') { c.moveTo(-70, -455); c.bezierCurveTo(-92, -380, -84, -300, -66, -268); c.lineTo(66, -268); c.bezierCurveTo(84, -300, 92, -380, 70, -455); c.closePath(); c.fill(); }
    else if (o.hair === 'bob') { c.moveTo(-70, -460); c.bezierCurveTo(-86, -400, -80, -352, -62, -340); c.lineTo(62, -340); c.bezierCurveTo(80, -352, 86, -400, 70, -460); c.closePath(); c.fill(); }
    else if (o.hair === 'ponytail') { c.moveTo(48, -470); c.bezierCurveTo(110, -460, 104, -360, 84, -300); c.bezierCurveTo(78, -340, 70, -400, 40, -440); c.closePath(); c.fill(); }
    else if (o.hair === 'bun') { ell(0, -500, 30, 26, h); }
  }
  function hairFront(o) {
    var h = o.hairColor, hl = light(h, 0.22);
    c.fillStyle = h; c.beginPath();
    if (o.hair === 'short') {
      c.moveTo(-60, -418); c.bezierCurveTo(-70, -480, -30, -505, 8, -502); c.bezierCurveTo(52, -500, 72, -470, 62, -418);
      c.bezierCurveTo(56, -448, 40, -462, 14, -460); c.bezierCurveTo(-10, -466, -40, -462, -60, -418); c.fill();
    } else if (o.hair === 'wavy') {
      c.moveTo(-62, -414); c.bezierCurveTo(-78, -470, -46, -512, 0, -508); c.bezierCurveTo(48, -512, 80, -470, 64, -414);
      c.bezierCurveTo(58, -440, 50, -452, 34, -456); c.bezierCurveTo(20, -444, 4, -462, -10, -452); c.bezierCurveTo(-26, -464, -44, -450, -62, -414); c.fill();
    } else if (o.hair === 'bob') {
      c.moveTo(-66, -380); c.bezierCurveTo(-78, -470, -36, -508, 6, -505); c.bezierCurveTo(56, -502, 82, -462, 66, -380);
      c.bezierCurveTo(58, -420, 46, -452, 20, -458); c.bezierCurveTo(-10, -452, -30, -446, -48, -430); c.bezierCurveTo(-58, -416, -62, -400, -66, -380); c.fill();
    } else { // long, ponytail, bun: centre-parted top
      c.moveTo(-64, -400); c.bezierCurveTo(-76, -474, -38, -508, 0, -506); c.bezierCurveTo(38, -508, 76, -474, 64, -400);
      c.bezierCurveTo(58, -436, 40, -460, 4, -466); c.bezierCurveTo(-34, -460, -56, -436, -64, -400); c.fill();
    }
    // highlight
    c.beginPath(); c.arc(-6, -440, 46, -2.5, -1.75); c.strokeStyle = hl; c.lineWidth = 6; c.lineCap = 'round'; c.stroke();
  }
  function face(o, t) {
    var e = o.expr || 'neutral', sk = o.skin, sh = dark(sk, 0.14);
    // ears
    ell(-58, -412, 9, 15, sh); ell(58, -412, 9, 15, sh);
    // face
    var g = c.createLinearGradient(-60, 0, 60, 0); g.addColorStop(0, sk); g.addColorStop(0.7, sk); g.addColorStop(1, dark(sk, 0.08));
    c.beginPath(); c.moveTo(-56, -450); c.bezierCurveTo(-60, -405, -56, -380, -40, -360); c.bezierCurveTo(-26, -344, -12, -338, 0, -338);
    c.bezierCurveTo(12, -338, 26, -344, 40, -360); c.bezierCurveTo(56, -380, 60, -405, 56, -450); c.bezierCurveTo(50, -486, -50, -486, -56, -450); c.fillStyle = g; c.fill();
    // cheeks
    ell(-34, -386, 12, 7, 'rgba(214,110,96,0.16)'); ell(34, -386, 12, 7, 'rgba(214,110,96,0.16)');
    // brows
    var by = { shock: -444, worried: -436, happy: -434, smile: -434, neutral: -433, talk: -434 }[e] || -433;
    var tilt = e === 'worried' ? 6 : e === 'shock' ? 3 : 0;
    c.strokeStyle = dark(o.hairColor, 0.1); c.lineWidth = 5; c.lineCap = 'round';
    c.beginPath(); c.moveTo(-36, by + 2); c.quadraticCurveTo(-24, by - 5 - (e === 'shock' ? 3 : 0), -10, by - tilt); c.stroke();
    c.beginPath(); c.moveTo(36, by + 2); c.quadraticCurveTo(24, by - 5 - (e === 'shock' ? 3 : 0), 10, by - tilt); c.stroke();
    // eyes
    var look = o.look || { x: 0, y: 0 }, blink = Math.abs(Math.sin(t * 0.9 + (o.seed || 0) * 1.7)) > 0.9975;
    for (var k = -1; k <= 1; k += 2) {
      var ex = k * 22, ey = -416;
      if (blink || e === 'happy') {
        c.beginPath();
        if (e === 'happy' && !blink) c.arc(ex, ey + 4, 9, 1.2 * Math.PI, 1.8 * Math.PI); else { c.moveTo(ex - 10, ey); c.quadraticCurveTo(ex, ey + 4, ex + 10, ey); }
        c.strokeStyle = '#2B1D18'; c.lineWidth = 3.2; c.stroke(); continue;
      }
      var open = e === 'shock' ? 1.35 : e === 'smile' ? 0.85 : 1;
      c.save(); c.beginPath(); c.ellipse(ex, ey, 11, 6.2 * open, 0, 0, TAU); c.fillStyle = '#FBFAF7'; c.fill(); c.clip();
      ell(ex + look.x * 3.5, ey + look.y * 2, 5.6, 5.6, o.iris || '#4A2F22'); ell(ex + look.x * 3.5, ey + look.y * 2, 2.6, 2.6, '#140C08');
      ell(ex + look.x * 3.5 + 1.8, ey + look.y * 2 - 1.8, 1.3, 1.3, '#FFFFFF'); c.restore();
      c.beginPath(); c.ellipse(ex, ey, 11, 6.2 * open, 0, Math.PI * 1.05, Math.PI * 1.95); c.strokeStyle = '#2B1D18'; c.lineWidth = 3; c.stroke();
      if (o.lashes) { c.beginPath(); c.moveTo(ex + k * 10, ey - 3); c.lineTo(ex + k * 14, ey - 6); c.stroke(); }
    }
    // nose
    c.strokeStyle = dark(sk, 0.28); c.lineWidth = 2.6; c.beginPath(); c.moveTo(-1, -408); c.quadraticCurveTo(6, -394, 1, -390); c.stroke();
    c.beginPath(); c.arc(-5, -391, 3, 0.3, 2.4); c.stroke();
    // mouth
    var lip = o.lip || mix(sk, '#B4524A', 0.55), m = e === 'talk' ? 0.25 + 0.75 * Math.abs(Math.sin(t * 12)) : 0;
    if (e === 'happy') { c.beginPath(); c.moveTo(-17, -372); c.quadraticCurveTo(0, -350, 17, -372); c.closePath(); c.fillStyle = '#6E2A26'; c.fill();
      c.save(); c.clip(); c.fillStyle = '#FFFFFF'; c.fillRect(-17, -373, 34, 7); c.restore(); }
    else if (e === 'smile') { c.beginPath(); c.moveTo(-15, -371); c.quadraticCurveTo(0, -361, 15, -371); c.strokeStyle = lip; c.lineWidth = 4; c.stroke(); }
    else if (e === 'shock') { ell(0, -364, 8, 11, '#5A2320'); }
    else if (e === 'worried') { c.beginPath(); c.moveTo(-13, -364); c.quadraticCurveTo(0, -371, 13, -364); c.strokeStyle = lip; c.lineWidth = 4; c.stroke(); }
    else if (e === 'talk') { ell(0, -367, 11, 2 + 7 * m, '#5A2320'); }
    else { c.beginPath(); c.moveTo(-13, -368); c.quadraticCurveTo(0, -364, 13, -368); c.strokeStyle = lip; c.lineWidth = 4; c.stroke(); }
    if (o.stubble) { c.beginPath(); c.moveTo(-40, -362); c.bezierCurveTo(-26, -344, 26, -344, 40, -362); c.bezierCurveTo(30, -352, -30, -352, -40, -362); c.fillStyle = 'rgba(40,30,25,0.10)'; c.fill(); }
  }
  /** o: {skin, hair, hairColor, jacket, shirt, expr, pose, look, p, seed, lashes, stubble, prop:'phone'|'tablet'|null} */
  function draw(x, y, s, t, o) {
    if ((o.a === undefined ? 1 : o.a) <= 0) return;
    c.save(); c.globalAlpha *= (o.a === undefined ? 1 : o.a); c.translate(x, y); c.scale(s, s);
    var br = Math.sin(t * 1.6 + (o.seed || 0)) * 2.2, pose = o.pose || 'idle', p = o.p === undefined ? 1 : o.p;
    c.translate(0, br);
    var SL = [-126, -286], SR = [126, -286];
    // back arms (cheer / head / wave go up behind the head silhouette edge)
    if (pose === 'cheer') { arm(SL, [-200, -400 * p - 150 * (1 - p)], [-180, -540 * p - 20 * (1 - p)], o); arm(SR, [200, -400 * p - 150 * (1 - p)], [180, -540 * p - 20 * (1 - p)], o); }
    c.save(); c.translate(0, -330); c.scale(1.08, 1.08); c.translate(0, 330); hairBack(o); c.restore();
    // torso: jacket with lapels over a shirt
    c.beginPath(); c.moveTo(-108, 30); c.bezierCurveTo(-112, -120, -120, -230, -136, -268); c.bezierCurveTo(-128, -294, -94, -306, -46, -314);
    c.lineTo(46, -314); c.bezierCurveTo(94, -306, 128, -294, 136, -268); c.bezierCurveTo(120, -230, 112, -120, 108, 30); c.closePath();
    var jg = c.createLinearGradient(-150, 0, 150, 0); jg.addColorStop(0, light(o.jacket, 0.06)); jg.addColorStop(0.6, o.jacket); jg.addColorStop(1, dark(o.jacket, 0.2));
    c.fillStyle = jg; c.fill();
    // neck
    c.fillStyle = dark(o.skin, 0.1); c.beginPath(); c.moveTo(-24, -350); c.lineTo(-26, -306); c.quadraticCurveTo(0, -290, 26, -306); c.lineTo(24, -350); c.closePath(); c.fill();
    // shirt V
    c.fillStyle = o.shirt; c.beginPath(); c.moveTo(-44, -314); c.lineTo(0, -196); c.lineTo(44, -314); c.lineTo(26, -312); c.quadraticCurveTo(0, -292, -26, -312); c.closePath(); c.fill();
    c.fillStyle = dark(o.skin, 0.1); c.beginPath(); c.moveTo(-26, -312); c.quadraticCurveTo(0, -292, 26, -312); c.lineTo(10, -276); c.lineTo(-10, -276); c.closePath(); c.fill();
    // collar points
    c.fillStyle = light(o.shirt, 0.3); c.beginPath(); c.moveTo(-30, -314); c.lineTo(-8, -270); c.lineTo(-40, -290); c.closePath(); c.fill();
    c.beginPath(); c.moveTo(30, -314); c.lineTo(8, -270); c.lineTo(40, -290); c.closePath(); c.fill();
    // lapels
    c.fillStyle = dark(o.jacket, 0.14);
    c.beginPath(); c.moveTo(-50, -312); c.lineTo(-74, -250); c.lineTo(-56, -238); c.lineTo(-6, -150); c.lineTo(-30, -150); c.closePath(); c.fill();
    c.beginPath(); c.moveTo(50, -312); c.lineTo(74, -250); c.lineTo(56, -238); c.lineTo(6, -150); c.lineTo(30, -150); c.closePath(); c.fill();
    ell(0, -110, 5, 5, dark(o.jacket, 0.35)); ell(0, -60, 5, 5, dark(o.jacket, 0.35));
    // head
    c.save(); c.translate(0, -330); c.scale(1.08, 1.08); c.translate(0, 330); c.rotate(pose === 'head' ? 0 : Math.sin(t * 1.1 + (o.seed || 0)) * 0.012);
    face(o, t); hairFront(o); c.restore();
    // front arms and props
    if (pose === 'idle') { arm(SL, [-150, -150], [-144, -10], o, false); arm(SR, [150, -150], [144, -10], o, false); }
    else if (pose === 'desk') { arm(SL, [-158, -130], [-80, -70], o); arm(SR, [158, -130], [80, -70], o); }
    else if (pose === 'hold' || pose === 'phone' && false) {
      arm(SL, [-158, -130], [-64, -150], o); arm(SR, [158, -130], [64, -150], o);
    }
    if (pose === 'hold') {
      c.save(); c.translate(0, -168); c.rotate(-0.04); c.beginPath(); c.roundRect(-92, -70, 184, 128, 12); c.fillStyle = '#1B2433'; c.fill();
      c.beginPath(); c.roundRect(-82, -60, 164, 108, 7); c.fillStyle = o.screen || '#DDE8F3'; c.fill(); c.restore();
      ell(-64, -140, 19, 24, o.skin); ell(64, -140, 19, 24, o.skin);
    }
    if (pose === 'phone') {
      arm(SL, [-150, -150], [-144, -10], o, false);
      limb([SR, [176, -226]], 48, o.jacket); limb([[176, -226], [92, -396]], 42, o.jacket);
      ell(86, -404, 22, 26, o.shirt);
      c.save(); c.translate(70, -414); c.rotate(-0.25); c.beginPath(); c.roundRect(-14, -44, 28, 80, 7); c.fillStyle = '#1B2433'; c.fill(); c.restore();
      ell(80, -400, 18, 23, o.skin, -0.4);
    }
    if (pose === 'head') { arm(SL, [-236, -330], [-78, -476], o); arm(SR, [236, -330], [78, -476], o); }
    if (pose === 'wave') { arm(SL, [-150, -150], [-144, -10], o, false); arm(SR, [220, -250], [236, -420 - 14 * Math.sin(t * 7)], o); }
    c.restore();
  }
  return { setCtx: setCtx, draw: draw };
})();
