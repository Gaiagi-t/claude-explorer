# Costruisce pages/index.html (GitHub Pages) inserendo regole.md nel template.
import os
D = os.path.dirname(os.path.abspath(__file__))
r = open(os.path.join(D, '..', 'regole.md'), encoding='utf-8').read()
assert '</script' not in r.lower()
t = open(os.path.join(D, 'template.html'), encoding='utf-8').read().replace('{{REGOLE}}', r)
open(os.path.join(D, 'index.html'), 'w', encoding='utf-8').write(t)
print(len(t))
