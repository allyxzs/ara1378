import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from folklore_explorer.core import chart_svg, connections, demo_entities, explore, tier
from folklore_explorer.web import PAGE

class TestExplorer(unittest.TestCase):
    def test_demo(self):
        s = explore(demo_entities())
        self.assertEqual(s["count"], 6)
        self.assertEqual(s["top"], "Saci")
        self.assertEqual(s["items"][0]["score"], 85.0)
        self.assertEqual(s["flagged"], 0)
        self.assertGreaterEqual(s["connections"], 6)
    def test_connections_shared(self):
        edges = connections(demo_entities())
        pair = [e for e in edges if {e["a"], e["b"]} == {"Curupira", "Caipora"}]
        self.assertEqual(len(pair), 1)
        self.assertIn("forest guardian", pair[0]["shared"])
    def test_isolated_and_tiers(self):
        self.assertEqual(tier(3), "hub"); self.assertEqual(tier(1), "linked")
        self.assertEqual(tier(0), "isolated")
        s = explore([{"name": "Alone", "region": "R", "traits": ["x"], "motifs": []}])
        self.assertEqual(s["flagged"], 1)
    def test_errors(self):
        with self.assertRaises(ValueError):
            explore([])
        with self.assertRaises(ValueError):
            explore([{"name": "A"}, {"name": "A"}])
    def test_example_and_chart(self):
        with open("exemplo/dados.json", encoding="utf-8") as f:
            data = json.load(f)
        self.assertEqual(explore(data["entities"])["count"], 6)
        self.assertEqual(chart_svg(), chart_svg())
        self.assertIn("Saci", chart_svg())
    def test_trilingual_page(self):
        for needle in ['"en":{', '"pt":{', '"es":{', "localStorage", "ara1378-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"']:
            self.assertIn(needle, PAGE)
        def keys(block):
            return re.findall(r'"([a-z0-9_]+)":', block)
        en = PAGE.split('"en":{')[1].split('},"pt"')[0]
        pt = PAGE.split('"pt":{')[1].split('},"es"')[0]
        es = PAGE.split('"es":{')[1].split("}};")[0]
        self.assertGreaterEqual(len(keys(en)), 15)
        self.assertEqual(keys(en), keys(pt))
        self.assertEqual(keys(en), keys(es))
    def test_readmes(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(f, encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.pt-BR.md", "README.es.md", "assets/demo.gif", "assets/print.png"]:
                self.assertIn(link, txt, f"{f} missing {link}")

if __name__ == "__main__":
    unittest.main()
