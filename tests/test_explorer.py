import csv
import io
import unittest
from explorer import load_data, distance_km, filter_routes, export_csv

class ExplorerTests(unittest.TestCase):
    def setUp(self):
        self.airports, self.routes = load_data()

    def test_requested_international_carriers(self):
        for airline, destination in [('Air India','DEL'), ('Emirates','DXB'), ('Qatar Airways','DOH'), ('Singapore Airlines','SIN'), ('Aeromexico','MEX')]:
            found = filter_routes(self.routes, airlines=[airline])
            self.assertEqual({r['destination'] for r in found}, {destination})

    def test_known_distance_and_symmetry(self):
        a, b = self.airports['SFO'], self.airports['LAX']
        self.assertAlmostEqual(distance_km(a,a), 0)
        self.assertTrue(530 < distance_km(a,b) < 560)
        self.assertAlmostEqual(distance_km(a,b), distance_km(b,a))

    def test_filters_combine(self):
        self.assertEqual(filter_routes(self.routes, ['Aeromexico'], 'US domestic'), [])
        found = filter_routes(self.routes, region='International', query=' mexico ')
        self.assertEqual({r['destination'] for r in found}, {'MEX'})
        self.assertEqual(filter_routes(self.routes, query='not-an-airport'), [])
        self.assertTrue(all(r['distance_km'] <= 600 for r in filter_routes(self.routes, max_km=600)))

    def test_data_integrity(self):
        seen=set()
        for r in self.routes:
            key=(r['origin'],r['destination'],r['airline_code'])
            self.assertNotIn(key,seen)
            seen.add(key)
            self.assertIn(r['origin'],self.airports)
            self.assertIn(r['destination'],self.airports)
            self.assertTrue(r['source_url'].startswith('https://www.flysfo.com/'))
        for a in self.airports.values():
            self.assertTrue(-90 <= float(a['latitude']) <= 90)
            self.assertTrue(-180 <= float(a['longitude']) <= 180)

    def test_export_empty_and_filtered(self):
        self.assertTrue(export_csv([]).startswith('origin,destination,'))
        rows=list(csv.DictReader(io.StringIO(export_csv(filter_routes(self.routes, airlines=['Aeromexico'])))))
        self.assertEqual(len(rows),1)
        self.assertEqual(rows[0]['destination'],'MEX')

if __name__ == '__main__':
    unittest.main()
