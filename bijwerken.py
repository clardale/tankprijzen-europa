"""Haal de dagmediaan per land van tankschrift.nl en leg hem vast als CSV."""
import urllib.request

URL = "https://tankschrift.nl/data/prijzen-per-land.csv"
tekst = urllib.request.urlopen(URL, timeout=60).read().decode()
if not tekst.startswith("land,dag,brandstof,mediaan_euro_per_liter,pompen") or tekst.count("\n") < 100:
    raise SystemExit("onverwachte uitvoer, niets bijgewerkt")
# Oostenrijk gaat niet mee zolang E-Control niet heeft gezegd dat we de prijzen mogen doorgeven.
tekst = "".join(r for r in tekst.splitlines(True) if not r.startswith("oostenrijk,"))
open("data/prijzen-per-land.csv", "w", encoding="utf-8", newline="").write(tekst)
