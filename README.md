# ✈️ Airline Route Explorer

A Python and Streamlit project for exploring selected real commercial airline routes departing San Francisco International Airport (SFO).

## What you can do

- Explore 25 domestic and international destinations across 23 airline brands.
- See routes on an interactive world map.
- Filter by airline, domestic/international service, destination and distance.
- Compare approximate great-circle distances in kilometers or miles.
- Export filtered results to CSV with source links and review dates.

Includes Air India (Delhi), Emirates (Dubai), Qatar Airways (Doha), Singapore Airlines (Singapore), Aeromexico (Mexico City), and US carriers such as United, Alaska, American, Delta and Southwest.

## Run on your computer

Requires Python 3.11 or newer. Download this project and unzip it, then open Terminal in its folder.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

On Windows, activate with `.venv\Scripts\activate` instead. If your Mac uses `python3`, substitute `python3` for `python` when creating the environment. Open the localhost URL printed in Terminal. The route table and calculations use bundled files; the map requires internet to retrieve geographic outlines. No API key is required.

Try selecting **Aeromexico**, searching **Tokyo**, or choosing **US domestic**.

## Data and limitations

This is an educational snapshot checked on **November 28, 2026**, not live flight schedules, prices, or booking availability. It includes selected SFO outbound nonstop routes only. It does not infer reverse services or connecting itineraries. Carrier branding may differ from the actual regional operating carrier. Service and seasonal availability can change.

Sources:

- [SFO: United States](https://www.flysfo.com/nonstop/where-we-fly-united-states)
- [SFO: Asia](https://www.flysfo.com/nonstop/where-we-fly-asia)
- [SFO: Europe and Middle East](https://www.flysfo.com/nonstop/where-we-fly-europe-and-middle-east)
- [SFO: Canada, Mexico and the Americas](https://www.flysfo.com/nonstop/where-we-fly-canada-mexico-and-americas)

The CSV contains a manually selected set of route facts with per-row provenance. Airport coordinates are rounded reference values for educational distance estimates; they are not navigation data. Distances use the haversine formula with a mean Earth radius of 6,371.0088 km, not actual flown tracks. Published route listings can themselves be incomplete or outdated; confirm with the airline before travel.

## Understand the code

| File | Purpose |
|---|---|
| `app.py` | Streamlit interface and Plotly map |
| `explorer.py` | Load CSV data, filter routes, calculate distances, export CSV |
| `data/airports.csv` | Airport codes, cities, countries and coordinates |
| `data/routes.csv` | Airline-route pairs with sources and review dates |
| `tests/test_explorer.py` | Tests for filters, data integrity, exports and distances |
| `.github/workflows/tests.yml` | Run tests automatically on GitHub |

Run checks:

```bash
python -m unittest discover -s tests -v
```

## Put it on GitHub

Create an empty repository named `airline-route-explorer` under your account. Do not initialize it with another README. From this project directory:

```bash
git init -b main
git add .
git commit -m "Build SFO airline route explorer"
git remote add origin https://github.com/goatnaidu06/airline-route-explorer.git
git push -u origin main
```

Alternatively, use GitHub's **Add file → Upload files** after creating the repository. Upload the contents of this folder, not the ZIP. The `.github` workflow folder may need to be added through Git or the GitHub file editor if your file picker hides it.

## Next learning milestones

1. Add another sourced SFO destination to both CSVs.
2. Add routes originating at LAX, SJC or OAK, then an origin selector.
3. Add graph search for possible connections, clearly separated from bookable itineraries.
4. Integrate an authorized flight-data API for refreshed schedules.

The software source is MIT licensed; third-party source pages retain their respective rights. No airline affiliation is implied.
