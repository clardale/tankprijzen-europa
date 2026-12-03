"""Haal de dagmediaan per land van tankschrift.nl en leg hem vast als CSV."""
import urllib.request

URL = "https://tankschrift.nl/data/prijzen-per-land.csv"
tekst = urllib.request.urlopen(URL, timeout=60).read().decode()
if not tekst.startswith("land,dag,brandstof,mediaan_euro_per_liter,pompen") or tekst.count("\n") < 100:
    raise SystemExit("onverwachte uitvoer, niets bijgewerkt")
open("data/prijzen-per-land.csv", "w", encoding="utf-8", newline="").write(tekst)
