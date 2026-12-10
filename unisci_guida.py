# Unisce le parti della guida (C:\tmp\claude-explorer\guida\parte_*.md) in pages/guida.md,
# raccogliendo le parole chiave in un unico glossario in fondo.
import os, re, glob
D = os.path.dirname(os.path.abspath(__file__))
G = r"C:\tmp\claude-explorer\guida"
parts = ["parte_1-2.md", "parte_3-4.md", "parte_5-6.md", "parte_7-8.md"]
body, gloss = [], {}
for p in parts:
    t = open(os.path.join(G, p), encoding="utf-8").read()
    m = re.search(r"^### Parole chiave.*?$(.*?)(?=^## |\Z)", t, flags=re.M | re.S)
    if m:
        for ln in m.group(1).splitlines():
            g = re.match(r"^\s*(?:[-*]\s+)?\*\*(.+?)\*\*\s*[:：]?\s*(.*)$", ln)
            if g and g.group(2).strip():
                k = g.group(1).strip().rstrip(":")
                gloss.setdefault(k.lower(), (k, g.group(2).strip().lstrip(":").strip()))
        t = t[:m.start()] + t[m.end():]
    body.append(t.strip())
out = "\n\n".join(body)
out += "\n\n## Parole chiave\n\n### Dalla A alla Z\n\n" + "\n".join(f"- **{k}**: {v}" for _, (k, v) in sorted(gloss.items(), key=lambda x: x[0].lstrip("«\"'"))) + "\n"
open(os.path.join(D, "guida.md"), "w", encoding="utf-8").write(out)
print("voci glossario", len(gloss))
