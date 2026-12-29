# analysis

Spazio di lavoro per verificare a mano le analisi di BergaWords. Script e notebook di questa cartella
leggono i dati del progetto; il sito e la pipeline funzionano senza di lei.

## Partire

Dalla radice del repository:

```bash
pip install -r pipeline/requirements.txt
```

```bash
python3 analysis/dati.py
```

Il secondo comando ricalcola dall'Excel le quote provinciali delle 29 parole e le confronta con quelle
pubblicate sul sito.

In uno script o notebook dentro questa cartella:

```python
from dati import carica, pubblicato

risposte, varianti = carica()     # risposte pulite, varianti con peso
sito = pubblicato("gallina")      # stima per esagono pubblicata
```

## Attenzione

`python3 pipeline/db.py` riscrive i JSON del sito in `public/data/gold/`. Per le verifiche basta `dati.py`,
che lavora in memoria. Se serve ricalcolare le mappe, scaricare prima le sezioni ISTAT con
`python3 pipeline/scarica_istat.py`: senza, la stima usa una popolazione approssimata.

## Cosa verificare

| Tema | Dove è descritto |
|---|---|
| Pulizia e accorpamento delle grafie | `data/varianti.yaml`, `docs/ANALISI.md` |
| Metodo di stima sugli esagoni | `pipeline/esagoni.py`, `docs/VALIDAZIONE.md` § 1 |
| Scelta dei parametri | `docs/VALIDAZIONE.md` § 2 |
| Stabilità e confronto con BYM2 | `docs/VALIDAZIONE.md` § 3 e 4 |

Il repository è pubblico: tenere fuori dai file i dati personali.
