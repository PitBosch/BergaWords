"""Carica i dati per le verifiche, senza modificare il database né i JSON del sito.

    from dati import carica, pubblicato
    risposte, varianti = carica()      # silver, ricalcolato in memoria dall'Excel
    gallina = pubblicato("gallina")    # stima per esagono letta dal sito

    python3 analysis/dati.py           # confronta le quote provinciali con quelle pubblicate
"""
import json
import sqlite3
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
from db import EXPORT, bronze, silver, slug  # noqa: E402


def carica():
    """(silver_risposte, silver_varianti): risposte pulite e assegnazione alle varianti con il peso."""
    con = sqlite3.connect(":memory:")
    bronze(con)
    silver(con)
    risposte = pd.read_sql("select * from silver_risposte", con)
    varianti = pd.read_sql("select * from silver_varianti", con)
    con.close()
    return risposte, varianti


def pubblicato(slug_parola):
    """Contenuto di public/data/gold/esagoni/<slug>.json."""
    return json.loads((EXPORT / "esagoni" / f"{slug_parola}.json").read_text())


def main():
    _, varianti = carica()
    for parola, g in varianti.groupby("parola"):
        quote = g.groupby("lessema").peso.sum() / g.peso.sum()
        sito = {v["variante"]: v["quota_provincia"]
                for v in pubblicato(slug(parola))["livelli"]["lessema"]["varianti"]}
        scarto = max(abs(quote.get(v, 0) - sito.get(v, 0)) for v in set(quote.index) | set(sito))
        print(f"{'ok     ' if scarto < 0.001 else 'DIVERSO'} {parola}: scarto massimo {scarto:.4f}")


if __name__ == "__main__":
    main()
