// Presentation deck: stacked slides, word reveal, horizontal logo track.
// All content is in the HTML; this file only adds motion and navigation.
(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const pad = n => String(n).padStart(2, '0');

  $('#year').textContent = new Date().getFullYear();

  const slides = $$('[data-slide]');
  const desktop = matchMedia('(min-width: 1024px)');
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const hasGsap = typeof window.gsap !== 'undefined' && typeof window.ScrollTrigger !== 'undefined';
  const motion = () => desktop.matches && !reduced.matches;

  // Word-by-word reveal: wrap words in spans (text stays in the DOM for SEO).
  $$('[data-words]').forEach(el => {
    el.innerHTML = el.textContent.trim().split(/\s+/).map(w => `<span class="word">${w}</span>`).join(' ');
  });
  document.documentElement.classList.add('js');

  // In-flow top of a slide (sticky slides report their stuck position, so sum heights instead).
  const flowTop = i => slides.slice(0, i).reduce((y, s) => y + s.offsetHeight, 0);

  // Dots + counter
  const dots = $('[data-dots]');
  dots.innerHTML = slides.map((s, i) =>
    `<button type="button" class="flex h-7 w-4 items-center justify-center" aria-label="Go to ${s.dataset.slide}" data-dot="${i}"><span class="dot"></span></button>`).join('');
  const counter = $('[data-counter]'), counterName = $('[data-counter-name]');
  let current = -1;
  const setCurrent = i => {
    if (i === current) return;
    current = i;
    counter.textContent = `${pad(i + 1)} / ${pad(slides.length)}`;
    counterName.textContent = slides[i].dataset.slide;
    $$('[data-dot]').forEach((d, j) => d.setAttribute('aria-current', j === i ? 'true' : 'false'));
  };
  const updateCurrent = () => {
    const mid = scrollY + innerHeight / 2;
    let i = 0;
    slides.forEach((_, j) => { if (flowTop(j) <= mid) i = j; });
    setCurrent(i);
  };

  let lenis = null;
  const goTo = i => {
    const y = flowTop(Math.max(0, Math.min(slides.length - 1, i)));
    lenis ? lenis.scrollTo(y, { duration: 1.1 }) : scrollTo({ top: y, behavior: reduced.matches ? 'auto' : 'smooth' });
  };
  dots.addEventListener('click', e => { const b = e.target.closest('[data-dot]'); if (b) goTo(+b.dataset.dot); });
  // In-page links (#projects, #contact…): sticky slides report their stuck position,
  // so the browser cannot scroll to them on its own once they are stuck. Scroll by slide instead.
  document.addEventListener('click', e => {
    const a = e.target.closest('a[href^="#"]');
    if (!a) return;
    const i = slides.findIndex(s => '#' + s.id === a.getAttribute('href'));
    if (i < 0) return;
    e.preventDefault();
    goTo(i);
    history.replaceState(null, '', a.getAttribute('href'));
  });
  addEventListener('keydown', e => {
    if (e.target.closest('input, textarea, select, [contenteditable]')) return;
    const next = ['ArrowDown', 'PageDown'].includes(e.key) || (e.key === ' ' && !e.shiftKey);
    const prev = ['ArrowUp', 'PageUp'].includes(e.key) || (e.key === ' ' && e.shiftKey);
    if (!next && !prev) return;
    e.preventDefault();
    // Inside a tall slide, step through it before moving on.
    const s = slides[current];
    if (s && s.offsetHeight > innerHeight * 1.5) {
      const top = flowTop(current), end = top + s.offsetHeight - innerHeight;
      if (next && scrollY < end - 4) { const y = Math.min(end, scrollY + innerHeight * .8); return lenis ? lenis.scrollTo(y) : scrollTo({ top: y, behavior: 'smooth' }); }
      if (prev && scrollY > top + 4) { const y = Math.max(top, scrollY - innerHeight * .8); return lenis ? lenis.scrollTo(y) : scrollTo({ top: y, behavior: 'smooth' }); }
    }
    goTo(current + (next ? 1 : -1));
  });
  addEventListener('scroll', updateCurrent, { passive: true });
  addEventListener('resize', updateCurrent);
  updateCurrent();

  if (!hasGsap) { $$('.word').forEach(w => w.classList.add('on')); return; }

  const { gsap, ScrollTrigger } = window;
  gsap.registerPlugin(ScrollTrigger);
  addEventListener('load', () => ScrollTrigger.refresh());
  document.fonts?.ready.then(() => ScrollTrigger.refresh());

  gsap.to('[data-progress]', { scaleX: 1, ease: 'none', scrollTrigger: { start: 0, end: 'max', scrub: true } });

  const mm = gsap.matchMedia();

  mm.add('(min-width: 1024px) and (prefers-reduced-motion: no-preference)', () => {
    // Intro only on desktop: on phones the headline shows at once (faster first paint).
    gsap.from('[data-intro]', { y: 36, opacity: 0, duration: 1.1, ease: 'expo.out', stagger: 0.09, delay: 0.1 });
    if (typeof window.Lenis !== 'undefined') {
      lenis = new Lenis({ lerp: 0.1 });
      lenis.on('scroll', ScrollTrigger.update);
      const raf = t => lenis.raf(t * 1000);
      gsap.ticker.add(raf);
      gsap.ticker.lagSmoothing(0);
    }

    // A stuck slide sinks back and darkens while the next one slides over it.
    slides.forEach((slide, i) => {
      const next = slides[i + 1];
      if (!slide.hasAttribute('data-stack') || !next) return;
      gsap.timeline({ scrollTrigger: { trigger: next, start: 'top bottom', end: 'top top', scrub: true } })
        .to(slide, { scale: 0.94, borderRadius: 28, ease: 'none' }, 0)
        .to(slide.querySelector('[data-shade]'), { opacity: 0.45, ease: 'none' }, 0);
    });

    // Content builds in as each slide arrives.
    slides.forEach(slide => {
      const builds = $$('[data-build]', slide);
      if (builds.length) gsap.fromTo(builds, { y: 40, opacity: 0 }, {
        y: 0, opacity: 1, stagger: 0.08, ease: 'power2.out',
        scrollTrigger: { trigger: slide, start: 'top 75%', end: 'top 10%', scrub: 0.6 },
      });
      const shot = $('[data-shot]', slide), zoom = $('[data-zoom]', slide);
      if (shot) gsap.fromTo(shot, { y: 80, rotate: -2 }, { y: 0, rotate: 0, ease: 'none', scrollTrigger: { trigger: slide, start: 'top bottom', end: 'top top', scrub: true } });
      if (zoom) gsap.fromTo(zoom, { scale: 1.15 }, { scale: 1, ease: 'none', scrollTrigger: { trigger: slide, start: 'top bottom', end: 'top top', scrub: true } });
    });

    // Manifesto: words light up one by one.
    $$('[data-words]').forEach(p => {
      const words = $$('.word', p), section = p.closest('.tall');
      ScrollTrigger.create({
        trigger: section, start: 'top top', end: 'bottom bottom',
        onUpdate: self => { const n = Math.round(self.progress * 1.15 * words.length); words.forEach((w, k) => w.classList.toggle('on', k < n)); },
      });
    });

    // Timeline: scroll moves through the steps one at a time.
    // The big year is an odometer: each digit rolls to its new value.
    $$('[data-timeline]').forEach(section => {
      const items = $$('[data-tl-item]', section), ticks = $$('[data-tl-tick]', section);
      const year = $('[data-tl-year]', section), odo = $('[data-tl-odo]', section), bar = $('[data-tl-bar]', section);
      odo.innerHTML = Array.from({ length: 4 }, () =>
        `<span class="col"><span class="strip">${'0123456789'.split('').map(d => `<span>${d}</span>`).join('')}</span></span>`).join('');
      const strips = $$('.strip', odo);
      const roll = label => {
        const isYear = /^\d{4}$/.test(label);
        year.classList.toggle('is-word', !isYear);
        if (isYear) label.split('').forEach((d, k) => { strips[k].style.transform = `translateY(${-d}em)`; });
      };
      let current = -1;
      const show = i => {
        if (i === current) return;
        current = i;
        items.forEach((it, k) => { it.classList.toggle('on', k === i); it.classList.toggle('past', k < i); });
        ticks.forEach((t, k) => t.setAttribute('aria-current', k === i ? 'true' : 'false'));
        roll(items[i].dataset.year);
      };
      const st = ScrollTrigger.create({
        trigger: section, start: 'top top', end: 'bottom bottom',
        onUpdate: self => {
          bar.style.transform = `scaleX(${self.progress})`;
          show(Math.min(items.length - 1, Math.floor(self.progress * items.length)));
        },
      });
      ticks.forEach((t, k) => t.addEventListener('click', () => {
        scrollTo({ top: st.start + (st.end - st.start) * ((k + 0.5) / items.length), behavior: 'smooth' });
      }));
      show(0);
    });

    // Logos: vertical scroll drives the track sideways.
    const track = $('[data-track]');
    gsap.to(track, {
      x: () => -Math.max(0, track.scrollWidth - innerWidth + 48),
      ease: 'none',
      scrollTrigger: { trigger: '[data-track-wrap]', start: 'top top', end: 'bottom bottom', scrub: 0.6, invalidateOnRefresh: true },
    });

    return () => { lenis?.destroy(); lenis = null; };
  });

  // Phones, tablets and reduced motion: no pinning, just a light reveal.
  mm.add('(max-width: 1023px), (prefers-reduced-motion: reduce)', () => {
    $$('.word').forEach(w => w.classList.add('on'));
    if (reduced.matches) return;
    $$('[data-build]').forEach(el => gsap.from(el, { y: 28, opacity: 0, duration: 0.8, ease: 'expo.out', scrollTrigger: { trigger: el, start: 'top 90%' } }));
  });
})();

// Background video: pause for reduced motion.
(() => {
  const v = document.querySelector('[data-bg-video]');
  if (!v || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  // Start downloading and playing only when the slide gets close.
  new IntersectionObserver(([e]) => {
    if (e.isIntersecting) v.play().catch(() => {}); else v.pause();
  }, { rootMargin: '50% 0px' }).observe(v);
})();

// Mobile menu: close it after a link is tapped.
document.querySelectorAll('header details a').forEach(a => a.addEventListener('click', () => a.closest('details').removeAttribute('open')));
