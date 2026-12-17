import json
import os
import sys
import threading
import unittest
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from craft_explorer.core import DEMO_INPUT, explore, grafico_svg, report, result_dict
from craft_explorer.server import create_server
from craft_explorer.web import PAGINA

ROOT = os.path.join(os.path.dirname(__file__), "..")
KEYS = ["title", "subtitle", "demo", "run", "input", "results", "empty",
        "metric1", "metric2", "metric3", "value", "note", "footer", "loading",
        "error", "hero", "note_a", "note_b", "note_c"]


class CoreTests(unittest.TestCase):
    def test_demo_graph(self):
        e = explore(DEMO_INPUT)
        self.assertEqual(e["piece_count"], 8)
        self.assertGreater(e["node_count"], 15)
        self.assertGreater(e["edge_count"], 30)
        self.assertGreater(e["avg_degree"], 0)

    def test_hub_and_curiosities(self):
        e = explore(DEMO_INPUT)
        degrees = [n["degree"] for n in e["nodes"]]
        self.assertEqual(degrees, sorted(degrees, reverse=True))
        self.assertIsNotNone(e["strongest_pair"])
        self.assertGreaterEqual(e["strongest_pair"]["weight"], 2)
        self.assertIsNotNone(e["rarest_node"])
        self.assertIsNotNone(e["bridge_node"])

    def test_small_graph_exact(self):
        e = explore({"pieces": [
            {"name": "A", "technique": "ceramics", "material": "clay", "tags": ["fire"]},
            {"name": "B", "technique": "ceramics", "material": "glaze", "tags": ["fire"]},
        ]})
        self.assertEqual(e["node_count"], 4)
        pair = e["strongest_pair"]
        self.assertEqual(pair["weight"], 2)
        self.assertEqual({pair["a"], pair["b"]}, {"ceramics", "fire"})

    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            explore({})
        with self.assertRaises(ValueError):
            explore({"pieces": []})
        with self.assertRaises(ValueError):
            explore({"pieces": [{"name": ""}]})
        with self.assertRaises(ValueError):
            explore({"pieces": [{"name": "Solo", "technique": "ceramics"}]})

    def test_result_and_report_languages(self):
        e = explore(DEMO_INPUT)
        r = result_dict(e, DEMO_INPUT)
        self.assertTrue(r["ok"])
        self.assertEqual(len(r["metrics"]), 3)
        self.assertTrue(r["items"])
        self.assertIn("Craft Explorer", report(e, "en", demo=True))
        self.assertIn("Explorador de Artesanato", report(e, "pt", demo=True))
        self.assertIn("Explorador de Artesanía", report(e, "es", demo=True))

    def test_grafico_deterministic(self):
        e = explore(DEMO_INPUT)
        self.assertEqual(grafico_svg(e), grafico_svg(e))
        self.assertTrue(grafico_svg(e).startswith("<svg"))
        self.assertIn("#d94f8e", grafico_svg(e))


class I18nTests(unittest.TestCase):
    def test_page_dictionaries_equal_keys(self):
        for key in KEYS:
            self.assertEqual(PAGINA.count(f'"{key}":'), 3, key)
        for frag in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                     "localStorage", "ara1358-lang"):
            self.assertIn(frag, PAGINA)

    def test_readmes_cross_link(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as fh:
                text = fh.read()
            self.assertIn("README.pt-BR.md", text)
            self.assertIn("README.es.md", text)
            self.assertIn("assets/demo.gif", text)


class ServerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = create_server(port=0)
        cls.port = cls.server.server_address[1]
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()

    def _get(self, path):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.port}{path}", timeout=5) as r:
            return r.status, r.read().decode("utf-8")

    def test_health_exact(self):
        status, body = self._get("/api/health")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body),
                         {"ok": True, "agente": "ara1358", "porta": 13580})

    def test_demo_and_page(self):
        status, body = self._get("/api/demo")
        self.assertEqual(status, 200)
        self.assertTrue(json.loads(body)["items"])
        status, body = self._get("/")
        self.assertEqual(status, 200)
        self.assertIn('data-lang="es"', body)

    def test_post_explore_and_error(self):
        payload = json.dumps({"pieces": [
            {"name": "Vaso", "technique": "ceramics", "material": "clay"}]}).encode()
        req = urllib.request.Request(
            f"http://127.0.0.1:{self.port}/api/explore", data=payload,
            headers={"Content-Type": "application/json"}, method="POST")
        with urllib.request.urlopen(req, timeout=5) as r:
            self.assertEqual(r.status, 200)
            self.assertTrue(json.loads(r.read())["items"])
        bad = urllib.request.Request(
            f"http://127.0.0.1:{self.port}/api/explore", data=b"{}",
            headers={"Content-Type": "application/json"}, method="POST")
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            urllib.request.urlopen(bad, timeout=5)
        self.assertEqual(ctx.exception.code, 400)


if __name__ == "__main__":
    unittest.main()
