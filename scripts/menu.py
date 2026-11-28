def header(base, current, home_anchor):
    """base: '' on home, '../' on sub pages. current: 'home' | 'letmesay' | 'winaruz'."""
    if current in ('letmesay', 'winaruz'):
        current = 'projects'
    on_home = current == 'home'
    home = '#home' if on_home else (base or './')
    items = [('home', 'Home', home),
             ('projects', 'Projects', '#projects' if on_home else base + '#projects'),
             ('blog', 'Blog', base + 'blog/'),
             ('contact', 'Contact', '#contact' if on_home else base + '#contact')]
    def link(k, label, href, cls):
        cur = ' aria-current="page"' if k == current else ''
        return f'<a href="{href}" class="{cls}"{cur}>{label}</a>'
    desk = '\n'.join('        <li>' + link(k, l, h, 'rounded-full px-3 py-1.5 text-sm font-medium text-[var(--grey)] transition hover:text-black aria-[current=page]:bg-black/5 aria-[current=page]:text-black') + '</li>' for k, l, h in items)
    mob = '\n'.join('            <li>' + link(k, l, h, 'block rounded-xl px-4 py-3 text-base font-semibold hover:bg-black/5 aria-[current=page]:bg-black/5') + '</li>' for k, l, h in items)
    contact = '#contact' if on_home else base + '#contact'
    return f'''  <header class="fixed inset-x-0 top-0 z-40 px-4 pt-4 sm:px-6">
    <div class="relative mx-auto flex max-w-6xl items-center justify-between rounded-full border border-black/10 bg-white py-2 pr-2 pl-5 shadow-sm">
      <a href="{home}" class="f-display text-lg font-bold tracking-tight">Youness Boualam</a>
      <nav aria-label="Main" class="hidden md:block">
        <ul class="flex items-center gap-1">
{desk}
        </ul>
      </nav>
      <div class="flex items-center gap-2">
        <a href="{contact}" class="rounded-full bg-[var(--brand)] px-4 py-2 text-sm font-semibold text-white transition hover:brightness-125">Let's talk</a>
        <details class="group md:hidden">
          <summary class="flex h-9 w-9 cursor-pointer list-none items-center justify-center rounded-full border border-black/15 [&::-webkit-details-marker]:hidden" aria-label="Menu">
            <svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M2 4.5h12M2 8h12M2 11.5h12" class="group-open:hidden"/><path d="M3.5 3.5l9 9M12.5 3.5l-9 9" class="hidden group-open:block"/></svg>
          </summary>
          <nav aria-label="Main" class="absolute inset-x-0 top-[calc(100%+8px)] rounded-2xl border border-black/10 bg-white p-2 shadow-lg">
            <ul>
{mob}
            </ul>
          </nav>
        </details>
      </div>
    </div>
  </header>'''
