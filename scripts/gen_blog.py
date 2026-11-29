import json, html, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from menu import header

ROOT = '/mnt/technopek/Youness/Projects/yunex'
SITE = 'https://younesboualam.github.io/'
FONTS = 'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700;12..96,800&display=swap'
EXT = 'target="_blank" rel="noopener"'
DATE = '2026-11-28'
DATE_H = '28 November 2026'


def head(title, desc, url, og, kind, ld, base):
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(desc)}">
  <meta name="author" content="Youness Boualam">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <link rel="canonical" href="{url}">
  <meta name="theme-color" content="#ffffff">
  <meta property="og:type" content="{kind}">
  <meta property="og:site_name" content="Youness Boualam">
  <meta property="og:title" content="{html.escape(title)}">
  <meta property="og:description" content="{html.escape(desc)}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITE}{og}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{html.escape(title)}">
  <meta name="twitter:description" content="{html.escape(desc)}">
  <meta name="twitter:image" content="{SITE}{og}">
  <link rel="icon" href="{base}favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="{base}assets/img/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="{FONTS}" media="print" onload="this.media='all'">
  <noscript><link rel="stylesheet" href="{FONTS}"></noscript>
  <link rel="stylesheet" href="{base}assets/css/style.css">
  <link rel="stylesheet" href="{base}assets/css/deck.css">
  <link rel="stylesheet" href="{base}assets/css/article.css">
  <style>
    :root {{ --ink: #000000; --paper: #ffffff; --brand: #371777; --grey: #6a737b; }}
  </style>
  <script type="application/ld+json">
{json.dumps(ld, indent=2, ensure_ascii=False)}
  </script>
</head>
<body class="font-sans antialiased">
  <a href="#main" class="sr-only focus:not-sr-only focus:fixed focus:top-4 focus:left-4 focus:z-[60] focus:rounded-md focus:bg-black focus:px-4 focus:py-2 focus:text-white">Skip to content</a>
  <div class="fixed inset-x-0 top-0 z-50 h-[3px] origin-left scale-x-0 bg-[var(--brand)]" data-progress aria-hidden="true"></div>
'''


FOOT = '''  <footer class="mx-auto flex max-w-6xl flex-wrap justify-between gap-3 border-t border-black/10 px-4 py-8 text-sm text-[var(--grey)] sm:px-6">
    <p>© <span id="year">2026</span> Youness Boualam</p>
    <p><a href="{b}" class="hover:text-black">Home</a> · <a href="{b}letmesay/" class="hover:text-black">Let me say</a> · <a href="{b}winaruz/" class="hover:text-black">Winaruz</a> · <a href="{b}blog/" class="hover:text-black">Blog</a> · <a href="mailto:contact@winaruz.online" class="hover:text-black">contact@winaruz.online</a></p>
  </footer>
  <script>
    document.getElementById('year').textContent = new Date().getFullYear();
    // Reading progress bar.
    (() => {{
      const bar = document.querySelector('[data-progress]');
      const set = () => {{ const max = document.documentElement.scrollHeight - innerHeight; bar.style.transform = `scaleX(${{max > 0 ? scrollY / max : 0}})`; }};
      addEventListener('scroll', set, {{ passive: true }}); set();
    }})();
    // "On this page": highlight the section being read.
    (() => {{
      const links = [...document.querySelectorAll('[data-toc-link]')];
      if (!links.length) return;
      const ids = [...new Set(links.map(l => l.getAttribute('href').slice(1)))];
      const heads = ids.map(id => document.getElementById(id)).filter(Boolean);
      const update = () => {{
        let cur = heads[0]?.id;
        for (const h of heads) if (h.getBoundingClientRect().top < innerHeight * 0.3) cur = h.id;
        links.forEach(l => l.setAttribute('aria-current', l.getAttribute('href') === '#' + cur ? 'true' : 'false'));
      }};
      addEventListener('scroll', update, {{ passive: true }}); update();
      links.forEach(l => l.addEventListener('click', () => l.closest('details')?.removeAttribute('open')));
    }})();
    document.querySelectorAll('header details a').forEach(a => a.addEventListener('click', () => a.closest('details').removeAttribute('open')));
  </script>
</body>
</html>
'''


def words(s):
    return len(re.sub(r'<[^>]+>', ' ', s).split())


def toc_items(body):
    items = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)
    return items + [('sources', 'Sources')]


def toc(items, mobile=False):
    lis = "\n".join(f'            <li><a href="#{i}" class="block border-s-2 border-transparent py-1.5 ps-4 text-[0.95rem] leading-snug text-[var(--grey)] transition hover:text-black aria-[current=true]:border-[var(--brand)] aria-[current=true]:font-semibold aria-[current=true]:text-black" data-toc-link>{re.sub(r"<[^>]+>", "", t)}</a></li>' for i, t in items)
    if mobile:
        return f'''        <details class="mb-10 border-y border-black/10 py-4 lg:hidden">
          <summary class="f-display flex cursor-pointer list-none items-center justify-between text-lg font-bold [&::-webkit-details-marker]:hidden">On this page <span class="text-[var(--brand)]" aria-hidden="true">+</span></summary>
          <ul class="mt-4 -ms-px border-s border-black/10">
{lis}
          </ul>
        </details>'''
    return f'''      <aside class="hidden lg:order-first lg:block" aria-label="On this page">
        <nav class="sticky top-28 sm:ps-5">
          <p class="f-display text-lg font-bold">On this page</p>
          <ul class="mt-4 -ms-px border-s border-black/10">
{lis}
          </ul>
        </nav>
      </aside>'''


def article(a):
    url = f"{SITE}blog/{a['slug']}/"
    mins = max(1, round(words(a['body']) / 220))
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BlogPosting", "@id": url + "#post", "headline": a['h1'], "description": a['desc'], "url": url,
         "mainEntityOfPage": url, "datePublished": a.get("date", DATE), "dateModified": a.get("date", DATE), "inLanguage": "en",
         "image": SITE + a['og'], "wordCount": words(a['body']),
         "author": {"@type": "Person", "@id": SITE + "#person", "name": "Youness Boualam", "url": SITE},
         "publisher": {"@type": "Person", "@id": SITE + "#person", "name": "Youness Boualam"},
         **({"about": {"@id": a['project_url'] + "#app"}} if a.get('project_url') else {}), "isPartOf": {"@id": SITE + "blog/#blog"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "blog/"},
            {"@type": "ListItem", "position": 3, "name": a['h1'], "item": url}]}]}
    sources = "\n".join(f'          <li><a href="{u}" {EXT}>{t}</a></li>' for t, u in a['sources'])
    return head(a['title'], a['desc'], url, a['og'], 'article', ld, '../../') + header('../../', 'blog', '') + f'''

  <main id="main">
    <article>
      <header class="bg-[var(--brand)] text-white">
        <div class="mx-auto max-w-6xl px-4 pt-32 pb-16 sm:px-6"><div class="sm:px-5">
          <nav class="text-xs text-white/70" aria-label="Breadcrumb"><a href="../../" class="underline underline-offset-4 hover:text-white">Home</a> / <a href="../" class="underline underline-offset-4 hover:text-white">Blog</a> / {a['crumb']}</nav>
          <p class="mt-6 inline-flex rounded-full bg-white px-3 py-1 text-xs font-semibold text-[var(--brand)]">{a['tag']}</p>
          <h1 class="f-display mt-4 max-w-4xl text-[clamp(2.25rem,5.5vw,4.25rem)] leading-[1.02] font-extrabold tracking-[-.03em] text-balance">{a['h1']}</h1>
          <p class="mt-6 max-w-2xl text-lg leading-relaxed text-white/85">{a['dek']}</p>
          <p class="mt-8 text-sm text-white/70">By <a href="../../" class="text-white underline underline-offset-4">Youness Boualam</a> · <time datetime="{a.get('date', DATE)}">{a.get('date_h', DATE_H)}</time> · {mins} min read</p>
        </div></div>
      </header>

      <div class="mx-auto grid max-w-6xl gap-12 px-4 py-16 sm:px-6 lg:grid-cols-[240px_minmax(0,1fr)] lg:gap-16">
        <div class="prose min-w-0 max-w-[68ch] sm:ps-5 lg:ps-0">
{toc(toc_items(a['body']), mobile=True)}
{a['body']}

        <h2 id="sources">Sources</h2>
        <ul>
{sources}
        </ul>
        </div>
{toc(toc_items(a['body']))}
      </div>
    </article>

    <section class="bg-[var(--paper)]">
      <div class="mx-auto max-w-6xl px-4 pb-20 sm:px-6">
        <div class="flex flex-col gap-6 rounded-3xl p-8 text-white sm:flex-row sm:items-center sm:justify-between sm:p-10" style="background:{a['cta_bg']}">
          <div>
            <p class="text-xs font-semibold tracking-[.2em] text-white/70 uppercase">{a.get("cta_eyebrow", "The project" if a.get("project_url") else "Next step")}</p>
            <p class="f-display mt-2 text-3xl font-extrabold tracking-tight">{a['cta_title']}</p>
            <p class="mt-2 max-w-md text-white/80">{a['cta_text']}</p>
          </div>
          <div class="flex flex-wrap gap-3">
            <a href="{a.get('cta_url', a.get('project_url'))}" {'' if a.get('cta_url', '').startswith('mailto:') else EXT} class="rounded-full bg-white px-6 py-3 text-sm font-semibold transition hover:bg-white/90" style="color:{a['cta_bg']}">{a['cta_btn']} →</a>
            <a href="{a.get('cta2_url', '../../' + a.get('project_slug', '') + '/')}" class="rounded-full border border-white/40 px-6 py-3 text-sm font-semibold transition hover:border-white">{a.get('cta2_text', 'Project page')}</a>
          </div>
        </div>
      </div>
    </section>
  </main>

''' + FOOT.format(b='../../')


def blog_index(posts):
    url = SITE + 'blog/'
    ld = {"@context": "https://schema.org", "@type": "Blog", "@id": url + "#blog", "url": url, "name": "Youness Boualam, blog",
          "inLanguage": "en", "author": {"@id": SITE + "#person"},
          "blogPost": [{"@type": "BlogPosting", "headline": p['h1'], "url": f"{SITE}blog/{p['slug']}/", "datePublished": p.get("date", DATE)} for p in posts]}
    cards = "\n".join(f'''        <li>
          <a href="{p['slug']}/" class="group block rounded-3xl border border-black/10 p-8 transition hover:border-black/30 sm:p-10">
            <p class="inline-flex rounded-full bg-[var(--brand)] px-3 py-1 text-xs font-semibold text-white">{p['tag']}</p>
            <h2 class="f-display mt-4 text-[clamp(1.6rem,3vw,2.4rem)] leading-tight font-extrabold tracking-tight group-hover:text-[var(--brand)]">{p['h1']}</h2>
            <p class="mt-3 max-w-2xl text-[var(--grey)]">{p['dek']}</p>
            <p class="mt-6 text-sm font-semibold text-[var(--brand)]">Read the article →</p>
          </a>
        </li>''' for p in posts)
    return head('Blog | Youness Boualam', 'Guides on logo design, Chrome extensions and web development, and notes from building Let me say and Winaruz, by Youness Boualam.', url, 'assets/img/og.png', 'website', ld, '../') + header('../', 'blog', '') + f'''

  <main id="main">
    <section class="bg-[var(--brand)] text-white">
      <div class="mx-auto max-w-6xl px-4 pt-32 pb-16 sm:px-6">
        <p class="text-xs font-semibold tracking-[.2em] text-white/70 uppercase">Blog</p>
        <h1 class="f-display mt-3 text-[clamp(3rem,8vw,6.5rem)] leading-[.95] font-extrabold tracking-[-.04em]">Guides and<br>build notes.</h1>
        <p class="mt-6 max-w-xl text-lg text-white/85">Guides on logo design and web development, and notes from building Let me say and Winaruz.</p>
      </div>
    </section>
    <section class="mx-auto max-w-6xl px-4 py-16 sm:px-6">
      <ul class="grid gap-6">
{cards}
      </ul>
    </section>
  </main>

''' + FOOT.format(b='../')


A1 = dict(
    slug='export-mp4-video-in-the-browser',
    title='How I export MP4 videos in the browser for Let me say | Youness Boualam',
    h1='How I export MP4 videos in the browser for Let me say',
    crumb='MP4 in the browser',
    desc='Let me say makes its MP4 videos in the visitor\'s browser with WebCodecs and Mediabunny, frame by frame, so the server never renders anything. Here is how it works.',
    dek='Let me say turns a message into a short animation you can download as a video. The video is made in your browser, and my server only stores the finished file.',
    tag='Let me say · Web dev', tag_bg='#e8457a', tag_fg='#ffffff', og='assets/img/og-letmesay.jpg',
    project_url='https://letmesay.online/', project_slug='letmesay',
    cta_bg='#e8457a', cta_title='Let me say', cta_text='Free animated surprise links with the person\'s name on them. Download one as an MP4 to see this in action.', cta_btn='Make a surprise link',
    sources=[
        ('MDN, WebCodecs API', 'https://developer.mozilla.org/en-US/docs/Web/API/WebCodecs_API'),
        ('MDN, VideoEncoder', 'https://developer.mozilla.org/en-US/docs/Web/API/VideoEncoder'),
        ('Mediabunny documentation', 'https://mediabunny.dev/'),
        ('GSAP docs, gsap.updateRoot()', 'https://gsap.com/docs/v3/GSAP/gsap.updateRoot()'),
        ('html-to-image on GitHub', 'https://github.com/bubkoo/html-to-image'),
        ('h264-mp4-encoder on GitHub', 'https://github.com/TrevorSundberg/h264-mp4-encoder'),
    ],
    body='''        <p>When someone makes a surprise on <a href="https://letmesay.online/" target="_blank" rel="noopener">Let me say</a>, they can download it as an MP4. That video is recorded and encoded in their own browser. My server receives the finished file and stores it. It never renders a single frame.</p>
        <p>This post explains why I did it that way and how the recorder works, with the real settings from the code.</p>

        <h2 id="why">Why the browser does the work</h2>
        <p>Let me say runs on plain shared hosting. There is no ffmpeg on that server, no headless browser, no Node and no queue worker. Rendering videos on the server would mean moving to a different kind of hosting and paying for it.</p>
        <p>Browsers can now encode video themselves through the <a href="https://developer.mozilla.org/en-US/docs/Web/API/WebCodecs_API" target="_blank" rel="noopener">WebCodecs API</a>. So the visitor's browser records the animation, encodes it, and sends the MP4 to a normal Laravel route with a form upload. The server side stays a few lines of code.</p>

        <h2 id="frame-by-frame">Recording frame by frame, not in real time</h2>
        <p>Capturing an animation while it plays in real time only works on fast machines. On a slow phone, capturing one frame takes longer than the gap between frames, so the animation moves on and the video comes out choppy.</p>
        <p>So the recorder drives time itself. A virtual clock moves the page forward by exactly one frame. Every CSS animation and every GSAP timeline is set to that moment. Only then is the frame drawn. It does not matter how long a frame takes to capture, because the animation waits for the recorder. A slow phone and a fast laptop produce the same video.</p>

        <h3 id="gsap">The GSAP problem</h3>
        <p>All the animations use GSAP, and GSAP needed special handling. GSAP reads the time from its own reference to <code>Date.now</code>, taken when it is first imported. My virtual clock replaces <code>Date.now</code> much later, so GSAP never saw it. It kept running in real time while the recorder stepped through the surprise, and the saved frames showed an animation that had barely started.</p>
        <p>The fix was to take GSAP's ticker away and move its global timeline by hand on every frame. GSAP has a method for exactly this, <a href="https://gsap.com/docs/v3/GSAP/gsap.updateRoot()" target="_blank" rel="noopener"><code>gsap.updateRoot()</code></a>.</p>
        <pre><code>// Before recording: stop GSAP from moving on its own.
gsap.ticker.lagSmoothing(0);
gsap.ticker.remove(gsap.updateRoot);
gsap.ticker.sleep();
const origin = gsap.globalTimeline.time();

// For every frame: place the timeline at the frame's time.
gsap.updateRoot(origin + frameTimeInSeconds);</code></pre>
        <p>Removing the ticker listener matters. Without it, any tween created during the recording wakes the ticker up, and GSAP jumps back to real time.</p>

        <h2 id="pixels">Turning the page into pixels</h2>
        <p>Each frame is a piece of the page, not a canvas animation. To get pixels from it, I use <a href="https://github.com/bubkoo/html-to-image" target="_blank" rel="noopener">html-to-image</a>. Its <code>toSvg</code> function copies the element into an SVG, with the fonts embedded so the text looks right. The recorder draws that SVG onto a canvas of 720 × 1280 pixels and reads the image data.</p>
        <p>One detail needed a fix. Inside the SVG copy, some scrolling boxes came out one pixel taller, and Chrome painted scrollbars on top of the artwork. Every frame now gets a bit of CSS that hides all scrollbars.</p>

        <h2 id="encoding">Encoding the MP4 with Mediabunny</h2>
        <p>The frames go to <a href="https://mediabunny.dev/" target="_blank" rel="noopener">Mediabunny</a>, a library that writes MP4 files on top of WebCodecs. Before recording, the code asks the browser whether it can encode H.264 at this size and frame rate. These are the settings Let me say uses today.</p>
        <div class="table-wrap">
          <table>
            <thead><tr><th>Setting</th><th>Value</th></tr></thead>
            <tbody>
              <tr><td>Video size</td><td>720 × 1280</td></tr>
              <tr><td>Frame rate</td><td>15 fps</td></tr>
              <tr><td>Video codec and bitrate</td><td>H.264, 2 Mbps</td></tr>
              <tr><td>Audio</td><td>AAC, 96 kbps, 48 kHz, stereo</td></tr>
              <tr><td>Longest recording</td><td>24 seconds</td></tr>
              <tr><td>Target file size</td><td>under 8 MB (upload limit is 10 MB)</td></tr>
            </tbody>
          </table>
        </div>
        <p>The sound is mixed separately from the sounds the animation played, then added as an AAC track. For a long recording, for example one with a voice note, the video bitrate goes down so the file stays under the size target.</p>

        <h3 id="fallbacks">When the browser cannot do it</h3>
        <p>Not every browser can encode everything. Firefox and Chrome on Linux have no AAC encoder. In that case the code loads a WASM AAC encoder from <code>@mediabunny/aac-encoder</code>, only at that moment, so nobody else downloads it.</p>
        <p>If the browser cannot encode H.264 at all, the recorder falls back to <a href="https://github.com/TrevorSundberg/h264-mp4-encoder" target="_blank" rel="noopener">h264-mp4-encoder</a>, a WASM build of an H.264 encoder. That path has no sound, but the person still gets a video.</p>

        <h2 id="takeaways">What I would tell someone building this</h2>
        <ul>
          <li>Control time yourself. Real-time capture only works on fast machines.</li>
          <li>Check every library that keeps its own clock. GSAP does.</li>
          <li>Ask the browser what it can encode before you start, and keep a fallback.</li>
          <li>Load heavy encoders only when they are needed.</li>
        </ul>
        <p>The result is a video feature that needs nothing special on the server and works on shared hosting.</p>''',
)

A2 = dict(
    slug='building-winaruz-chrome-extension-svelte',
    title='How I built Winaruz, a Chrome extension with 30+ tools, in Svelte | Youness Boualam',
    h1='How I built Winaruz, a Chrome extension with 30+ tools, in Svelte',
    crumb='Building Winaruz',
    desc='Winaruz is a Manifest V3 Chrome extension with more than 30 tools, written in Svelte 5 with a small Laravel-style framework inside. Here is how it is organized.',
    dek='Winaruz puts more than 30 tools in one window. To keep that many tools in one codebase, I built a small framework inside the extension that works like Laravel.',
    tag='Winaruz · Chrome extension', tag_bg='#f0a04b', tag_fg='#1b4a3c', og='assets/img/og-winaruz.jpg',
    project_url='https://winaruz.online/', project_slug='winaruz',
    cta_bg='#1b4a3c', cta_title='Winaruz', cta_text='A free Chrome extension with more than 30 tools in one window. No account needed.', cta_btn='Discover Winaruz',
    sources=[
        ('Chrome for Developers, What is Manifest V3', 'https://developer.chrome.com/docs/extensions/develop/migrate/what-is-mv3'),
        ('Chrome for Developers, chrome.permissions', 'https://developer.chrome.com/docs/extensions/reference/api/permissions'),
        ('Chrome for Developers, chrome.sidePanel', 'https://developer.chrome.com/docs/extensions/reference/api/sidePanel'),
        ('Chrome for Developers, chrome.offscreen', 'https://developer.chrome.com/docs/extensions/reference/api/offscreen'),
        ('Chrome for Developers, Remotely hosted code', 'https://developer.chrome.com/docs/extensions/develop/migrate/remote-hosted-code'),
        ('Svelte documentation', 'https://svelte.dev/docs/svelte/overview'),
    ],
    body='''        <p><a href="https://winaruz.online/" target="_blank" rel="noopener">Winaruz</a> is a Chrome extension that opens one window with more than 30 tools inside, like tasks, notes, a Pomodoro timer and a password manager. The source has 39 module folders today. This post is about how I keep that many tools in one codebase without it falling apart.</p>

        <h2 id="stack">The stack</h2>
        <p>The extension is written in <a href="https://svelte.dev/docs/svelte/overview" target="_blank" rel="noopener">Svelte 5</a> with Tailwind CSS and shadcn-svelte, bundled with Rollup, and runs on <a href="https://developer.chrome.com/docs/extensions/develop/migrate/what-is-mv3" target="_blank" rel="noopener">Manifest V3</a>. Data is stored in Chrome's own storage through small model classes. The website at winaruz.online is a separate Laravel app.</p>

        <h2 id="laravel-style">A Laravel-style framework inside an extension</h2>
        <p>My web apps, like Let me say, run on Laravel, and I wanted the extension to feel the same to work on. So Winaruz has a small framework in <code>src/vendor/framework/</code> that copies Laravel's ideas.</p>
        <ul>
          <li>Routes are declared in a <code>routes/web.js</code> file per tool, with names, groups and middleware.</li>
          <li>Each page has an invokable controller, one action per class, like <code>ListTodos</code> or <code>StoreTodo</code>.</li>
          <li>Each tool has a service provider with <code>install()</code> and <code>uninstall()</code> hooks.</li>
          <li>Middleware guards routes, for example a route that needs an optional permission.</li>
        </ul>
        <p>Under the hood it is still a client-side Svelte app. The verbs like <code>Router.post</code> are only labels, and the router underneath runs in the browser. But when I open any tool, I know where everything is.</p>

        <h2 id="mini-apps">Every tool is a small app of its own</h2>
        <p>The rule that helped most is that a tool never uses another tool's code. Each folder in <code>src/modules/</code> has its own routes, controllers, models, views, translations and provider. If two tools need the same thing, it moves to the shared core instead.</p>
        <p>This is what makes the Tool Market possible. People install only the tools they want, and removing one cannot break another. It also means I can add a new tool without reading the rest of the code first.</p>

        <h2 id="entry-points">Four entry points</h2>
        <p>A Manifest V3 extension runs code in several places, and each one has its own bootstrap file that finds the tools' files.</p>
        <ul>
          <li><strong>The window</strong> loads every tool's routes and renders the Svelte app. It can also open in the browser's side panel.</li>
          <li><strong>The service worker</strong> runs the background jobs, alarms and message routes.</li>
          <li><strong>The content script</strong> runs in web pages for tools that need to touch the page, like the screenshot or form filler tools.</li>
          <li><strong>The offscreen document</strong> plays sounds and clears the clipboard, because a service worker cannot do either. Chrome provides the <a href="https://developer.chrome.com/docs/extensions/reference/api/offscreen" target="_blank" rel="noopener">offscreen API</a> for exactly this kind of work.</li>
        </ul>

        <h2 id="permissions">Asking for permissions only when needed</h2>
        <p>An extension with 30 tools could ask for a scary list of permissions on install. Winaruz asks only for the basics, like storage, alarms, notifications, the side panel and the context menu. Seventeen other permissions are optional, like tabs, bookmarks or downloads.</p>
        <p>A tool that needs one of them asks when you first open it, through the <a href="https://developer.chrome.com/docs/extensions/reference/api/permissions" target="_blank" rel="noopener">chrome.permissions API</a>. All those requests go through one class, <code>PermissionGate</code>, which opens a page that explains what the permission is for.</p>

        <h2 id="no-remote-code">No remote code, and one class per browser API</h2>
        <p>Manifest V3 does not allow <a href="https://developer.chrome.com/docs/extensions/develop/migrate/remote-hosted-code" target="_blank" rel="noopener">remotely hosted code</a>, and I went further. The window loads no remote fonts or styles either. Fonts and icons ship inside the extension, and every outside service a tool contacts is listed on the privacy page.</p>
        <p>Every browser API is wrapped in its own class in <code>src/vendor/chrome/</code>, like <code>Tab</code>, <code>Storage</code> or <code>Download</code>. The tools never call <code>chrome.*</code> directly. If I make a Firefox build one day, only those classes have to change.</p>

        <h2 id="languages">Three languages, including Arabic</h2>
        <p>Winaruz works in English, French and Arabic. Every text goes through a <code>__()</code> function, like in Laravel, and each tool keeps its own translation files. For Arabic the window switches to right to left, so the layout only uses logical Tailwind classes like <code>ms-</code> and <code>pe-</code> instead of left and right.</p>

        <h2 id="takeaways">What I would do again</h2>
        <ul>
          <li>Pick one structure and apply it to every tool, even small ones.</li>
          <li>Never let a tool import another tool.</li>
          <li>Keep install permissions short, and ask for the rest at the moment they are used.</li>
          <li>Wrap browser APIs early. It costs little and keeps the tools clean.</li>
        </ul>''',
)

from posts_general import POSTS as GENERAL
POSTS = GENERAL + [A1, A2]
for a in POSTS:
    os.makedirs(f"{ROOT}/blog/{a['slug']}", exist_ok=True)
    open(f"{ROOT}/blog/{a['slug']}/index.html", 'w').write(article(a))
open(f"{ROOT}/blog/index.html", 'w').write(blog_index(POSTS))
print('ok', [round(words(a['body'])) for a in POSTS])
