# Costruisce pages/guida.html dalla guida in markdown (guida.md nella stessa cartella).
# Markdown supportato: ## incontro, ### sezione, #### sottotitolo, paragrafi, elenchi - e 1.,
# blocchi ``` , **grassetto**, *corsivo*, `codice`, [testo](url).
import os, re, html
D = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(D, 'guida.md'), encoding='utf-8').read()

def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'`([^`]+)`', r'<code>\1</code>', t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<em>\1</em>', t)
    t = re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', r'<a href="\2" target="_blank" rel="noopener">\1</a>', t)
    return t

def slug(t, seen):
    s = re.sub(r'[^a-z0-9]+', '-', t.lower().translate(str.maketrans('àèéìòùç', 'aeeiouc'))).strip('-')[:60] or 'sez'
    base, n = s, 2
    while s in seen:
        s = f'{base}-{n}'; n += 1
    seen.add(s); return s

out, toc, seen = [], [], set()
lines = src.splitlines()
i, para, lst, lsttype = 0, [], [], None
open_sec = False

def flush():
    global para, lst, lsttype
    if para:
        out.append('<p>' + inline(' '.join(para)) + '</p>'); para = []
    if lst:
        out.append(f'<{lsttype}>' + ''.join('<li>' + inline(x) + '</li>' for x in lst) + f'</{lsttype}>'); lst = []; lsttype = None

while i < len(lines):
    ln = lines[i]
    if ln.startswith('```'):
        flush(); buf = []; i += 1
        while i < len(lines) and not lines[i].startswith('```'):
            buf.append(lines[i]); i += 1
        txt = '\n'.join(buf)
        out.append('<div class="pr"><pre>' + html.escape(txt, quote=False) + '</pre><button type="button" class="cp">Copia</button></div>')
        i += 1; continue
    m = re.match(r'^(#{1,4})\s+(.*)$', ln)
    if m:
        flush(); lvl, t = len(m.group(1)), m.group(2).strip()
        if lvl == 1:
            i += 1; continue
        if lvl in (2, 3):
            if open_sec: out.append('</section>')
            sid = slug(t, seen)
            out.append(f'<section class="l{lvl}" id="{sid}">'); open_sec = True
            toc.append((lvl, t, sid))
            out.append(f'<h{lvl}>' + inline(t) + f'</h{lvl}>')
        else:
            out.append('<h4>' + inline(t) + '</h4>')
        i += 1; continue
    m = re.match(r'^\s*(?:[-*]|(\d+)\.)\s+(.*)$', ln)
    if m:
        if para: flush()
        typ = 'ol' if m.group(1) else 'ul'
        if lsttype and lsttype != typ: flush()
        lsttype = typ; lst.append(m.group(2)); i += 1; continue
    if not ln.strip():
        flush(); i += 1; continue
    if lst and ln.startswith('  '):
        lst[-1] += ' ' + ln.strip(); i += 1; continue
    if lst: flush()
    para.append(ln.strip()); i += 1
flush()
if open_sec: out.append('</section>')

nav = []
for lvl, t, sid in toc:
    nav.append(f'<a class="t{lvl}" href="#{sid}">' + inline(t) + '</a>')

tpl = open(os.path.join(D, 'guida_template.html'), encoding='utf-8').read()
page = tpl.replace('{{TOC}}', '\n'.join(nav)).replace('{{BODY}}', '\n'.join(out))
open(os.path.join(D, 'guida.html'), 'w', encoding='utf-8').write(page)
print(len(page), 'sezioni', len(toc))
