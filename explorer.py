"""Data loading and filtering, independent of the user interface."""
import csv
from math import radians, sin, cos, asin, sqrt
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent / 'data'


def distance_km(a, b):
    """Great-circle distance using the haversine formula, in kilometers."""
    lat1, lat2 = radians(float(a['latitude'])), radians(float(b['latitude']))
    dlat = lat2 - lat1
    dlon = radians(float(b['longitude']) - float(a['longitude']))
    h = sin(dlat / 2)**2 + cos(lat1) * cos(lat2) * sin(dlon / 2)**2
    return 6371.0088 * 2 * asin(sqrt(min(1.0, max(0.0, h))))


def load_data(data_dir=DATA_DIR):
    with (data_dir / 'airports.csv').open(encoding='utf-8', newline='') as f:
        airports = {row['iata']: row for row in csv.DictReader(f)}
    with (data_dir / 'routes.csv').open(encoding='utf-8', newline='') as f:
        routes = list(csv.DictReader(f))
    for row in routes:
        a, b = airports[row['origin']], airports[row['destination']]
        row['city'] = b['city']
        row['country'] = b['country']
        row['region'] = 'US domestic' if a['country'] == b['country'] == 'United States' else 'International'
        row['distance_km'] = round(distance_km(a, b))
    return airports, routes


def filter_routes(routes, airlines=(), region='All routes', query='', max_km=21000):
    """Empty airline selection means all carriers; text matches city, country or IATA."""
    query = query.strip().casefold()
    return sorted([
        r for r in routes
        if (not airlines or r['airline'] in airlines)
        and (region == 'All routes' or r['region'] == region)
        and r['distance_km'] <= max_km
        and (not query or query in f"{r['destination']} {r['city']} {r['country']}".casefold())
    ], key=lambda r: (r['distance_km'], r['destination'], r['airline']))


def export_csv(routes):
    import io
    output = io.StringIO()
    fields = ['origin', 'destination', 'city', 'country', 'airline', 'distance_km', 'source_url', 'checked_on']
    writer = csv.DictWriter(output, fieldnames=fields, extrasaction='ignore')
    writer.writeheader()
    writer.writerows(routes)
    return output.getvalue()
