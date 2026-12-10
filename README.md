# Claude Explorer

Lo strumento del corso **Mastering Claude** (Fondazione IFAB, novembre-dicembre 2026).
Si descrive un lavoro, si risponde a qualche domanda (con un'opzione o con parole proprie) e la pagina indica la strada più semplice per farlo con Claude, i passi e un prompt da cui partire. «Chiedi più approfonditamente a Claude» apre claude.ai con il riassunto delle risposte già scritto.

- Online: https://gaiagi-t.github.io/claude-explorer/
- Mappa di Claude (mappa concettuale degli argomenti del corso, poi l'interfaccia esplorabile con casi d'uso e prompt): https://gaiagi-t.github.io/claude-explorer/mappa.html

## Come si aggiorna
- Regole: `regole.md` → `python build.py` (crea `index.html` da `template.html`).
- Mappa: schede e scenari in JSON (`C:	mp\claude-explorer\mappa\`), rami della mappa concettuale in `build_mappa.py` → `python build_mappa.py` (crea `mappa.html` da `mappa_template.html`).

Nessun dato viene salvato: la pagina gira tutta nel browser.
