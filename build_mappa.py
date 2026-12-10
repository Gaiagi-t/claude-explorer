# Costruisce pages/mappa.html: schema interattivo dell'interfaccia di Claude.
# Dati: C:\tmp\claude-explorer\mappa\schede_finestra.json, schede_oltre.json, scenari.json
import os, re, json
D = os.path.dirname(os.path.abspath(__file__))
M = r"C:\tmp\claude-explorer\mappa"
schede = json.load(open(os.path.join(M, "schede_finestra.json"), encoding="utf-8")) + \
         json.load(open(os.path.join(M, "schede_oltre.json"), encoding="utf-8"))
scenari = json.load(open(os.path.join(M, "scenari.json"), encoding="utf-8"))
ids = {s["id"] for s in schede}

# ancore della guida, con lo stesso slug di build_guida.py
seen, ancore = set(), {}
def slug(t):
    s = re.sub(r'[^a-z0-9]+', '-', t.lower().translate(str.maketrans('àèéìòùç', 'aeeiouc'))).strip('-')[:60] or 'sez'
    b, n = s, 2
    while s in seen:
        s = f'{b}-{n}'; n += 1
    seen.add(s); return s
for ln in open(os.path.join(D, "guida.md"), encoding="utf-8"):
    m = re.match(r'^(##|###)\s+(.*)$', ln.rstrip())
    if m: ancore[slug(m.group(2))] = m.group(2)

impostazioni = [
    {"titolo": "Generali", "voci": [{"id": "istruzioni-personali", "tg": None}]},
    {"titolo": "Privacy", "voci": [{"id": "privacy", "etichetta": "Aiuta a migliorare Claude", "tg": False}, {"id": "incognito", "tg": None}, {"id": "pollice", "tg": None}]},
    {"titolo": "Funzionalità", "voci": [{"id": "memoria", "tg": True}, {"id": "ricerca-chat-passate", "tg": True}, {"id": "visual", "tg": True}, {"id": "artefatti", "tg": True}]},
    {"titolo": "Utilizzo", "voci": [{"id": "utilizzo", "tg": None}]},
    {"titolo": "Piano e organizzazione", "voci": [{"id": "piano", "tg": None}, {"id": "organizzazione", "tg": None}]},
    {"titolo": "Plugin (barra laterale)", "voci": [{"id": "connettori", "tg": None}, {"id": "skill-impostazioni", "tg": None}, {"id": "mcp", "tg": None}, {"id": "plugin", "tg": None}]},
]
oltre = [
    {"titolo": "App desktop", "mini": "Chat · Cowork · Code", "voci": ["app-desktop", "cowork", "pianificate-locali", "code-desktop"]},
    {"titolo": "Claude Code", "voci": ["claude-code-web", "vscode-terminale", "permessi"]},
    {"titolo": "Nel browser", "mini": "Chrome · pannello laterale", "voci": ["chrome"]},
    {"titolo": "In Office", "mini": "Excel / PowerPoint · componente aggiuntivo", "voci": ["excel", "powerpoint"]},
    {"titolo": "Ovunque", "voci": ["mobile", "connettori", "plugin", "mcp"]},
    {"titolo": "Costruire agenti", "voci": ["agente", "subagenti", "progetti-beta"]},
    {"titolo": "Sicurezza e uso responsabile", "voci": ["prompt-injection", "permessi", "uso-responsabile", "privacy"]},
    {"titolo": "Il corso", "voci": ["claude-explorer"]},
]

tpl = open(os.path.join(D, "mappa_template.html"), encoding="utf-8").read()
nello_schema = set(re.findall(r'data-id="([a-z0-9-]+)"', tpl))
nelle_viste = nello_schema | {v["id"] for g in impostazioni for v in g["voci"]} | {v for g in oltre for v in g["voci"]}
manca_scheda = sorted((nelle_viste) - ids)
fuori = sorted(ids - nelle_viste)
scen_rotti = [c["strada"] for c in scenari if c["strada"] not in ids] + [c["alternativa"]["usa"] for c in scenari if c.get("alternativa") and c["alternativa"]["usa"] not in ids]
inv_rotti = sorted({v["usa"] for s in schede for v in s.get("invece", []) if v["usa"] not in ids})
anc_rotte = sorted({a for s in schede for a in s.get("guida", []) if a not in ancore})
print("schede", len(schede), "scenari", len(scenari))
print("punti senza scheda:", manca_scheda)
print("schede non raggiungibili dallo schema:", fuori)
print("scenari con id sconosciuti:", scen_rotti)
print("«invece» con id sconosciuti:", inv_rotti)
print("ancore guida sconosciute:", anc_rotte)
# filtra i riferimenti rotti per non mostrare link morti
for s in schede:
    s["guida"] = [a for a in s.get("guida", []) if a in ancore]
impostazioni = [{"titolo": g["titolo"], "voci": [v for v in g["voci"] if v["id"] in ids]} for g in impostazioni]
impostazioni = [g for g in impostazioni if g["voci"]]
oltre = [{**g, "voci": [v for v in g["voci"] if v in ids]} for g in oltre]
dati = {"schede": schede, "scenari": [c for c in scenari if c["strada"] in ids], "impostazioni": impostazioni, "oltre": oltre,
        "ancore": {k: v for k, v in ancore.items()}}
js = json.dumps(dati, ensure_ascii=False).replace("</", "<\\/")
open(os.path.join(D, "mappa.html"), "w", encoding="utf-8").write(tpl.replace("{{DATI}}", js))
print("ok", len(js))
