# Tankprijzen Europa: middelste literprijs per land en dag

Per land (Frankrijk, Spanje, Portugal, Italië), dag en brandstof (diesel, benzine 95) de middelste
literprijs van alle pompen die die dag meldden, plus het aantal pompen. Voor wie met de vakantie of een
grensrit wil weten wat tanken elders kost. Reeks sinds 4 november 2026, elke dag aangevuld.

`data/prijzen-per-land.csv`. Kolommen: `land`, `dag`, `brandstof`, `mediaan_euro_per_liter`, `pompen`.

Licentie van deze bewerking: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); noem
[Tankschrift](https://tankschrift.nl/open-data.html). De bronnen zijn de open overheidsfeeds per land, elk onder
eigen licentie (Italië: IODL 2.0, niet goedgekeurd of aanbevolen door het ministerie); zie de bronnenlijst op
[tankschrift.nl/open-data.html](https://tankschrift.nl/open-data.html).

```python
import csv, urllib.request
url = "https://raw.githubusercontent.com/clardale/tankprijzen-europa/main/data/prijzen-per-land.csv"
rijen = list(csv.DictReader(urllib.request.urlopen(url).read().decode().splitlines()))
laatste = max(r["dag"] for r in rijen)
for r in rijen:
    if r["dag"] == laatste and r["brandstof"] == "diesel":
        print(r["land"], r["mediaan_euro_per_liter"])
```

Altijd de nieuwste cijfers, met grafiek en uitleg: <https://data.clardale.com/tankprijzen>.

Oostenrijk staat er sinds 23 december 2026 niet meer in. De bron (E-Control) staat publicatie van de gemelde
prijzen alleen toe op haar eigen site, spritpreisrechner.at.

Een dagelijkse GitHub-actie haalt de reeks op van tankschrift.nl; het rekenwerk staat daar.
