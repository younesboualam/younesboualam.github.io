import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from menu import header
import json, html
ROOT = '/mnt/technopek/Youness/Projects/yunex'
SITE = 'https://younesboualam.github.io/'
FONTS = 'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700;12..96,800&display=swap'
EXT = 'target="_blank" rel="noopener"'


def page(p):
    url = SITE + p['slug'] + '/'
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "WebPage", "@id": url + "#page", "url": url, "name": p['title'], "description": p['desc'],
             "inLanguage": "en", "isPartOf": {"@id": SITE + "#website"},
             "about": {"@id": p['site'] + "#app"}, "author": {"@id": SITE + "#person"}},
            dict(p['app'], **{"@id": p['site'] + "#app", "creator": {"@id": SITE + "#person"}}),
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Youness Boualam", "item": SITE},
                {"@type": "ListItem", "position": 2, "name": p['name'], "item": url}]},
        ]}
    n = 7
    facts = "\n".join(f'''            <div class="border-t-2 border-black pt-4" data-build><dt class="text-sm text-[var(--grey)]">{k}</dt><dd class="f-display mt-2 text-[clamp(2.75rem,6vw,5.5rem)] leading-none font-extrabold tracking-[-.03em]">{v}</dd></div>''' for k, v in p['facts'])
    cards = "\n".join(f'''            <article class="rounded-2xl border border-white/20 bg-white/5 p-6 sm:p-8" data-build>
              <h3 class="f-display text-2xl font-bold">{h}</h3>
              <div class="mt-3 space-y-3 leading-relaxed text-white/80">{body}</div>
            </article>''' for h, body in p['sections'])
    stack = "\n".join(f'''            <li class="rounded-full border border-black/15 px-5 py-2.5 text-base font-semibold sm:text-lg" data-build>{x}</li>''' for x in p['stack'])
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(p['title'])}</title>
  <meta name="description" content="{html.escape(p['desc'])}">
  <meta name="author" content="Youness Boualam">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <link rel="canonical" href="{url}">
  <meta name="theme-color" content="#ffffff">
  <meta property="og:type" content="article">
  <meta property="og:site_name" content="Youness Boualam">
  <meta property="og:title" content="{html.escape(p['title'])}">
  <meta property="og:description" content="{html.escape(p['desc'])}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITE}assets/img/og-{p['slug']}.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{html.escape(p['title'])}">
  <meta name="twitter:description" content="{html.escape(p['desc'])}">
  <meta name="twitter:image" content="{SITE}assets/img/og-{p['slug']}.jpg">
  <link rel="icon" href="../favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="../assets/img/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="{FONTS}" media="print" onload="this.media='all'">
  <noscript><link rel="stylesheet" href="{FONTS}"></noscript>
  <link rel="stylesheet" href="../assets/css/style.css">
  <link rel="stylesheet" href="../assets/css/deck.css">
  <style>
    :root {{ --ink: #000000; --paper: #ffffff; --brand: #371777; --grey: #6a737b; --c: {p['color']}; --c-ink: {p['color_ink']}; --c-acc: {p['color_acc']}; }}
  </style>
  <script type="application/ld+json">
{json.dumps(ld, indent=2, ensure_ascii=False)}
  </script>
</head>
<body class="font-sans antialiased">
  <a href="#main" class="sr-only focus:not-sr-only focus:fixed focus:top-4 focus:left-4 focus:z-[60] focus:rounded-md focus:bg-black focus:px-4 focus:py-2 focus:text-white">Skip to content</a>

  <div class="fixed inset-x-0 top-0 z-50 h-[3px] origin-left scale-x-0 bg-[var(--brand)]" data-progress aria-hidden="true"></div>

{header('../', p['slug'], '')}

  <nav class="fixed top-1/2 right-5 z-40 hidden -translate-y-1/2 flex-col items-center gap-2 text-[var(--grey)] lg:flex" aria-label="Slides" data-dots></nav>
  <div class="fixed bottom-5 left-5 z-40 hidden items-center gap-3 rounded-full border border-black/10 bg-white/90 px-4 py-2 text-xs backdrop-blur lg:flex" aria-hidden="true">
    <span class="font-bold tabular-nums" data-counter>01 / 0{n}</span><span class="text-[var(--grey)]" data-counter-name>{p['name']}</span>
  </div>

  <main id="main">
    <!-- 1 Hero -->
    <section id="overview" class="slide flex items-center bg-[var(--c)] text-white" data-stack data-slide="{p['name']}">
      <div class="mx-auto grid w-full max-w-6xl items-center gap-10 px-4 pt-28 pb-16 sm:px-6 lg:grid-cols-[1fr_1.1fr]">
        <div>
          <nav class="text-xs text-white/75" aria-label="Breadcrumb" data-intro><a href="../" class="underline underline-offset-4 hover:text-white">Home</a> <span aria-hidden="true">/</span> {p['name']}</nav>
          <p class="mt-6 text-xs font-semibold tracking-[.2em] text-white/75 uppercase" data-intro>{p['eyebrow']}</p>
          <h1 class="f-display mt-3 text-[clamp(3.25rem,9vw,7.5rem)] leading-[.92] font-extrabold tracking-[-.04em]" data-intro>{p['name']}</h1>
          <p class="mt-6 max-w-xl text-lg leading-relaxed text-white/90" data-intro>{p['lead']}</p>
          <div class="mt-8 flex flex-wrap gap-3" data-intro>
            <a href="{p['site']}" {EXT} class="rounded-full bg-[var(--c-acc)] px-6 py-3 text-sm font-semibold text-[var(--c-ink)] transition hover:brightness-110">{p['cta']} →</a>
            <a href="{p['cta2_url']}" {EXT} class="rounded-full border border-white/50 px-6 py-3 text-sm font-semibold transition hover:border-white">{p['cta2']}</a>
          </div>
        </div>
        <a href="{p['site']}" {EXT} class="block aspect-[6/5] overflow-hidden rounded-2xl border border-white/25 shadow-2xl shadow-black/25" aria-label="Visit {p['name']}" data-intro>
          <img src="../assets/img/{p['slug']}-tall.webp" width="1000" height="{p['hero_h']}" alt="{html.escape(p['hero_alt'])}" class="h-full w-full object-cover object-top" fetchpriority="high">
        </a>
      </div>
      <div class="shade" data-shade></div>
    </section>

    <!-- 2 Statement -->
    <section id="idea" class="tall bg-[var(--brand)] text-white" data-slide="The idea">
      <div class="stage flex min-h-[100svh] items-center">
        <p class="f-display mx-auto max-w-5xl px-4 py-24 text-center text-[clamp(2rem,5vw,4.25rem)] leading-[1.08] font-bold tracking-tight sm:px-6" data-words>
          {p['statement']}
        </p>
      </div>
    </section>

    <!-- 3 Facts -->
    <section id="numbers" class="slide flex items-center bg-[var(--paper)]" data-stack data-slide="In numbers">
      <div class="mx-auto w-full max-w-6xl px-4 py-24 sm:px-6">
        <p class="text-xs font-semibold tracking-[.2em] text-[var(--grey)] uppercase" data-build>In numbers</p>
        <dl class="mt-8 grid grid-cols-2 gap-x-8 gap-y-12 lg:grid-cols-3">
{facts}
        </dl>
      </div>
      <div class="shade" data-shade></div>
    </section>

    <!-- 4 Screenshots: horizontal track -->
    <section id="screenshots" class="tall bg-[var(--paper)]" data-slide="Screenshots" data-track-wrap>
      <div class="stage flex flex-col justify-center py-24">
        <div class="mx-auto w-full max-w-6xl px-4 sm:px-6">
          <p class="text-xs font-semibold tracking-[.2em] text-[var(--grey)] uppercase">Inside {p['name']}</p>
          <h2 class="f-display mt-3 text-[clamp(2.5rem,5vw,4.5rem)] leading-none font-extrabold tracking-[-.03em]">Screenshots</h2>
        </div>
        <div class="mt-10 overflow-x-auto lg:overflow-visible">
          <ul class="flex w-max items-end gap-5 px-4 sm:px-6 lg:pl-[max(1.5rem,calc((100vw-72rem)/2+1.5rem))]" data-track>
{p['shots']}
          </ul>
        </div>
      </div>
    </section>

    <!-- 5 Details -->
    <section id="details" class="slide flex items-center bg-[var(--c)] text-white" data-stack data-slide="Details">
      <div class="mx-auto w-full max-w-6xl px-4 py-24 sm:px-6">
        <h2 class="f-display text-[clamp(2.5rem,5vw,4.5rem)] leading-none font-extrabold tracking-[-.03em]" data-build>{p['details_title']}</h2>
        <div class="mt-10 grid gap-5 md:grid-cols-2">
{cards}
        </div>
      </div>
      <div class="shade" data-shade></div>
    </section>

    <!-- 6 Stack -->
    <section id="stack" class="slide flex items-center bg-[var(--paper)]" data-stack data-slide="How I built it">
      <div class="mx-auto grid w-full max-w-6xl gap-10 px-4 py-24 sm:px-6 lg:grid-cols-2">
        <div>
          <p class="text-xs font-semibold tracking-[.2em] text-[var(--grey)] uppercase" data-build>Under the hood</p>
          <h2 class="f-display mt-3 text-[clamp(2.5rem,5vw,4.5rem)] leading-none font-extrabold tracking-[-.03em]" data-build>How I built it</h2>
          <p class="mt-6 max-w-lg text-lg leading-relaxed text-[var(--grey)]" data-build>{p['built']}</p>
        </div>
        <ul class="flex flex-wrap content-center gap-3" aria-label="Technologies">
{stack}
        </ul>
      </div>
      <div class="shade" data-shade></div>
    </section>

    <!-- 7 End -->
    <section id="try-it" class="slide flex items-center bg-[var(--brand)] text-white" data-stack data-slide="Try it">
      <canvas class="pointer-events-none absolute inset-0 h-full w-full" aria-hidden="true" data-particles="contact"></canvas>
      <div class="relative mx-auto w-full max-w-6xl px-4 py-24 sm:px-6">
        <p class="text-xs font-semibold tracking-[.2em] text-white/60 uppercase" data-build>Try it</p>
        <p class="f-display mt-4 text-[clamp(3rem,8vw,7rem)] leading-[.92] font-extrabold tracking-[-.04em]" data-build>{p['end']}</p>
        <div class="mt-10 flex flex-wrap gap-3" data-build>
          <a href="{p['site']}" {EXT} class="rounded-full bg-white px-6 py-3 text-sm font-semibold text-[var(--brand)] transition hover:bg-white/90">{p['end_cta']} →</a>
          <a href="../{p['other_slug']}/" class="rounded-full border border-white/40 px-6 py-3 text-sm font-semibold transition hover:border-white">Next project: {p['other_name']}</a>
        </div>
        <p class="mt-20 flex flex-wrap justify-between gap-3 border-t border-white/15 pt-6 text-sm text-white/60">
          <span>© <span id="year">2026</span> Youness Boualam</span>
          <span><a href="../" class="text-white hover:text-white/70">Home</a> · <a href="../letmesay/" class="text-white hover:text-white/70">Let me say</a> · <a href="../winaruz/" class="text-white hover:text-white/70">Winaruz</a> · <a href="mailto:contact@winaruz.online" class="text-white hover:text-white/70">contact@winaruz.online</a></span>
        </p>
      </div>
    </section>
  </main>

  <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js" defer></script>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js" defer></script>
  <script src="../assets/js/deck.js" defer></script>
  <script>
    // Particles are decoration: load three.js on the visitor's first interaction.
    (() => {{
      const events = ['pointermove', 'pointerdown', 'touchstart', 'wheel', 'scroll', 'keydown'];
      const go = () => {{
        events.forEach(e => removeEventListener(e, go));
        const t = document.createElement('script');
        t.src = 'https://cdnjs.cloudflare.com/ajax/libs/three.js/0.160.0/three.min.js';
        t.onload = () => {{ const p = document.createElement('script'); p.src = '../assets/js/particles.js'; document.body.appendChild(p); }};
        document.body.appendChild(t);
      }};
      events.forEach(e => addEventListener(e, go, {{ once: true, passive: true }}));
    }})();
  </script>
</body>
</html>
'''


def wide(src, alt, cap):
    return f'''            <li class="shrink-0">
              <img src="../assets/img/{src}" width="1200" height="844" alt="{html.escape(alt)}" loading="lazy" decoding="async" class="h-[34vh] w-auto rounded-xl border border-black/10 shadow-lg shadow-black/5 sm:h-[44vh] lg:h-[52vh]">
              <p class="mt-3 text-sm text-[var(--grey)]">{cap}</p>
            </li>'''


def tall(src, alt, cap):
    return f'''            <li class="shrink-0">
              <img src="../assets/img/{src}" width="740" height="1300" alt="{html.escape(alt)}" loading="lazy" decoding="async" class="h-[42vh] w-auto rounded-xl border border-black/10 shadow-lg shadow-black/5 lg:h-[52vh]">
              <p class="mt-3 text-sm text-[var(--grey)]">{cap}</p>
            </li>'''


L = 'class="underline decoration-2 underline-offset-4 decoration-white/60"'

lms = dict(
    slug='letmesay', name='Let me say', site='https://letmesay.online/', color='#e8457a', color_ink='#e8457a', color_acc='#ffffff',
    title='Let me say, a free surprise link maker | Youness Boualam',
    desc='Let me say is a free web app I built to send animated surprise messages with the person\'s name on them, for 16 occasions, in English, French or Arabic.',
    eyebrow='Project 01 · Web app · Free',
    lead='A free web app I built for sending surprise messages, in English, French or Arabic.',
    statement='You write a few words, pick an occasion, and the person opens a short animation with their name on it.',
    details_title='The details',
    built='The app runs on Laravel 13 with Livewire 4. The front end uses Tailwind CSS 4, and the animations use GSAP. The video and image downloads are made in the browser.',
    stack=['Laravel 13', 'Livewire 4', 'Tailwind CSS 4', 'GSAP', 'Mediabunny', 'html-to-image'],
    cta='Make a surprise link', cta2='Read the blog', cta2_url='https://letmesay.online/blog',
    hero_h=834, hero_alt='Let me say homepage',
    facts=[('Occasions', '16'), ('Animations', '33'), ('Languages', '3'), ('Started', 'May 2026'), ('Price', 'Free')],
    shots="\n".join([
        wide('letmesay/occasions.webp', 'Let me say occasions page', 'The occasions page. Each occasion has its own animations.'),
        wide('letmesay/templates.webp', 'Let me say animations page', 'All 33 animations, grouped by occasion.'),
        wide('letmesay/card-generator.webp', 'Let me say card studio', 'The card studio makes a still card you can download.'),
    ]),
    sections=[
        ('What it does', f'<p>You write a message and choose one of 16 occasions, like a birthday, an engagement or an apology. <a href="https://letmesay.online/" target="_blank" rel="noopener" {L}>Let me say</a> turns it into a short animation with sound and the person\'s name on it.</p><p>You can send it as a private link, or download it as an MP4 video or an image. Friends can write one surprise together, and you can schedule it to open on a set day.</p>'),
        ('Languages', '<p>The site and the surprises work in English, French and Arabic.</p>'),
        ('Privacy', '<p>There is no account and no app to install for the person who receives it. Links close 7 days after they are created, and the content is deleted a few days later. Surprise links are not indexed by search engines.</p>'),
    ],
    end='Send your first surprise.', end_cta='Open Let me say', other_slug='winaruz', other_name='Winaruz',
    app={"@type": "WebApplication", "name": "Let me say", "url": "https://letmesay.online/", "applicationCategory": "LifestyleApplication",
         "operatingSystem": "Any (web browser)", "inLanguage": ["en", "fr", "ar"], "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}},
)

wz = dict(
    slug='winaruz', name='Winaruz', site='https://winaruz.online/', color='#1b4a3c', color_ink='#1b4a3c', color_acc='#f0a04b',
    title='Winaruz, a Chrome extension with 30+ tools | Youness Boualam',
    desc='Winaruz is a free Chrome extension I built with more than 30 tools in one window, like tasks, notes, a focus timer and a password manager. No account needed.',
    eyebrow='Project 02 · Chrome extension · Free',
    lead='A free Chrome extension I built with more than 30 tools in one window, for Chrome, Edge and Brave.',
    statement='One window opens from the toolbar, with more than 30 tools inside, and your data stays on your computer.',
    details_title='The details',
    built='The extension is written in Svelte and runs on Manifest V3. The website at winaruz.online runs on Laravel.',
    stack=['Svelte', 'Tailwind CSS', 'shadcn-svelte', 'Rollup', 'Manifest V3', 'Laravel'],
    cta='Discover Winaruz', cta2='Add to Chrome', cta2_url='https://chromewebstore.google.com/detail/winaruz-all-your-daily-to/pbnfnabagamdglagoadfhdjlikkjgkok',
    hero_h=833, hero_alt='Winaruz homepage',
    facts=[('Tools', '30+'), ('Browsers', '3'), ('Version', '1.0.1'), ('Started', 'April 2026'), ('Price', 'Free')],
    shots="\n".join([
        tall('winaruz/home.webp', 'Winaruz home screen', 'Home, with agenda, weather and open tabs.'),
        tall('winaruz/todos.webp', 'Winaruz tasks', 'Tasks, typed in plain language.'),
        tall('winaruz/notes.webp', 'Winaruz notes', 'Notes with folders and pins.'),
        tall('winaruz/pomodoro.webp', 'Winaruz Pomodoro timer', 'Pomodoro timer with presets.'),
        tall('winaruz/vault.webp', 'Winaruz password manager', 'Password manager with a health score.'),
        wide('winaruz/tools-page.webp', 'Winaruz tools page', 'The tools page on winaruz.online.'),
    ]),
    sections=[
        ('What it does', f'<p><a href="https://winaruz.online/" target="_blank" rel="noopener" {L}>Winaruz</a> opens one window from the Chrome toolbar. Inside you get tasks, notes, a calendar, a Pomodoro timer with site blocking, screenshots and screen recording, and many smaller tools.</p><p>You choose which tools to keep from the in-app Tool Market, and Ctrl K jumps to any of them.</p>'),
        ('Passwords and privacy', '<p>The password manager encrypts everything with AES-256 behind a master password, and keeps it on your device. The breach check only sends the first characters of a hash, never the password.</p><p>There is no account and no analytics. Ask AI uses the on-device AI built into Chrome by default, or your own key for Claude, GPT or Gemini.</p>'),
    ],
    end='Add Winaruz to your browser.', end_cta='Open Winaruz', other_slug='letmesay', other_name='Let me say',
    app={"@type": "SoftwareApplication", "name": "Winaruz", "url": "https://winaruz.online/", "applicationCategory": "ProductivityApplication",
         "operatingSystem": "Chrome, Edge, Brave (desktop)", "softwareVersion": "1.0.1",
         "downloadUrl": "https://chromewebstore.google.com/detail/winaruz-all-your-daily-to/pbnfnabagamdglagoadfhdjlikkjgkok",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}},
)

import os
for p in (lms, wz):
    os.makedirs(f"{ROOT}/{p['slug']}", exist_ok=True)
    open(f"{ROOT}/{p['slug']}/index.html", 'w').write(page(p))
print('ok')
