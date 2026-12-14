// Filter chips on Select Works
document.querySelectorAll('.chip').forEach(function (chip) {
  chip.addEventListener('click', function () {
    var f = chip.dataset.filter;
    document.querySelectorAll('.chip').forEach(function (c) { c.classList.toggle('active', c === chip); });
    document.querySelectorAll('#works .card').forEach(function (card) {
      card.classList.toggle('hide', f !== 'all' && card.dataset.cat.split(' ').indexOf(f) === -1);
    });
  });
});

// Gentle fade-in as things scroll into view
if ('IntersectionObserver' in window) {
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
  }, { threshold: 0.12 });
  document.querySelectorAll('.card, .feature, .g, .split, .next, .logos, .pull').forEach(function (el) {
    el.classList.add('reveal'); io.observe(el);
  });
}

// Close the phone menu after tapping a link
document.querySelectorAll('.nav nav a').forEach(function (a) {
  a.addEventListener('click', function () { document.body.classList.remove('open'); });
});

// ================= Animated landing =================
(function () {
  var intro = document.getElementById('intro');
  if (!intro) return;
  var sticky = intro.querySelector('.intro-sticky');
  var frame = intro.querySelector('.intro-frame');
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var body = document.body;

  // Split statement into words for the scroll reveal
  var words = [];
  var big = document.querySelector('.big-words');
  if (big) {
    (function split(node) {
      Array.prototype.slice.call(node.childNodes).forEach(function (n) {
        if (n.nodeType === 3) {
          var frag = document.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach(function (t) {
            if (!t) return;
            if (/^\s+$/.test(t)) { frag.appendChild(document.createTextNode(t)); return; }
            var s = document.createElement('span'); s.className = 'w'; s.textContent = t; frag.appendChild(s); words.push(s);
          });
          n.parentNode.replaceChild(frag, n);
        } else if (n.nodeType === 1) split(n);
      });
    })(big);
  }
  var mark = big && big.querySelector('mark');

  var mouse = { x: 0.5, y: 0.4, tx: 0.5, ty: 0.4, active: false, last: 0 };
  var r = 0, rTarget = 0;
  window.addEventListener('pointermove', function (ev) {
    if (ev.pointerType === 'touch') return;
    var rect = sticky.getBoundingClientRect();
    mouse.tx = (ev.clientX - rect.left) / rect.width;
    mouse.ty = (ev.clientY - rect.top) / rect.height;
    mouse.active = true; mouse.last = performance.now();
  }, { passive: true });

  function lerp(a, b, t) { return a + (b - a) * t; }
  function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }
  function ease(t) { return t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; }
  function mix(c1, c2, t) { return 'rgb(' + c1.map(function (v, i) { return Math.round(lerp(v, c2[i], t)); }).join(',') + ')'; }

  var prog = 0, t0 = performance.now();
  function tick(now) {
    var vh = window.innerHeight, vw = window.innerWidth;
    var rect = intro.getBoundingClientRect();
    var target = clamp(-rect.top / (rect.height - vh), 0, 1);
    prog = reduce ? 0 : lerp(prog, target, 0.12);
    var p = prog;

    // Background fades from paper to near-black
    var dark = ease(clamp((p - 0.15) / 0.45, 0, 1));
    sticky.style.setProperty('--intro-bg', mix([244, 242, 238], [17, 17, 17], dark));
    sticky.style.setProperty('--topo-color', dark > .5 ? 'rgba(255,255,255,.08)' : 'rgba(0,0,0,.13)');

    // Photo shrinks from full screen into a framed card
    var shrink = ease(clamp((p - 0.08) / 0.5, 0, 1));
    var cardW = vw < 700 ? vw * 0.78 : Math.min(vw * 0.36, 560);
    var cardH = vw < 700 ? vh * 0.5 : vh * 0.62;
    frame.style.setProperty('--cx', (shrink * (vw - cardW) / 2).toFixed(1) + 'px');
    frame.style.setProperty('--ci', (shrink * (vh - cardH) / 2).toFixed(1) + 'px');
    frame.style.setProperty('--cr', (shrink * 22).toFixed(1) + 'px');
    frame.style.setProperty('--ps', (1.12 - 0.12 * shrink).toFixed(4));
    var logo = clamp((p - 0.55) / 0.25, 0, 1);
    frame.style.setProperty('--lo', ease(logo).toFixed(3));
    frame.style.setProperty('--ls', (0.85 + 0.15 * ease(logo)).toFixed(3));

    // Name and meta drift away
    sticky.style.setProperty('--no', (1 - clamp(p / 0.25, 0, 1)).toFixed(3));
    sticky.style.setProperty('--ny', (-p * 40).toFixed(1) + 'vh');

    // Marquee behind the card
    var t = (now - t0) / 1000;
    sticky.style.setProperty('--mo', clamp((p - 0.3) / 0.2, 0, 1).toFixed(3));
    sticky.style.setProperty('--ma', (-((t * 40 + p * 900) % (vw * 1.2))).toFixed(1) + 'px');
    sticky.style.setProperty('--mb', (-(vw * 0.6) + ((t * 30 + p * 700) % (vw * 0.6))).toFixed(1) + 'px');

    // Topographic lines drift a little with the cursor
    sticky.style.setProperty('--tx', ((mouse.x - .5) * -24).toFixed(1) + 'px');
    sticky.style.setProperty('--ty', ((mouse.y - .5) * -24).toFixed(1) + 'px');

    // Cursor spotlight reveal (auto-wanders on touch screens / when idle)
    var idle = !mouse.active || now - mouse.last > 2500;
    if (idle) {
      mouse.tx = 0.5 + Math.sin(t * 0.6) * 0.18;
      mouse.ty = 0.36 + Math.sin(t * 0.9) * 0.1;
    }
    mouse.x = lerp(mouse.x, mouse.tx, 0.09);
    mouse.y = lerp(mouse.y, mouse.ty, 0.09);
    rTarget = reduce ? 0 : (shrink > 0.95 ? 0 : (idle ? Math.min(vw, vh) * 0.16 : Math.min(vw, vh) * 0.2));
    r = lerp(r, rTarget, 0.08);
    frame.style.setProperty('--mx', (mouse.x * 100).toFixed(2) + '%');
    frame.style.setProperty('--my', (mouse.y * 100).toFixed(2) + '%');
    frame.style.setProperty('--r', r.toFixed(1) + 'px');

    // Nav colour
    body.classList.toggle('dark-nav', rect.bottom > 60 || isOverDark());
    body.classList.toggle('scrolled', window.scrollY > 10);

    // Statement words light up as you scroll
    if (big) {
      var br = big.getBoundingClientRect();
      var sp = clamp((vh * 0.85 - br.top) / (br.height + vh * 0.35), 0, 1);
      var n = Math.round(sp * words.length * 1.05);
      for (var i = 0; i < words.length; i++) words[i].classList.toggle('on', i < n || reduce);
      if (mark) mark.style.setProperty('--mw', (clamp((sp - 0.72) / 0.2, 0, 1) * 100).toFixed(1) + '%');
    }
    requestAnimationFrame(tick);
  }
  function isOverDark() {
    var st = document.querySelector('.statement');
    if (!st) return false;
    var b = st.getBoundingClientRect();
    return b.top < 52 && b.bottom > 52;
  }
  requestAnimationFrame(tick);
})();
