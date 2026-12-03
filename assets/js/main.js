/* HERVÉ GILLES — main.js
   Header/footer injection, active nav, reveal, counters, video facades,
   filters, lightbox, back-to-top, forms. */
(() => {
  'use strict';
  document.documentElement.classList.add('js');
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => Array.from(c.querySelectorAll(s));
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const pad = n => String(n).padStart(2, '0');
  const roman = n => { let r = ''; [[10, 'X'], [9, 'IX'], [5, 'V'], [4, 'IV'], [1, 'I']].forEach(([v, s]) => { while (n >= v) { r += s; n -= v; } }); return r; };

  /* ---- Site data: edit once, updates every page ---- */
  const SOCIAL = [
    { label: 'YouTube', url: 'https://www.youtube.com/@hervich', icon: 'bi-youtube' },
    { label: 'Facebook', url: 'https://www.facebook.com/herve.gilles.3532', icon: 'bi-facebook' },
    { label: 'Instagram', url: 'https://www.instagram.com/compositeur_hervegilles/', icon: 'bi-instagram' },
    { label: 'X (Twitter)', url: 'https://x.com/herve_gill60519', icon: 'bi-twitter-x' },
    { label: 'Threads', url: 'https://www.threads.com/@compositeur_hervegilles', icon: 'bi-threads' }
  ];
  const YT = SOCIAL[0].url;
  const NAV = [['index.html', 'Home'], ['about.html', 'About'], ['music.html', 'Music'], ['videos.html', 'Videos'], ['journey.html', 'Journey'], ['voice.html', 'Voice'], ['gallery.html', 'Gallery'], ['press.html', 'Press'], ['contact.html', 'Contact']];
  const socialHTML = (labels = false) => SOCIAL.map(s => `<a class="social-btn${labels ? ' with-label' : ''}" href="${s.url}" target="_blank" rel="noopener noreferrer" aria-label="${s.label}" title="${s.label}"><i class="bi ${s.icon}" aria-hidden="true"></i>${labels ? `<span>${s.label}</span>` : ''}</a>`).join('');

  let file = (location.pathname.split('/').pop() || 'index.html').toLowerCase();
  if (!file.includes('.')) file = 'index.html';

  /* ---- Header ---- */
  const hh = $('#site-header');
  if (hh) {
    hh.innerHTML = `<header><nav class="navbar navbar-expand-xl fixed-top site-nav" data-bs-theme="dark" aria-label="Main navigation"><div class="container">
      <a class="navbar-brand" href="index.html" aria-label="Hervé Gilles, Composer and Pianist, home"><img src="assets/images/logo.svg" alt="Hervé Gilles, Composer · Pianist" width="220" height="44"></a>
      <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#mainNav" aria-controls="mainNav" aria-expanded="false" aria-label="Toggle navigation"><span class="navbar-toggler-icon"></span></button>
      <div class="collapse navbar-collapse" id="mainNav">
        <ul class="navbar-nav mx-auto mb-2 mb-xl-0">${NAV.map(([h, n]) => `<li class="nav-item"><a class="nav-link${h === file ? ' active' : ''}" href="${h}"${h === file ? ' aria-current="page"' : ''}>${n}</a></li>`).join('')}</ul>
        <a class="btn btn-gold btn-sm" href="${YT}" target="_blank" rel="noopener noreferrer"><i class="bi bi-youtube" aria-hidden="true"></i> Watch on YouTube</a>
      </div></div></nav></header>`;
    const nav = $('.site-nav', hh), col = $('#mainNav', hh);
    const onScroll = () => nav.classList.toggle('scrolled', scrollY > 40);
    onScroll(); addEventListener('scroll', onScroll, { passive: true });
    col.addEventListener('show.bs.collapse', () => nav.classList.add('menu-open'));
    col.addEventListener('hidden.bs.collapse', () => nav.classList.remove('menu-open'));
    document.addEventListener('keydown', e => {
      if (e.key === 'Escape' && col.classList.contains('show') && window.bootstrap) { bootstrap.Collapse.getOrCreateInstance(col).hide(); $('.navbar-toggler', hh).focus(); }
    });
  }

  /* ---- Footer ---- */
  const fh = $('#site-footer');
  if (fh) {
    const li = ([h, n]) => `<li><a href="${h}">${n}</a></li>`;
    fh.innerHTML = `<div class="keys-divider" aria-hidden="true"></div><footer class="site-footer"><div class="container"><div class="row g-5">
      <div class="col-lg-5"><img class="f-logo mb-3" src="assets/images/logo-footer.svg" alt="Hervé Gilles, Composer · Pianist" width="260" height="130" loading="lazy">
        <p class="f-tag">Compositeur &amp; Pianiste. A feeling, a moment, a story, turned into music, one note at a time.</p><div class="social-row mt-4">${socialHTML()}</div></div>
      <div class="col-6 col-lg-2 offset-lg-1"><h4>Explore</h4><ul>${NAV.slice(0, 5).map(li).join('')}</ul></div>
      <div class="col-6 col-lg-2"><h4>More</h4><ul>${NAV.slice(5).map(li).join('')}<li><a href="${YT}" target="_blank" rel="noopener noreferrer">YouTube Channel</a></li></ul></div>
      <div class="col-lg-2"><h4>Subscribe</h4><p class="small text-muted mb-3">Join 110K+ listeners on YouTube.</p><a class="btn btn-ghost btn-sm" href="${YT}" target="_blank" rel="noopener noreferrer">Subscribe</a></div>
    </div><div class="f-bottom"><span>© 2026 Hervé Gilles. All rights reserved.</span><span>Compositeur · Pianiste</span></div></div></footer>`;
  }

  $$('[data-social]').forEach(el => { el.classList.add('social-row'); el.innerHTML = socialHTML(el.dataset.labels === 'true'); });
  $$('[data-waveform]').forEach(w => {
    const n = +w.dataset.waveform || 48; w.setAttribute('aria-hidden', 'true');
    w.innerHTML = Array.from({ length: n }, (_, i) => `<span style="--h:${(22 + Math.abs(Math.sin(i * .55) * 52 + Math.sin(i * 1.7) * 18)).toFixed(0)}%;--d:${(i * .06).toFixed(2)}s"></span>`).join('');
  });

  /* ---- Videos & pieces (data: videos.js) ---- */
  const V = window.VIDEOS || [], CAT = window.VIDEO_CATEGORIES || {};
  const pick = el => el.dataset.ids ? el.dataset.ids.split(',').map(x => V.find(v => v.n === +x.trim())).filter(Boolean) : V.slice(0, +el.dataset.limit || V.length);
  const facade = v => `<div class="v-frame ratio ratio-16x9"><button type="button" class="v-facade" data-video-id="${v.id}" data-title="${esc(v.title)}" aria-label="Play video: ${esc(v.title)}"><span class="v-num" aria-hidden="true">${pad(v.n)}</span><span class="v-play" aria-hidden="true"><svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="30" fill="rgba(11,11,13,.6)" stroke="#C9A227" stroke-width="1.5"/><path d="M26 20l20 12-20 12z" fill="#E6D3A3"/></svg></span><span class="v-hint" aria-hidden="true">Click to play</span></button></div>`;
  const videoCard = (v, c) => `<div class="${c} video-item reveal" data-category="${v.category}"><article class="v-card">${facade(v)}<div class="v-meta"><span class="v-label">No. ${pad(v.n)}</span><span class="v-cat">${esc(CAT[v.category] || '')}</span></div><h3 class="v-title">${esc(v.title)}</h3></article></div>`;
  const pieceCard = (v, c) => `<div class="${c} piece-item reveal" data-category="${v.category}"><article class="piece-card"><span class="piece-num">Piece ${roman(v.n)}</span><h3 class="piece-title">${esc(v.title)}</h3><div class="mb-2"><span class="chip">${esc(CAT[v.category] || '')}</span>${(v.moods || []).map(m => `<span class="chip">${esc(m)}</span>`).join('')}</div><p>${esc(v.desc || '')}</p><a class="piece-link" href="https://www.youtube.com/watch?v=${v.id}" target="_blank" rel="noopener noreferrer">Listen on YouTube <i class="bi bi-arrow-up-right" aria-hidden="true"></i></a></article></div>`;
  $$('[data-video-grid]').forEach(el => { el.innerHTML = pick(el).map(v => videoCard(v, el.dataset.cols || 'col-12 col-md-6 col-xl-4')).join(''); });
  $$('[data-piece-grid]').forEach(el => { el.innerHTML = pick(el).map(v => pieceCard(v, el.dataset.cols || 'col-12 col-md-6 col-xl-4')).join(''); });
  $$('[data-featured-video]').forEach(el => {
    const v = V.find(x => x.n === +el.dataset.featuredVideo); if (!v) return;
    el.innerHTML = `<div class="v-card v-card-lg">${facade(v)}<div class="v-meta"><span class="v-label">No. ${pad(v.n)}</span><span class="v-cat">${esc(CAT[v.category] || '')}</span></div><h3 class="v-title">${esc(v.title)}</h3></div>`;
  });
  document.addEventListener('click', e => {
    const b = e.target.closest('.v-facade'); if (!b) return;
    $$('.v-frame iframe[data-facade]').forEach(o => { o.outerHTML = o.dataset.facade; });
    const f = document.createElement('iframe');
    f.src = `https://www.youtube-nocookie.com/embed/${b.dataset.videoId}?autoplay=1&rel=0&modestbranding=1`;
    f.title = b.dataset.title; f.loading = 'lazy'; f.allowFullscreen = true;
    f.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share';
    f.referrerPolicy = 'strict-origin-when-cross-origin'; f.dataset.facade = b.outerHTML;
    b.replaceWith(f);
  });

  /* ---- Filters ---- */
  $$('[data-filter-bar]').forEach(bar => {
    const target = $(bar.dataset.target); if (!target) return;
    const btns = $$('.filter-btn', bar);
    btns.forEach(btn => btn.addEventListener('click', () => {
      const f = btn.dataset.filter;
      btns.forEach(b => { b.classList.toggle('active', b === btn); b.setAttribute('aria-pressed', b === btn); });
      $$('[data-category]', target).forEach(it => { const s = f === 'all' || it.dataset.category === f; it.hidden = !s; if (s) it.classList.add('is-visible'); });
    }));
  });

  /* ---- Reveal ---- */
  const rev = $$('.reveal,.reveal-left,.reveal-right,.reveal-zoom');
  if ('IntersectionObserver' in window && !reduce) {
    const io = new IntersectionObserver((es, o) => es.forEach(en => { if (en.isIntersecting) { en.target.classList.add('is-visible'); o.unobserve(en.target); } }), { threshold: .12, rootMargin: '0px 0px -6% 0px' });
    rev.forEach(el => { if (el.dataset.delay) el.style.transitionDelay = el.dataset.delay + 'ms'; io.observe(el); });
  } else rev.forEach(el => el.classList.add('is-visible'));

  /* ---- Counters ---- */
  const run = el => {
    const end = parseFloat(el.dataset.count), suf = el.dataset.suffix || '';
    if (reduce) { el.textContent = end + suf; return; }
    let t0; const step = t => { if (t0 === undefined) t0 = t; const p = Math.min((t - t0) / 1900, 1); el.textContent = Math.round(end * (1 - Math.pow(1 - p, 4))) + suf; if (p < 1) requestAnimationFrame(step); };
    requestAnimationFrame(step);
  };
  const cs = $$('[data-count]');
  if ('IntersectionObserver' in window) {
    const co = new IntersectionObserver((es, o) => es.forEach(en => { if (en.isIntersecting) { run(en.target); o.unobserve(en.target); } }), { threshold: .5 });
    cs.forEach(c => co.observe(c));
  } else cs.forEach(c => { c.textContent = c.dataset.count + (c.dataset.suffix || ''); });

  /* ---- Back to top ---- */
  const tt = document.createElement('button');
  tt.className = 'to-top'; tt.type = 'button'; tt.setAttribute('aria-label', 'Back to top'); tt.innerHTML = '<i class="bi bi-arrow-up" aria-hidden="true"></i>';
  document.body.appendChild(tt);
  tt.addEventListener('click', () => scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' }));
  addEventListener('scroll', () => tt.classList.toggle('show', scrollY > 700), { passive: true });

  /* ---- Lightbox ---- */
  const items = $$('[data-lightbox]');
  if (items.length) {
    const lb = document.createElement('div');
    lb.className = 'lightbox'; lb.hidden = true; lb.setAttribute('role', 'dialog'); lb.setAttribute('aria-modal', 'true'); lb.setAttribute('aria-label', 'Image viewer');
    lb.innerHTML = `<span class="lb-count" aria-live="polite"></span><button class="lb-btn lb-close" type="button" aria-label="Close viewer"><i class="bi bi-x-lg" aria-hidden="true"></i></button><button class="lb-btn lb-prev" type="button" aria-label="Previous image"><i class="bi bi-chevron-left" aria-hidden="true"></i></button><figure><img alt=""><figcaption></figcaption></figure><button class="lb-btn lb-next" type="button" aria-label="Next image"><i class="bi bi-chevron-right" aria-hidden="true"></i></button>`;
    document.body.appendChild(lb);
    const img = $('img', lb), cap = $('figcaption', lb), cnt = $('.lb-count', lb), close = $('.lb-close', lb), prev = $('.lb-prev', lb), next = $('.lb-next', lb);
    let idx = 0, opener = null;
    const show = i => { idx = (i + items.length) % items.length; const it = items[idx], alt = $('img', it)?.alt || ''; img.src = it.dataset.src || $('img', it).src; img.alt = alt; cap.textContent = alt; cnt.textContent = `${pad(idx + 1)} / ${pad(items.length)}`; };
    const open = i => { opener = document.activeElement; show(i); lb.hidden = false; document.body.style.overflow = 'hidden'; close.focus(); };
    const shut = () => { lb.hidden = true; document.body.style.overflow = ''; img.src = ''; opener && opener.focus(); };
    items.forEach((it, i) => it.addEventListener('click', () => open(i)));
    close.addEventListener('click', shut); prev.addEventListener('click', () => show(idx - 1)); next.addEventListener('click', () => show(idx + 1));
    lb.addEventListener('click', e => { if (e.target === lb) shut(); });
    document.addEventListener('keydown', e => {
      if (lb.hidden) return;
      if (e.key === 'Escape') shut(); else if (e.key === 'ArrowLeft') show(idx - 1); else if (e.key === 'ArrowRight') show(idx + 1);
      else if (e.key === 'Tab') { const f = [close, prev, next], i = f.indexOf(document.activeElement); e.preventDefault(); f[(i + (e.shiftKey ? -1 : 1) + f.length) % f.length].focus(); }
    });
    let sx = 0;
    lb.addEventListener('touchstart', e => { sx = e.changedTouches[0].clientX; }, { passive: true });
    lb.addEventListener('touchend', e => { const d = e.changedTouches[0].clientX - sx; if (Math.abs(d) > 50) show(idx + (d < 0 ? 1 : -1)); }, { passive: true });
  }

  /* ---- Forms (front-end only): Formspree endpoint, else mailto, else notice ---- */
  $$('form[data-form]').forEach(form => {
    const st = $('.form-status', form);
    const say = (m, ok = true) => { if (st) { st.textContent = m; st.className = 'form-status ' + (ok ? 'ok' : 'err'); } };
    form.addEventListener('submit', async e => {
      e.preventDefault();
      if (!form.checkValidity()) { form.classList.add('was-validated'); say('Please complete the required fields.', false); return; }
      if ($('[name="_gotcha"]', form)?.value) return;
      const data = new FormData(form), ep = (form.dataset.endpoint || '').trim(), em = (form.dataset.email || '').trim();
      if (ep && !/ADD/i.test(ep)) {
        try { const r = await fetch(ep, { method: 'POST', body: data, headers: { Accept: 'application/json' } }); if (!r.ok) throw 0; form.reset(); form.classList.remove('was-validated'); say('Thank you. Your message has been sent.'); }
        catch { say('Something went wrong. Please try again or contact by email.', false); }
        return;
      }
      if (em && !/ADD/i.test(em)) {
        const body = [...data.entries()].filter(([k]) => k !== '_gotcha').map(([k, v]) => `${k}: ${v}`).join('\n');
        location.href = `mailto:${em}?subject=${encodeURIComponent(data.get('subject') || 'Message from the website')}&body=${encodeURIComponent(body)}`;
        say('Your email application should open now.'); return;
      }
      say('Form not connected yet. Add the Formspree endpoint or email address in the form attributes.', false);
    });
  });
})();
