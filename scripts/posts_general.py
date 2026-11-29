"""General how-to articles (not about my own projects).

Voice rules: plain words, short sentences, no em dashes, no colon reveals,
no invented facts. Every number comes from a cited official page or from math.
"""

EXT = 'target="_blank" rel="noopener"'


def a(url, text):
    return f'<a href="{url}" {EXT}>{text}</a>'


def takeaways(*items):
    lis = "\n".join(f"            <li>{i}</li>" for i in items)
    return f'''        <div class="takeaways">
          <p class="takeaways-title">Key takeaways</p>
          <ul>
{lis}
          </ul>
        </div>'''


LOGO = dict(tag='Logo design', tag_bg='#ffffff', tag_fg='#371777', date='2026-11-29', date_h='29 November 2026')
EXTN = dict(tag='Chrome extensions', tag_bg='#f0a04b', tag_fg='#1b4a3c', date='2026-11-29', date_h='29 November 2026')
WEB = dict(tag='Web dev', tag_bg='#e8457a', tag_fg='#ffffff', date='2026-11-29', date_h='29 November 2026')

CTA_WORK = dict(cta_bg='#371777', cta_title='Need a logo or a website?',
                cta_text='I design logos and build websites and web apps. Send me a short message about your project.',
                cta_btn='Email me', cta_url='mailto:contact@winaruz.online', cta2_text='See my logos', cta2_url='../../#logos')
CTA_EXT = dict(cta_bg='#1b4a3c', cta_title='See a big extension in practice',
               cta_text='Winaruz is my own Chrome extension with more than 30 tools in one window. It is free.',
               cta_btn='Discover Winaruz', cta_url='https://winaruz.online/', cta2_text='How I built it', cta2_url='../building-winaruz-chrome-extension-svelte/')
CTA_LMS = dict(cta_bg='#e8457a', cta_title='See it working',
               cta_text='Let me say records its surprise animations as MP4 files in the browser, with this same approach.',
               cta_btn='Open Let me say', cta_url='https://letmesay.online/', cta2_text='How Let me say does it', cta2_url='../export-mp4-video-in-the-browser/')

POSTS = []

# ---------------------------------------------------------------- 1. Modern logo
POSTS.append(dict(**LOGO, **CTA_WORK,
    slug='how-to-design-a-modern-logo',
    title='How to design a modern logo, step by step | Youness Boualam',
    h1='How to design a modern logo, step by step',
    crumb='Design a modern logo',
    desc='A practical process to design a modern logo, from the client brief and paper sketches to a vector grid, type, colour, small-size tests and the final versions.',
    dek='A clear process for designing a logo that works on a phone screen, on a sign and in one colour, from the first questions to the final files.',
    og='assets/img/og.png',
    sources=[('Open Font License, official site', 'https://openfontlicense.org/'),
             ('W3C, Understanding WCAG 2.2 contrast minimum', 'https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html'),
             ('MDN, SVG documentation', 'https://developer.mozilla.org/en-US/docs/Web/SVG'),
             ('Inkscape, free vector editor', 'https://inkscape.org/')],
    body=f'''        <p>A modern logo is simple enough to read at 32 pixels and strong enough to work in black only. Getting there is mostly a matter of order. You ask the right questions first, you sketch before you open the computer, and you add colour last.</p>
        <p>This guide walks through that order, step by step.</p>
{takeaways('Write a short brief with the client before drawing anything.', 'Sketch many rough ideas on paper, then build only the best ones in vector.', 'Design in black first and add colour at the end.', 'Test the logo at favicon size and on dark backgrounds before you show it.', 'Deliver several versions, not one file.')}

        <h2 id="brief">Start with a short brief</h2>
        <p>A logo is an answer, so you need the question first. Before you draw, sit with the client for half an hour and write down their answers. These questions cover most projects.</p>
        <ul>
          <li>What is the exact name, with the exact spelling and capitals?</li>
          <li>What does the business do, in one sentence?</li>
          <li>Who are the customers?</li>
          <li>Where will the logo appear most? A website, a shop sign, packaging, a uniform?</li>
          <li>Which colours or styles do they not want?</li>
          <li>Who are their main competitors?</li>
        </ul>
        <p>Send the brief back to the client and ask them to confirm it. When feedback comes later, you can check it against what you agreed on.</p>

        <h2 id="research">Look at the category</h2>
        <p>Collect the logos of the competitors and of a few well known brands in the same field. Put them on one page. You will quickly see what everyone does, like the same blue or the same leaf icon.</p>
        <p>You do not have to break every habit of the category. People should still guess the field. But you want one thing that makes this logo easy to tell apart.</p>

        <h2 id="sketch">Sketch on paper first</h2>
        <p>Paper is faster than any software for ideas. Fill a page with small, rough thumbnails. Try the full name, the initials, a symbol, and a symbol inside a shape. Do not judge them yet.</p>
        <p>Then circle the three or four ideas that still read well when you step back from the page. Only those go to the computer.</p>

        <h2 id="vector">Build it in vector on a grid</h2>
        <p>Draw the chosen ideas in a vector editor like Illustrator, Figma or the free {a('https://inkscape.org/', 'Inkscape')}. Vector shapes scale to any size without losing quality, which is why the final logo must be vector.</p>
        <p>Use a simple grid and basic shapes. Circles, squares and straight lines with the same thickness make a logo feel calm and solid. Keep the number of shapes low. Every extra detail disappears at small sizes anyway.</p>
        <p>Check the optical balance by eye, not only with numbers. A circle often needs to be slightly bigger than a square to look the same size.</p>

        <h2 id="type">Choose the type</h2>
        <p>Most logos have the name written next to the symbol. You can draw custom letters or start from a typeface and adjust it.</p>
        <p>If you use a typeface, check its licence before you deliver. Fonts under the {a('https://openfontlicense.org/', 'SIL Open Font License')} can be used in logos, and many free fonts use it. Paid fonts each have their own terms, so read them.</p>
        <p>Adjust the spacing between letters by hand. Default spacing is made for running text, and a logo usually needs it a bit tighter and more even.</p>

        <h2 id="colour">Add colour last</h2>
        <p>Design the whole logo in black on white first. If it works in one colour, it will work everywhere, including on a stamp, an embroidery or a fax.</p>
        <p>Then pick one main colour and, at most, one accent. Write down the HEX value for screens. If the logo will be printed, ask the printer for the CMYK values that match.</p>
        <p>When the logo includes text that people need to read, check the contrast against its background. The {a('https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html', 'WCAG contrast guidance')} asks for a ratio of at least 4.5 to 1 for normal text, which is a useful target for small brand text too.</p>

        <h2 id="test">Test it before you show it</h2>
        <p>Put the logo in real places before the client sees it. These tests catch most problems.</p>
        <ul>
          <li>Shrink it to 32 and 16 pixels, the size of a browser tab icon.</li>
          <li>Put it on a dark background and on a photo.</li>
          <li>Print it in black on plain paper.</li>
          <li>Look at it from across the room.</li>
        </ul>
        <p>If a detail disappears at small sizes, remove it or make a simpler icon version for those uses.</p>

        <h2 id="versions">Make the versions</h2>
        <p>One file is never enough. A complete logo usually comes with a main version, a horizontal version, a stacked version and an icon on its own. Each of them needs a full colour, an all black and an all white file.</p>
        <p>I wrote a separate guide on <a href="../logo-files-to-give-a-client/">which logo files to give a client</a>, with the formats and a folder structure.</p>

        <h2 id="present">Present it in context</h2>
        <p>Show the logo on a website header, a business card or a sign, not only on a white page. Clients judge a logo much better when they see it where it will live.</p>
        <p>Show two or three directions at most, and explain each one in a sentence linked to the brief. Too many options make the choice harder, not easier.</p>

        <h2 id="faq">Common questions</h2>
        <h3>Does a logo need a symbol?</h3>
        <p>No. Many strong logos are only the name in a well drawn typeface. A symbol helps when the logo has to work in a very small square, like an app icon or a profile picture.</p>
        <h3>Can I use a free font in a client logo?</h3>
        <p>Yes, if its licence allows it. The Open Font License does. Always check the licence file that comes with the font.</p>
        <h3>Should I design in Illustrator or Figma?</h3>
        <p>Either works, as long as the final file is vector and can be exported as SVG and PDF. Use the tool you know best.</p>
        <p>If you want to try a very geometric style, I also wrote about <a href="../square-kufic-arabic-logo/">designing an Arabic logo in square Kufic</a>.</p>'''))

# ---------------------------------------------------------------- 2. Square Kufic
POSTS.append(dict(**LOGO, **CTA_WORK,
    slug='square-kufic-arabic-logo',
    title='How to design an Arabic logo in square Kufic | Youness Boualam',
    h1='How to design an Arabic logo in square Kufic',
    crumb='Square Kufic logo',
    desc='How to design an Arabic logo in square Kufic, the geometric script built on a grid of squares. Grid setup, letter planning, readability and export.',
    dek='Square Kufic builds Arabic letters from squares on a grid. It turns a name into a square mark, which makes it a strong base for a logo.',
    og='assets/img/og.png',
    sources=[('Wikipedia, Kufic script (includes square Kufic)', 'https://en.wikipedia.org/wiki/Kufic'),
             ('MDN, SVG documentation', 'https://developer.mozilla.org/en-US/docs/Web/SVG')],
    body=f'''        <p>Square Kufic is a geometric form of Arabic writing where every stroke follows a grid of squares. It has been used for centuries on buildings and tile work, and {a('https://en.wikipedia.org/wiki/Kufic', 'the Wikipedia article on Kufic')} covers its history.</p>
        <p>For a logo, it has a clear advantage. The whole name fits inside a square, so it works as an icon, a stamp or a profile picture without any extra symbol. You can see one I made for Lycée Technique Ibn Alhaitam in the <a href="../../#logos">logo section of my home page</a>.</p>
{takeaways('Pick one grid module and use it for both the strokes and the gaps.', 'Write the name out and plan every letter before you draw.', 'Fill the square evenly so the mark reads as one block.', 'Test readability with people who read Arabic.', 'Build it from squares in vector, then merge the shapes.')}

        <h2 id="grid">Set up the grid</h2>
        <p>Start with a square grid, for example 15 by 15 cells. In most square Kufic, a stroke is one cell wide and the space between two strokes is also one cell. Keeping stroke and gap equal is what gives the style its even, woven look.</p>
        <p>An odd number of cells helps, because it gives you a centre cell. A larger grid gives you more room for long names, but every extra row makes the mark denser and harder to read small.</p>

        <h2 id="plan">Plan the letters</h2>
        <p>Write the name in normal Arabic first and list its letters in order. Remember that Arabic reads from right to left, and that some letters join the next one while others do not.</p>
        <p>Decide which letters will be tall strokes and which will run along the bottom line. Letters with tall vertical strokes, like alif and lam, are useful because they can form the sides of the square.</p>
        <p>In square Kufic the dots are often dropped or replaced by small squares. Keep the dots when two letters would otherwise look the same in the name you are writing.</p>

        <h2 id="layout">Choose a layout</h2>
        <p>There are a few common ways to place a name in the square.</p>
        <ul>
          <li>One line that wraps around the frame and turns inwards like a spiral.</li>
          <li>The same word repeated four times and rotated around the centre.</li>
          <li>Two or three short lines stacked, read from top to bottom.</li>
        </ul>
        <p>Sketch each option roughly on grid paper. Pick the one where the letters stay easy to find and the square is filled evenly, without large empty corners.</p>

        <h2 id="draw">Draw it cell by cell</h2>
        <p>Move to a vector editor and recreate the grid with a square shape you can copy. Fill cells one by one, following your sketch. Work on the main strokes first, then the joins, then the small details.</p>
        <p>Step back often and squint. A good square Kufic mark looks like a balanced pattern from far away and becomes a name when you look closely.</p>

        <h2 id="read">Keep it readable</h2>
        <p>The biggest risk is a mark that looks good but nobody can read. Show it to several people who read Arabic, without telling them the name, and ask what it says.</p>
        <p>If they hesitate, find the letter that causes it. Often a short stroke needs one more cell, or two letters need a clearer gap between them.</p>

        <h2 id="latin">Add the Latin name</h2>
        <p>Many clients also need the name in French or English. Place it under or next to the square, in a typeface with straight, geometric shapes so it matches the Kufic.</p>
        <p>Match the visual weight of the Latin text to the Kufic strokes. If the Kufic is heavy and the Latin text is thin, the two parts will look like separate logos.</p>

        <h2 id="export">Clean up and export</h2>
        <p>When the design is final, select all the squares and merge them into single shapes with your editor's union or pathfinder tool. This removes hairline gaps between cells and keeps the file small.</p>
        <p>Then test the mark at small sizes. If it fills in at 32 pixels, make a simplified version with fewer rows for icons. Export it as SVG and PDF like any other logo. My guide on <a href="../logo-files-to-give-a-client/">logo files to give a client</a> lists the rest.</p>

        <h2 id="mistakes">Common mistakes</h2>
        <ul>
          <li>Strokes of different widths, which break the grid.</li>
          <li>A letter shape that changes the meaning of the word.</li>
          <li>Too many rows, so the mark turns into a dark block when small.</li>
          <li>A Latin name that does not match the weight of the Kufic.</li>
        </ul>
        <p>For the general process around the mark, from the brief to the presentation, see <a href="../how-to-design-a-modern-logo/">how to design a modern logo, step by step</a>.</p>'''))

# ---------------------------------------------------------------- 3. Logo files
POSTS.append(dict(**LOGO, **CTA_WORK,
    slug='logo-files-to-give-a-client',
    title='Which logo files to give a client, with a folder structure | Youness Boualam',
    h1='Which logo files to give a client',
    crumb='Logo files for clients',
    desc='The logo files to deliver to a client. SVG, PDF and PNG formats, colour versions, RGB and CMYK values, web icons and a ready folder structure.',
    dek='A finished logo is a folder, not a file. This is the set of formats and versions to deliver so the client never has to come back asking for a different one.',
    og='assets/img/og.png',
    sources=[('MDN, SVG documentation', 'https://developer.mozilla.org/en-US/docs/Web/SVG'),
             ('MDN, Favicon', 'https://developer.mozilla.org/en-US/docs/Glossary/Favicon'),
             ('web.dev, Add a web app manifest', 'https://web.dev/articles/add-manifest'),
             ('Open Font License, official site', 'https://openfontlicense.org/')],
    body=f'''        <p>The day you deliver a logo, the client will use it on a website, a printed card, a social profile and a shop sign. Each of those needs a different file. If you only send one PNG, they will come back, or worse, they will stretch a blurry copy.</p>
        <p>Here is what to put in the folder.</p>
{takeaways('Send vector files (SVG and PDF) as the source of every other file.', 'Include full colour, all black and all white versions of each layout.', 'Give the colours in HEX and RGB for screens, and CMYK for print.', 'Add web icons and a square version for profile pictures.', 'Organise everything in named folders with a short brand sheet.')}

        <h2 id="formats">The formats</h2>
        <h3>SVG for the web</h3>
        <p>{a('https://developer.mozilla.org/en-US/docs/Web/SVG', 'SVG')} is a vector format that browsers display directly. It stays sharp at any size and is usually small. It is the best file for a website header.</p>
        <h3>PDF for print</h3>
        <p>A vector PDF is what most printers ask for. It keeps the shapes sharp and opens without special software. Some print shops still ask for EPS, so you can add one if your editor exports it.</p>
        <h3>PNG for everything else</h3>
        <p>PNG supports a transparent background, so the logo can sit on any colour. Export it at a few widths, for example 500, 1000 and 2000 pixels, so the client can pick the right one without resizing.</p>
        <h3>JPG only on a background</h3>
        <p>JPG has no transparency. Include one on a white background for people who need to paste the logo into a document or an email.</p>

        <h2 id="versions">The versions</h2>
        <p>Most logos need several layouts. A main version, a horizontal one for website headers, a stacked one for square spaces, and the icon on its own.</p>
        <p>Each layout then comes in three colour versions.</p>
        <ul>
          <li>Full colour, for most uses.</li>
          <li>All black, for one colour printing and stamps.</li>
          <li>All white, for dark backgrounds and photos.</li>
        </ul>

        <h2 id="colours">Colour values</h2>
        <p>Screens and printers use different colour systems, so give both. HEX and RGB values are for screens. CMYK values are for print, and they are best confirmed with the printer because paper and inks change the result.</p>
        <p>If the brand uses a spot colour from a printed colour guide, add its reference too. Put all of these values in the brand sheet described below.</p>

        <h2 id="web">Web and app icons</h2>
        <p>A website also needs small icons. The {a('https://developer.mozilla.org/en-US/docs/Glossary/Favicon', 'favicon')} is the icon in the browser tab. Use the simplified icon version for it, because the full logo is unreadable at that size.</p>
        <p>If the site can be installed on a phone, its manifest needs larger icons. The {a('https://web.dev/articles/add-manifest', 'web.dev guide on web app manifests')} recommends a 192 by 192 and a 512 by 512 pixel icon.</p>
        <p>Add a square version with some empty space around the icon for social profile pictures. Many platforms crop those images to a circle, so keep the icon away from the corners.</p>

        <h2 id="folder">A folder structure that works</h2>
        <p>Name the folders by use, so the client finds files without opening each one.</p>
        <pre><code>brand-name-logo/
  01-vector/        svg and pdf, every layout and colour
  02-png/           transparent png in three widths
  03-jpg/           white background versions
  04-web-icons/     favicon, 192 and 512 icons
  05-social/        square profile picture
  brand-sheet.pdf   colours, fonts, spacing rules</code></pre>
        <p>Name each file the same way, for example <code>brandname-horizontal-white.svg</code>. Consistent names save the client a lot of guessing.</p>

        <h2 id="sheet">The brand sheet</h2>
        <p>Add a one or two page PDF that explains how to use the logo. Keep it short. Show the colour values, the fonts with a note about their licence, the minimum size, and the empty space to keep around the logo.</p>
        <p>If you used a font under the {a('https://openfontlicense.org/', 'Open Font License')}, say so and link to where the client can download it.</p>

        <h2 id="faq">Common questions</h2>
        <h3>Should I send the working file from Illustrator or Figma?</h3>
        <p>Agree on it in the brief. Some clients pay for the source file, others only need the exports. The vector PDF and SVG already let another designer reuse the logo.</p>
        <h3>Do I need EPS files?</h3>
        <p>Not usually. PDF and SVG cover most needs. Add EPS only if the client or their printer asks for it.</p>
        <p>The files come at the end of the process. If you are still at the start, read <a href="../how-to-design-a-modern-logo/">how to design a modern logo, step by step</a>.</p>'''))

# ---------------------------------------------------------------- 4. Chrome extension A-Z
POSTS.append(dict(**EXTN, **CTA_EXT,
    slug='how-to-build-a-chrome-extension',
    title='How to build a Chrome extension from A to Z (Manifest V3) | Youness Boualam',
    h1='How to build a Chrome extension from A to Z',
    crumb='Build a Chrome extension',
    desc='Build a Chrome extension with Manifest V3, step by step. The manifest, a popup, loading it unpacked, a service worker, chrome.storage, permissions and debugging.',
    dek='A Chrome extension is a folder of HTML, CSS and JavaScript with one manifest file. This guide builds a small working one and explains each part on the way.',
    og='assets/img/og-winaruz.jpg',
    sources=[('Chrome for Developers, Hello World tutorial', 'https://developer.chrome.com/docs/extensions/get-started/tutorial/hello-world'),
             ('Chrome for Developers, manifest background key', 'https://developer.chrome.com/docs/extensions/reference/manifest/background'),
             ('Chrome for Developers, service worker lifecycle', 'https://developer.chrome.com/docs/extensions/develop/concepts/service-workers/lifecycle'),
             ('Chrome for Developers, chrome.storage', 'https://developer.chrome.com/docs/extensions/reference/api/storage'),
             ('Chrome for Developers, content scripts', 'https://developer.chrome.com/docs/extensions/develop/concepts/content-scripts'),
             ('Chrome for Developers, chrome.permissions', 'https://developer.chrome.com/docs/extensions/reference/api/permissions')],
    body=f'''        <p>You do not need a framework to build a Chrome extension. You need a folder, a <code>manifest.json</code> file and a bit of HTML and JavaScript. In this guide we build a small extension with a popup that counts clicks and remembers the number.</p>
        <p>I build my own extension, <a href="https://winaruz.online/" {EXT}>Winaruz</a>, with the same building blocks, just many more of them.</p>
{takeaways('Every extension starts with a manifest.json file at the root of its folder.', 'You test it by loading the folder unpacked from chrome://extensions.', 'Background code runs in a service worker that Chrome stops when idle.', 'Save data with chrome.storage, not in global variables.', 'Ask only for the permissions you need.')}

        <h2 id="manifest">Create the folder and the manifest</h2>
        <p>Create a folder called <code>click-counter</code>. Inside it, create <code>manifest.json</code>. This file tells Chrome the name of the extension, its version and what it contains.</p>
        <pre><code>{{
  "manifest_version": 3,
  "name": "Click Counter",
  "description": "Counts your clicks and remembers the total.",
  "version": "1.0",
  "action": {{
    "default_popup": "popup.html"
  }},
  "permissions": ["storage"]
}}</code></pre>
        <p><code>manifest_version</code> must be 3. The <code>action</code> key adds a button in the toolbar, and <code>default_popup</code> is the page that opens when you click it. The <code>storage</code> permission lets us save the count.</p>

        <h2 id="popup">Add a popup</h2>
        <p>Create <code>popup.html</code> next to the manifest.</p>
        <pre><code>&lt;!doctype html&gt;
&lt;html&gt;
  &lt;body style="width: 200px; font-family: sans-serif"&gt;
    &lt;p&gt;Clicks: &lt;strong id="count"&gt;0&lt;/strong&gt;&lt;/p&gt;
    &lt;button id="add"&gt;Click me&lt;/button&gt;
    &lt;script src="popup.js"&gt;&lt;/script&gt;
  &lt;/body&gt;
&lt;/html&gt;</code></pre>
        <p>Extensions cannot run inline JavaScript, so the script goes in its own file, <code>popup.js</code>.</p>
        <pre><code>const count = document.getElementById('count');
const button = document.getElementById('add');

chrome.storage.local.get({{ clicks: 0 }}).then(({{ clicks }}) =&gt; {{
  count.textContent = clicks;
}});

button.addEventListener('click', async () =&gt; {{
  const {{ clicks }} = await chrome.storage.local.get({{ clicks: 0 }});
  await chrome.storage.local.set({{ clicks: clicks + 1 }});
  count.textContent = clicks + 1;
}});</code></pre>

        <h2 id="load">Load it in Chrome</h2>
        <p>Open <code>chrome://extensions</code>, turn on <strong>Developer mode</strong> in the top right corner, click <strong>Load unpacked</strong> and select your folder. The extension appears in the list and its button appears in the toolbar, sometimes behind the puzzle icon.</p>
        <p>Click the button and the popup opens. Close it and open it again, and the count is still there, because it lives in storage.</p>
        <p>When you change the manifest or background code, click the reload icon on the extension card. Changes to the popup show up the next time you open it.</p>

        <h2 id="service-worker">Add a service worker for background work</h2>
        <p>Code that must run without the popup open, like alarms or reacting to new tabs, goes in a service worker. Register it in the manifest with the {a('https://developer.chrome.com/docs/extensions/reference/manifest/background', 'background key')}.</p>
        <pre><code>"background": {{
  "service_worker": "background.js"
}}</code></pre>
        <pre><code>// background.js
chrome.runtime.onInstalled.addListener(() =&gt; {{
  chrome.storage.local.set({{ clicks: 0 }});
}});</code></pre>
        <p>Two rules from the {a('https://developer.chrome.com/docs/extensions/develop/concepts/service-workers/lifecycle', 'service worker lifecycle docs')} matter a lot. The worker has no access to the page DOM, and Chrome stops it after about 30 seconds without events. When it stops, every global variable is lost, so anything you need later must be saved in storage.</p>

        <h2 id="storage">Save data with chrome.storage</h2>
        <p>The {a('https://developer.chrome.com/docs/extensions/reference/api/storage', 'chrome.storage API')} has several areas. Choose based on what you store.</p>
        <div class="table-wrap">
          <table>
            <thead><tr><th>Area</th><th>Use it for</th><th>Size limit</th></tr></thead>
            <tbody>
              <tr><td><code>local</code></td><td>Most data, kept on this device</td><td>10 MB, more with <code>unlimitedStorage</code></td></tr>
              <tr><td><code>sync</code></td><td>Small settings that follow the user's Chrome account</td><td>About 100 KB, 8 KB per item</td></tr>
              <tr><td><code>session</code></td><td>Temporary data, kept in memory</td><td>10 MB, cleared when the browser restarts</td></tr>
            </tbody>
          </table>
        </div>
        <p>The web <code>localStorage</code> API is not available in service workers, so use <code>chrome.storage</code> everywhere for consistency.</p>

        <h2 id="content-scripts">Work with web pages</h2>
        <p>To read or change a web page, you use a {a('https://developer.chrome.com/docs/extensions/develop/concepts/content-scripts', 'content script')}. It runs inside the page and can read its DOM. It talks to the rest of your extension with messages.</p>
        <pre><code>"content_scripts": [
  {{
    "matches": ["https://example.com/*"],
    "js": ["content.js"]
  }}
]</code></pre>
        <p>Keep <code>matches</code> as narrow as you can. An extension that runs on every website gets a stronger warning at install and a longer review in the Chrome Web Store.</p>

        <h2 id="permissions">Ask for as little as possible</h2>
        <p>Every permission in the manifest is shown to users before they install. Fewer permissions mean more installs and an easier review.</p>
        <p>If a feature needs a permission that only some users will use, list it under <code>optional_permissions</code> and request it with the {a('https://developer.chrome.com/docs/extensions/reference/api/permissions', 'chrome.permissions API')} when the user turns that feature on. In Winaruz, most tools work this way.</p>

        <h2 id="debug">Debug it</h2>
        <ul>
          <li>Right click inside the popup and choose <strong>Inspect</strong> to open DevTools for it.</li>
          <li>On <code>chrome://extensions</code>, the extension card has a link to inspect the service worker.</li>
          <li>Errors also show up on the card through an <strong>Errors</strong> button.</li>
        </ul>

        <h2 id="next">What comes next</h2>
        <p>Add an icon, a real design and the features you need. When it works well, the next step is the store. I wrote a separate guide on <a href="../publish-chrome-extension-chrome-web-store/">how to publish a Chrome extension on the Chrome Web Store</a>.</p>
        <p>If you want to see how a much larger extension can be organised, read <a href="../building-winaruz-chrome-extension-svelte/">how I built Winaruz with 30+ tools in Svelte</a>.</p>'''))

# ---------------------------------------------------------------- 5. Publish on CWS
POSTS.append(dict(**EXTN, **CTA_EXT,
    slug='publish-chrome-extension-chrome-web-store',
    title='How to publish a Chrome extension on the Chrome Web Store | Youness Boualam',
    h1='How to publish a Chrome extension on the Chrome Web Store',
    crumb='Publish on the Chrome Web Store',
    desc='How to publish a Chrome extension on the Chrome Web Store. Developer account, ZIP package, store images, the privacy tab, review times and what to do after a rejection.',
    dek='Your extension works on your machine. This guide covers everything between that and a public listing, based on Google\'s official documentation.',
    og='assets/img/og-winaruz.jpg',
    sources=[('Chrome for Developers, Register your developer account', 'https://developer.chrome.com/docs/webstore/register'),
             ('Chrome for Developers, Publish in the Chrome Web Store', 'https://developer.chrome.com/docs/webstore/publish'),
             ('Chrome for Developers, Supplying images', 'https://developer.chrome.com/docs/webstore/images'),
             ('Chrome for Developers, Fill out the privacy fields', 'https://developer.chrome.com/docs/webstore/cws-dashboard-privacy'),
             ('Chrome for Developers, Chrome Web Store review process', 'https://developer.chrome.com/docs/webstore/review-process'),
             ('Chrome for Developers, Program policies', 'https://developer.chrome.com/docs/webstore/program-policies')],
    body=f'''        <p>Publishing a Chrome extension takes an afternoon of preparation and then a review by Google. Most of the work is in the store listing and the privacy fields, not in the code.</p>
        <p>Here are the steps in order, with the requirements from Google's own documentation.</p>
{takeaways('Register a developer account and pay the one-time registration fee.', 'Zip the extension folder with the manifest and a 128 pixel icon inside.', 'Prepare at least one screenshot at 1280 by 800 pixels.', 'Fill in the privacy tab carefully, with one clear purpose and a reason for every permission.', 'Most reviews take a few days, longer for new developers and broad permissions.')}

        <h2 id="account">Register a developer account</h2>
        <p>Go to the Chrome Web Store developer dashboard, sign in with a Google account, accept the developer agreement and pay the {a('https://developer.chrome.com/docs/webstore/register', 'one-time registration fee')}.</p>
        <p>Choose the account email carefully. Google's documentation says you cannot change it after the account is created. A dedicated address for your extensions is usually a good idea.</p>
        <p>New publishers can have up to two published extensions at first, according to the {a('https://developer.chrome.com/docs/webstore/publish', 'publishing guide')}.</p>

        <h2 id="package">Prepare the package</h2>
        <p>Make sure <code>manifest.json</code> is valid and sits at the root of the folder. Remove anything users do not need, like source maps, test files or notes. Then zip the folder.</p>
        <p>The ZIP must include a 128 by 128 pixel PNG icon. The {a('https://developer.chrome.com/docs/webstore/images', 'image guidelines')} suggest 96 by 96 pixels of artwork with 16 pixels of transparent space on each side.</p>
        <p>Code can be minified, but not obfuscated. The {a('https://developer.chrome.com/docs/webstore/review-process', 'review documentation')} lists obfuscation as not allowed. Manifest V3 also does not allow loading remotely hosted code, so everything the extension runs must be in the ZIP.</p>

        <h2 id="upload">Upload it</h2>
        <p>In the dashboard, click <strong>Add new item</strong>, choose your ZIP file and upload it. The dashboard then opens the item with several tabs to fill in. Package, Store listing, Privacy, Distribution and Test instructions.</p>

        <h2 id="listing">Write the store listing</h2>
        <p>The listing is what people see before they install. Write the description for a person who has never heard of your extension. Say what it does in the first sentence, then list the main features.</p>
        <p>Then add the images. These are the sizes from Google's guidelines.</p>
        <div class="table-wrap">
          <table>
            <thead><tr><th>Image</th><th>Size</th><th>Required</th></tr></thead>
            <tbody>
              <tr><td>Store icon</td><td>128 × 128 PNG</td><td>Yes</td></tr>
              <tr><td>Screenshots</td><td>1280 × 800 or 640 × 400, up to 5</td><td>At least 1</td></tr>
              <tr><td>Small promo tile</td><td>440 × 280</td><td>No</td></tr>
              <tr><td>Marquee promo tile</td><td>1400 × 560</td><td>No, but needed to be featured in the marquee</td></tr>
            </tbody>
          </table>
        </div>
        <p>Use all five screenshots if you can. Show the extension doing real work, with a short caption on each, rather than empty screens.</p>

        <h2 id="privacy">Fill in the privacy tab</h2>
        <p>This tab causes many delays, so take your time. The {a('https://developer.chrome.com/docs/webstore/cws-dashboard-privacy', 'privacy fields documentation')} describes each part.</p>
        <ul>
          <li>A single purpose description. One narrow purpose that is easy to understand.</li>
          <li>A justification for each permission in your manifest, written in plain words.</li>
          <li>A declaration about remote code.</li>
          <li>The types of user data you collect, and a confirmation that you follow the limited use policy.</li>
          <li>A link to your privacy policy, which must match what you declared.</li>
        </ul>
        <p>If a permission is hard to justify, it is often a sign you do not need it. Remove it, or make it optional.</p>

        <h2 id="review">Submit for review</h2>
        <p>Add test instructions if the reviewer needs an account or special steps, then click <strong>Submit for review</strong>.</p>
        <p>Google's documentation says most reviews finish within a few days but can take up to a few weeks. Reviews tend to take longer for new developers, new extensions, extensions that ask for broad host access like all websites, sensitive permissions such as tabs or downloads, and large or complex code. If an item stays pending for more than three weeks, Google suggests contacting developer support.</p>

        <h2 id="after">After the review</h2>
        <p>Once the item is approved, you have up to 30 days to publish it if you chose to publish it yourself instead of automatically.</p>
        <p>If it is rejected, Google sends an email that names the policy you broke. Fix that point, upload a new version and submit again. If you think the decision is wrong, the dashboard has an appeal option.</p>
        <p>Every update goes through review again, so keep the same care with permissions in later versions.</p>

        <h2 id="faq">Common questions</h2>
        <h3>Do I need a privacy policy if I collect no data?</h3>
        <p>You still fill in the privacy fields and declare that you collect nothing. A short privacy policy page that says so is the simplest way to stay clear.</p>
        <h3>Can I publish without screenshots?</h3>
        <p>No. At least one screenshot is required.</p>
        <p>Still building the extension? Start with <a href="../how-to-build-a-chrome-extension/">how to build a Chrome extension from A to Z</a>.</p>'''))

# ---------------------------------------------------------------- 6. MP4 in the browser
POSTS.append(dict(**WEB, **CTA_LMS,
    slug='record-web-animation-mp4-webcodecs',
    title='How to record a web animation as an MP4 in the browser | Youness Boualam',
    h1='How to record a web animation as an MP4 in the browser',
    crumb='Web animation to MP4',
    desc='Record a canvas or HTML animation as an MP4 file in the browser with WebCodecs and Mediabunny, frame by frame, with no server. Includes working code.',
    dek='Browsers can now encode video on their own. With a canvas and a small library, you can turn any animation into an MP4 file that downloads straight from the page.',
    og='assets/img/og-letmesay.jpg',
    sources=[('MDN, WebCodecs API', 'https://developer.mozilla.org/en-US/docs/Web/API/WebCodecs_API'),
             ('MDN, VideoEncoder.isConfigSupported()', 'https://developer.mozilla.org/en-US/docs/Web/API/VideoEncoder/isConfigSupported_static'),
             ('Mediabunny, Writing media files', 'https://mediabunny.dev/guide/writing-media-files'),
             ('Mediabunny, Media sources', 'https://mediabunny.dev/guide/media-sources'),
             ('html-to-image on GitHub', 'https://github.com/bubkoo/html-to-image')],
    body=f'''        <p>Exporting a video used to mean sending frames to a server running ffmpeg. Today the browser can encode video itself through the {a('https://developer.mozilla.org/en-US/docs/Web/API/WebCodecs_API', 'WebCodecs API')}, and a library like Mediabunny packs the result into an MP4 file.</p>
        <p>This guide shows the full flow with code you can paste into a page. I use the same approach for the video downloads in <a href="https://letmesay.online/" {EXT}>Let me say</a>.</p>
{takeaways('Draw each frame on a canvas, then hand the canvas to the encoder.', 'Control the time yourself instead of recording in real time.', 'WebCodecs encodes the frames, and Mediabunny writes the MP4 container.', 'Check what the browser can encode before you start.', 'Estimate the file size from bitrate times duration.')}

        <h2 id="how">How it works</h2>
        <p>WebCodecs turns raw frames into compressed video, but it does not create a playable file. That second step is called muxing, and it is what {a('https://mediabunny.dev/guide/writing-media-files', 'Mediabunny')} does. You give it frames and timestamps, and it gives you back an MP4.</p>
        <p>The frames come from a canvas. If your animation is already drawn on a canvas, you are almost done. If it is made of HTML and CSS, you first need to draw it onto a canvas, which is covered further down.</p>

        <h2 id="frame-by-frame">Record frame by frame</h2>
        <p>The tempting approach is to play the animation and capture it as it runs. It breaks on slow devices. If drawing one frame takes longer than the gap between frames, frames get skipped and the video stutters.</p>
        <p>The reliable approach is to step through time yourself. Set the animation to frame 0, draw it, encode it. Then frame 1, and so on. The video comes out the same on a slow phone and a fast laptop. It just takes longer on the phone.</p>

        <h2 id="code">The code</h2>
        <p>Install Mediabunny with <code>npm install mediabunny</code>. This example draws a moving circle on a canvas and saves three seconds of it as an MP4.</p>
        <pre><code>import {{ Output, Mp4OutputFormat, BufferTarget, CanvasSource, Quality }} from 'mediabunny';

const canvas = document.createElement('canvas');
canvas.width = 720;
canvas.height = 1280;
const ctx = canvas.getContext('2d');

// Draw the animation at a given time, in seconds.
function draw(t) {{
  ctx.fillStyle = '#371777';
  ctx.fillRect(0, 0, canvas.width, canvas.height);
  ctx.fillStyle = '#ffffff';
  ctx.beginPath();
  ctx.arc(360, 200 + t * 300, 80, 0, Math.PI * 2);
  ctx.fill();
}}

export async function recordMp4() {{
  const fps = 30;
  const seconds = 3;

  const output = new Output({{
    format: new Mp4OutputFormat(),
    target: new BufferTarget(),
  }});
  const source = new CanvasSource(canvas, {{
    codec: 'avc',
    quality: new Quality({{ bitrate: 2e6 }}), // 2 Mbps
  }});
  output.addVideoTrack(source, {{ frameRate: fps }});
  await output.start();

  for (let i = 0; i &lt; fps * seconds; i++) {{
    draw(i / fps);                       // set the frame
    await source.add(i / fps, 1 / fps);  // timestamp, duration
  }}

  await output.finalize();
  return new Blob([output.target.buffer], {{ type: 'video/mp4' }});
}}</code></pre>
        <p>To let the user download it, create a link from the blob.</p>
        <pre><code>const blob = await recordMp4();
const link = document.createElement('a');
link.href = URL.createObjectURL(blob);
link.download = 'animation.mp4';
link.click();</code></pre>

        <h2 id="support">Check what the browser supports</h2>
        <p>Not every browser can encode every codec. Before recording, ask the browser with {a('https://developer.mozilla.org/en-US/docs/Web/API/VideoEncoder/isConfigSupported_static', 'VideoEncoder.isConfigSupported()')}.</p>
        <pre><code>const {{ supported }} = await VideoEncoder.isConfigSupported({{
  codec: 'avc1.42001f',
  width: 720,
  height: 1280,
  bitrate: 2_000_000,
}});</code></pre>
        <p>If H.264 is not supported, you can try another codec, or fall back to a WebAssembly encoder. Audio has the same problem. When I built this for Let me say, Firefox and Chrome on Linux had no built-in AAC audio encoder, so a WebAssembly encoder is loaded only in that case.</p>

        <h2 id="html">Recording HTML instead of a canvas</h2>
        <p>If your animation is made of HTML elements, draw each frame onto the canvas first. The {a('https://github.com/bubkoo/html-to-image', 'html-to-image')} library can turn an element into an SVG image, which you then draw on the canvas with <code>drawImage</code>.</p>
        <p>CSS animations and libraries like GSAP keep their own clock. To step through frames, pause them and set their time by hand for each frame. I explained the GSAP part in detail in <a href="../export-mp4-video-in-the-browser/">how I export MP4 videos in the browser for Let me say</a>.</p>

        <h2 id="size">Estimate the file size</h2>
        <p>The video size is roughly the bitrate multiplied by the duration. At 2 megabits per second, 10 seconds of video is about 20 megabits, or 2.5 megabytes. Audio adds its own bitrate on top.</p>
        <p>If you upload the result to a server with a size limit, lower the bitrate for longer videos so they stay under it.</p>

        <h2 id="faq">Common questions</h2>
        <h3>Can I do this in a Web Worker?</h3>
        <p>Yes. MDN notes that WebCodecs is available in dedicated workers, which keeps the page responsive while encoding. You would draw on an OffscreenCanvas there.</p>
        <h3>Why not use MediaRecorder?</h3>
        <p>MediaRecorder records in real time, so it has the stuttering problem on slow devices, and the formats it outputs vary between browsers. Frame by frame encoding gives you full control.</p>'''))

# ---------------------------------------------------------------- 7. GitHub Pages portfolio
POSTS.append(dict(**WEB, **CTA_WORK,
    slug='github-pages-portfolio-tailwind',
    title='How to put a static portfolio on GitHub Pages, with Tailwind and SEO | Youness Boualam',
    h1='How to put a static portfolio on GitHub Pages',
    crumb='Portfolio on GitHub Pages',
    desc='Publish a static HTML portfolio on GitHub Pages for free. Repository name, Tailwind CSS build, .nojekyll, SEO tags, sitemap and Google Search Console verification.',
    dek='GitHub Pages hosts a static site for free at username.github.io. This is how I set up this portfolio, from an empty folder to a page Google can find.',
    og='assets/img/og.png',
    sources=[('GitHub Docs, Creating a GitHub Pages site', 'https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site'),
             ('GitHub Docs, About GitHub Pages', 'https://docs.github.com/en/pages/getting-started-with-github-pages/about-github-pages'),
             ('Tailwind CSS, Tailwind CLI installation', 'https://tailwindcss.com/docs/installation/tailwind-cli'),
             ('Google Search Console Help, Verify your site ownership', 'https://support.google.com/webmasters/answer/9008080'),
             ('Google Search Central, Build and submit a sitemap', 'https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap')],
    body=f'''        <p>A portfolio does not need a server. Plain HTML and CSS on GitHub Pages is free, fast and easy to update with a push. This site you are reading runs exactly that way.</p>
{takeaways('Name the repository username.github.io to get a site at that address.', 'Put index.html at the root and add an empty .nojekyll file.', 'Build Tailwind with its CLI and commit the generated CSS.', 'Add a title, description, canonical URL, robots.txt and sitemap.xml.', 'Verify the site in Search Console with a URL prefix property and the HTML tag method.')}

        <h2 id="repo">Create the repository</h2>
        <p>On GitHub, create a new repository named <code>username.github.io</code>, with your own username. The {a('https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site', 'GitHub documentation')} says the name must be lowercase, even if your username has capitals. On a free account, the repository must be public.</p>
        <p>A repository with that name becomes your user site, at <code>https://username.github.io/</code>. Any other repository can become a project site at <code>username.github.io/repository-name</code>.</p>

        <h2 id="files">Add the files</h2>
        <p>GitHub Pages looks for an <code>index.html</code> file at the top of the publishing folder. Put your page there, with images and CSS in subfolders.</p>
        <p>By default, GitHub Pages builds sites with Jekyll. For a plain HTML site you do not need it, and it can hide folders whose names start with an underscore. Add an empty file named <code>.nojekyll</code> at the root to turn it off.</p>
        <pre><code>username.github.io/
  index.html
  .nojekyll
  favicon.svg
  robots.txt
  sitemap.xml
  assets/
    css/style.css
    img/</code></pre>

        <h2 id="tailwind">Build Tailwind with the CLI</h2>
        <p>The Tailwind CDN script is handy for testing but not for a live site. Use the {a('https://tailwindcss.com/docs/installation/tailwind-cli', 'Tailwind CLI')} instead, which writes a small CSS file with only the classes you use.</p>
        <pre><code>npm install tailwindcss @tailwindcss/cli</code></pre>
        <p>Create <code>src/input.css</code> with one line.</p>
        <pre><code>@import "tailwindcss";</code></pre>
        <p>Then build the CSS. Run it again every time you change the HTML, or use <code>--watch</code> while you work.</p>
        <pre><code>npx @tailwindcss/cli -i ./src/input.css -o ./assets/css/style.css --minify</code></pre>
        <p>Commit the generated <code>style.css</code>. GitHub Pages serves files as they are and does not run your build. Add <code>node_modules/</code> to <code>.gitignore</code>.</p>

        <h2 id="publish">Push and publish</h2>
        <p>Push to the <code>main</code> branch. In the repository, open <strong>Settings</strong>, then <strong>Pages</strong>, and choose <strong>Deploy from a branch</strong> with <code>main</code> and the root folder. GitHub's documentation says changes can take up to 10 minutes to appear. For me it is usually under a minute.</p>

        <h2 id="seo">Add the SEO basics</h2>
        <p>Search engines need a few things to understand the page. Add them in the <code>head</code> of every page.</p>
        <pre><code>&lt;title&gt;Your Name | Web developer&lt;/title&gt;
&lt;meta name="description" content="One clear sentence about you and your work."&gt;
&lt;link rel="canonical" href="https://username.github.io/"&gt;
&lt;meta property="og:image" content="https://username.github.io/og.png"&gt;</code></pre>
        <p>Add a <code>robots.txt</code> that allows crawling and points to your sitemap, and a <code>sitemap.xml</code> that lists your pages. Google's {a('https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap', 'sitemap guide')} shows the format.</p>
        <pre><code>User-agent: *
Allow: /

Sitemap: https://username.github.io/sitemap.xml</code></pre>
        <p>If your portfolio links to your own projects, write normal links with descriptive text. Do not add <code>rel="nofollow"</code> to them, so they pass value to the sites they point to.</p>

        <h2 id="search-console">Verify it in Search Console</h2>
        <p>You do not control the DNS of <code>github.io</code>, so you cannot add a Domain property. Add a URL prefix property with your full address instead. The {a('https://support.google.com/webmasters/answer/9008080', 'Search Console help page')} lists the methods that work for URL prefix properties, and the HTML tag is the simplest for a static site.</p>
        <p>Copy the meta tag Google gives you into the <code>head</code> of <code>index.html</code>, push, wait until it is live, then click <strong>Verify</strong>. After that, open <strong>Sitemaps</strong> and submit <code>sitemap.xml</code>.</p>
        <p>Do not worry if the sitemap first shows "Couldn't fetch". Mine did for a while after I submitted it, even though the file was valid. Use URL Inspection and <strong>Request indexing</strong> on your home page in the meantime.</p>

        <h2 id="speed">Keep it fast</h2>
        <p>A static page is fast by default, but a few things still slow it down. On this site, mobile PageSpeed went from 85 to 91 after these changes.</p>
        <ul>
          <li>Load Google Fonts without blocking the first paint.</li>
          <li>Show the main heading right away, without a fade in animation on mobile.</li>
          <li>Load heavy scripts, videos and images below the fold only when needed.</li>
        </ul>

        <h2 id="faq">Common questions</h2>
        <h3>Can I use a custom domain?</h3>
        <p>Yes. GitHub Pages supports custom domains, configured in the same Pages settings. You then also control DNS, so you can add a Domain property in Search Console.</p>
        <h3>Can I run PHP or a database on GitHub Pages?</h3>
        <p>No. GitHub's documentation states that Pages does not support server side languages. It serves static files only.</p>'''))
