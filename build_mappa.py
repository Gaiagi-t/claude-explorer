# Costruisce pages/mappa.html: schema interattivo dell'interfaccia di Claude.
# Dati: C:\tmp\claude-explorer\mappa\schede_finestra.json, schede_oltre.json, scenari.json
import os, re, json
D = os.path.dirname(os.path.abspath(__file__))
M = r"C:\tmp\claude-explorer\mappa"
schede = json.load(open(os.path.join(M, "schede_finestra.json"), encoding="utf-8")) + \
         json.load(open(os.path.join(M, "schede_oltre.json"), encoding="utf-8"))
scenari = json.load(open(os.path.join(M, "scenari.json"), encoding="utf-8"))
ids = {s["id"] for s in schede}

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

# mappa concettuale: rami e voci (id delle schede; etichetta breve facoltativa)
rami = [
    {"titolo": "Dove si usa", "domanda": "Da quale porta entro?", "colore": "#2563eb",
     "regola": "Stesso modello ovunque: cambia cosa vede e cosa può toccare.",
     "voci": [{"id": "nuova-chat", "etichetta": "claude.ai (web)"}, {"id": "app-desktop", "etichetta": "App desktop"}, {"id": "mobile", "etichetta": "Telefono"},
              {"id": "chrome", "etichetta": "Chrome"}, {"id": "excel", "etichetta": "Excel"}, {"id": "powerpoint", "etichetta": "PowerPoint"}]},
    {"titolo": "Cosa fa in chat", "domanda": "Che cosa posso chiedere subito?", "colore": "#d97757",
     "regola": "Il punto di partenza per quasi tutto.",
     "voci": [{"id": "casella", "etichetta": "Scrivere bene la richiesta"}, {"id": "allegati", "etichetta": "File e immagini"}, {"id": "ricerca-web"}, {"id": "research", "etichetta": "Ricerca approfondita"},
              {"id": "visual", "etichetta": "Grafici in chat"}, {"id": "artefatto", "etichetta": "Artefatti"}, {"id": "memoria"}, {"id": "ricerca-chat-passate", "etichetta": "Chat passate"}]},
    {"titolo": "Organizzare il lavoro", "domanda": "Come non ripartire ogni volta da zero?", "colore": "#16a34a",
     "regola": "Quando un lavoro torna, dategli una casa.",
     "voci": [{"id": "istruzioni-personali", "etichetta": "Istruzioni personali"}, {"id": "progetti"}, {"id": "progetti-beta", "etichetta": "Progetti con coordinatore"},
              {"id": "pianificate", "etichetta": "Attività pianificate"}, {"id": "cowork"}, {"id": "pianificate-locali", "etichetta": "Pianificate sul PC"}]},
    {"titolo": "Estensioni", "domanda": "Come lo collego ai miei strumenti?", "colore": "#7c3aed",
     "regola": "Connettori = dati e strumenti; skill = procedure; plugin = pacchetti di entrambi.",
     "voci": [{"id": "connettori", "etichetta": "Connettori"}, {"id": "skill-impostazioni", "etichetta": "Skill"}, {"id": "plugin"}, {"id": "mcp", "etichetta": "MCP"}]},
    {"titolo": "Regolare", "domanda": "Come lo adatto al compito?", "colore": "#0891b2",
     "regola": "Più capacità costa più limite: si sale solo se serve.",
     "voci": [{"id": "modello", "etichetta": "Modello"}, {"id": "impegno"}, {"id": "auto-manuale", "etichetta": "Auto o Manuale"}, {"id": "incognito", "etichetta": "Incognito"}, {"id": "privacy"}, {"id": "piano", "etichetta": "Piani e limiti"}]},
    {"titolo": "Costruire, in sicurezza", "domanda": "Quando faccio lavorare Claude da solo?", "colore": "#b91c1c",
     "regola": "Più autonomia, più controlli: permessi chiari e attenzione alle istruzioni nascoste.",
     "voci": [{"id": "claude-code-web", "etichetta": "Claude Code"}, {"id": "agente", "etichetta": "Com'è fatto un agente"}, {"id": "subagenti"},
              {"id": "permessi", "etichetta": "Permessi"}, {"id": "prompt-injection", "etichetta": "Prompt injection"}, {"id": "uso-responsabile", "etichetta": "Uso responsabile"}]},
]
rami_rotti = [v["id"] for r in rami for v in r["voci"] if v["id"] not in ids]
print("rami con id sconosciuti:", rami_rotti)
assert not rami_rotti

tpl = open(os.path.join(D, "mappa_template.html"), encoding="utf-8").read()
nello_schema = set(re.findall(r'data-id="([a-z0-9-]+)"', tpl))
nelle_viste = nello_schema | {v["id"] for g in impostazioni for v in g["voci"]} | {v for g in oltre for v in g["voci"]}
manca_scheda = sorted((nelle_viste) - ids)
fuori = sorted(ids - nelle_viste)
scen_rotti = [c["strada"] for c in scenari if c["strada"] not in ids] + [c["alternativa"]["usa"] for c in scenari if c.get("alternativa") and c["alternativa"]["usa"] not in ids]
inv_rotti = sorted({v["usa"] for s in schede for v in s.get("invece", []) if v["usa"] not in ids})
print("schede", len(schede), "scenari", len(scenari))
print("punti senza scheda:", manca_scheda)
print("schede non raggiungibili dallo schema:", fuori)
print("scenari con id sconosciuti:", scen_rotti)
print("«invece» con id sconosciuti:", inv_rotti)
# filtra i riferimenti rotti per non mostrare link morti
for s in schede:
    s.pop("guida", None)
impostazioni = [{"titolo": g["titolo"], "voci": [v for v in g["voci"] if v["id"] in ids]} for g in impostazioni]
impostazioni = [g for g in impostazioni if g["voci"]]
oltre = [{**g, "voci": [v for v in g["voci"] if v in ids]} for g in oltre]
dati = {"schede": schede, "scenari": [c for c in scenari if c["strada"] in ids], "impostazioni": impostazioni, "oltre": oltre, "rami": rami}
js = json.dumps(dati, ensure_ascii=False).replace("</", "<\\/")
open(os.path.join(D, "mappa.html"), "w", encoding="utf-8").write(tpl.replace("{{DATI}}", js))
print("ok", len(js))
