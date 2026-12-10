    // shared helpers: generated into every scene by build.py compose
    const B = /*BEATS*/{}/*END*/;
    const tl = gsap.timeline({ paused: true });
    // slow push-in across the whole scene so no shot ever sits completely still
    tl.fromTo("#drift", { scale: 1 }, { scale: 1.04, duration: B.D, ease: "none", transformOrigin: "50% 50%" }, 0);
    const S = (i) => B.S[i];
    const E = (i) => B.E[i];
    // start time of the n-th occurrence of a (normalised) word in sentence i
    function W(i, w, n = 0) {
      const t = B.T[i] || [];
      let c = 0;
      for (let k = 0; k < t.length; k++) if (t[k] === w) { if (c === n) return B.W[i][k]; c++; }
      console.error("beat word not found", i, w);
      return B.S[i];
    }
    function show(sel, at, d = 0.35) { tl.fromTo(sel, { opacity: 0 }, { opacity: 1, duration: d, ease: "power2.out" }, at); }
    function hide(sel, at, d = 0.3) { tl.to(sel, { opacity: 0, duration: d, ease: "power2.in" }, at); }
    function pop(sel, at) { tl.fromTo(sel, { opacity: 0, scale: 0.9 }, { opacity: 1, scale: 1, duration: 0.42, ease: "power3.out" }, at); }
    function rise(sel, at, dy = 24) { tl.fromTo(sel, { opacity: 0, y: dy }, { opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }, at); }
    function camXY(cx, cy, s) {
      return { x: Math.min(0, Math.max(1920 - 1920 * s, 960 - cx * s)), y: Math.min(0, Math.max(1080 - 1080 * s, 540 - cy * s)), scale: s };
    }
    function camSet(sel, cx, cy, s) { tl.set(sel, Object.assign({ transformOrigin: "0 0" }, camXY(cx, cy, s)), 0); }
    function cam(sel, at, cx, cy, s, d = 1.2) { tl.to(sel, Object.assign({ duration: d, ease: "power2.inOut" }, camXY(cx, cy, s)), at); }
    // move a dot through points at `speed` px/s; returns the time it arrives
    function travel(sel, pts, at, speed = 650) {
      tl.set(sel, { x: pts[0][0], y: pts[0][1] }, at);
      tl.to(sel, { opacity: 1, duration: 0.15 }, at);
      let t = at;
      for (let i = 1; i < pts.length; i++) {
        const d = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]) / speed;
        tl.to(sel, { x: pts[i][0], y: pts[i][1], duration: d, ease: "none" }, t);
        t += d;
      }
      tl.to(sel, { opacity: 0, duration: 0.2 }, t);
      return t;
    }
    // draw an SVG polyline from start to end over d seconds
    function draw(sel, at, d = 0.9) {
      const el = document.querySelector(sel);
      const len = el.getTotalLength();
      tl.set(sel, { attr: { "stroke-dasharray": len, "stroke-dashoffset": len }, opacity: 1 }, at);
      tl.to(sel, { attr: { "stroke-dashoffset": 0 }, duration: d, ease: "power2.inOut" }, at);
    }
    // a highlight box centred on a node (w x h), appearing at `at`
    function mark(sel, at) { tl.fromTo(sel, { opacity: 0, scale: 1.25 }, { opacity: 1, scale: 1, duration: 0.45, ease: "power3.out" }, at); }
