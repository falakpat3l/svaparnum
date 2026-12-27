"""The likely way of a medicine flow (pipeline/routes.py). Offline: the sea lanes come with the searoute package."""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "pipeline"))

PORTS = [["Mumbai", "IND", 72.94, 18.92, 700, 700, 228], ["New York", "USA", -74.18, 40.63, 243, 240, 160], ["Los Angeles", "USA", -118.24, 33.76, 276, 270, 149],
         ["Antwerp", "BEL", 4.32, 51.28, 1500, 1500, 328], ["Shanghai", "CHN", 121.64, 31.19, 2156, 2100, 812], ["Dublin", "IRL", -6.2, 53.35, 197, 190, 91]]
PASSAGES = [["1", "Suez Canal", 32.35, 30.5], ["8", "Gibraltar Strait", -5.6, 35.95], ["2", "Panama Canal", -79.7, 9.1], ["9", "Dover Strait", 1.5, 51.03]]


class Routes(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import routes
        features = json.loads((ROOT / "public" / "basemap" / "world-trade.json").read_text())["features"]
        meds = {"world": [100], "years": [2025], "flows": [], "countries": {
            "IND": {"to": [["USA", 9000]], "from": []}, "CHE": {"to": [["USA", 40000], ["DEU", 12000], ["CHN", 7000]], "from": []}, "USA": {"to": [["CHN", 9000]], "from": [["IND", 1]]}, "IRL": {"to": [["BEL", 13000]], "from": []}}}
        ships = {"ports": PORTS, "passages": [{"id": i, "name": n, "at": [x, y]} for i, n, x, y in PASSAGES]}
        fields = [{"country": c, "code": k, "name": n, "lon": x, "lat": y} for c, k, n, x, y in (
            ("CHE", "ZRH", "Zurich Airport", "8.55", "47.46"), ("DEU", "FRA", "Frankfurt Airport", "8.57", "50.03"), ("DEU", "HAM", "Hamburg Airport", "9.99", "53.63"), ("IND", "BOM", "Mumbai Airport", "72.87", "19.09"))]
        cls.got = routes.build(meds, ships, features, fields)
        cls.way = {(r[0], r[1]): r for r in cls.got["routes"]}

    def port(self, pair, n):
        return self.got["ports"][self.way[pair][n]][0]

    def test_india_to_the_us_goes_through_suez_and_gibraltar(self):
        r = self.way["IND", "USA"]
        self.assertEqual((self.port(("IND", "USA"), 3), self.port(("IND", "USA"), 4)), ("Mumbai", "New York"))
        self.assertEqual(r[5], ["1", "8"])
        self.assertEqual(r[2], 9000, "the seller's own figure counts")

    def test_the_us_uses_the_coast_that_faces_the_buyer(self):
        self.assertEqual(self.port(("USA", "CHN"), 3), "Los Angeles")

    def test_neighbours_trade_over_land_and_islands_by_sea(self):
        self.assertIsNone(self.way["CHE", "DEU"][3])
        self.assertIsNotNone(self.way["IRL", "BEL"][3])

    def test_a_country_without_a_coast_uses_a_neighbours_port(self):
        self.assertEqual(self.port(("CHE", "USA"), 3), "Antwerp")

    def test_flows_start_at_real_ports_and_airports(self):
        names = [a[1] for a in self.got["airports"]]
        r = self.way["CHE", "DEU"]
        self.assertEqual((names[r[7]], names[r[8]]), ("Zurich Airport", "Frankfurt Airport"), "neighbours: the two nearest main airports")
        r = self.way["CHE", "USA"]
        self.assertEqual((names[r[7]], r[8]), ("Zurich Airport", None), "no coast: from its airport to the port, and the sea leg ends at the port")
        r = self.way["IND", "USA"]
        self.assertEqual((r[7], r[8]), (None, None), "a country with ports: from port to port")

    def test_the_stretches_join_up(self):
        for r in self.got["routes"]:
            end = None
            for n in r[6]:
                line = self.got["lines"][abs(n) - 1]
                line = line if n > 0 else line[::-1]
                if end:
                    self.assertAlmostEqual((line[0][0] - end[0]) % 360, 0, places=1)
                    self.assertAlmostEqual(line[0][1], end[1], places=1)
                end = line[-1]


if __name__ == "__main__":
    unittest.main()
