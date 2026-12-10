# Claude Explorer

Lo strumento del corso **Mastering Claude** (Fondazione IFAB, novembre-dicembre 2026).
Si descrive un lavoro, si risponde a qualche domanda (con un'opzione o con parole proprie) e la pagina indica la strada più semplice per farlo con Claude, i passi e un prompt da cui partire. «Chiedi più approfonditamente a Claude» apre claude.ai con il riassunto delle risposte già scritto.

- Online: https://gaiagi-t.github.io/consulente-claude/
- Guida al percorso (funzionalità degli otto incontri, prompt, glossario): https://gaiagi-t.github.io/consulente-claude/guida.html

## Come si aggiorna
- Regole: `regole.md` → `python build.py` (crea `index.html` da `template.html`).
- Guida: parti in markdown → `python unisci_guida.py` (crea `guida.md`) → `python build_guida.py` (crea `guida.html` da `guida_template.html`).

Nessun dato viene salvato: la pagina gira tutta nel browser.
