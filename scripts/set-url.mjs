// Usage: npm run set-url -- https://yourname.github.io/
// Replaces the site URL placeholder (or the previous URL) in every SEO file.
import { readFileSync, writeFileSync, existsSync } from 'node:fs';

let url = process.argv[2];
if (!url || !/^https:\/\/[^/]+(\/.*)?$/.test(url)) {
  console.error('Give the full site URL, e.g. npm run set-url -- https://yourname.github.io/');
  process.exit(1);
}
if (!url.endsWith('/')) url += '/';

const cfg = 'scripts/site-url.txt';
const current = existsSync(cfg) ? readFileSync(cfg, 'utf8').trim() : 'https://USERNAME.github.io/';
for (const f of ['index.html', 'robots.txt', 'sitemap.xml']) {
  const src = readFileSync(f, 'utf8');
  writeFileSync(f, src.split(current).join(url));
  console.log(`${f}: ${current} -> ${url}`);
}
writeFileSync(cfg, url + '\n');
