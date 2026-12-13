import unittest
from unittest.mock import patch
from fastapi.testclient import TestClient
from app import app


class ApiTests(unittest.TestCase):
    client = TestClient(app)

    def ask(self, q, **kwargs):
        response = self.client.post("/api", json=dict(q=q, **kwargs))
        self.assertEqual(response.status_code, 200)
        return response.json()

    def test_home(self):
        self.assertIn("<form", self.client.get("/").text)
        self.assertEqual(self.client.get("/ui/app.js").status_code, 200)

    def test_empty(self):
        self.assertEqual(self.client.post("/api", json={"q": ""}).status_code, 422)

    def test_strict_boundary(self):
        hits = self.ask("Black chairs under €149 in stock")
        self.assertEqual({h["id"] for h in hits}, {"C01", "C02"})

    def test_exclusion(self):
        hits = self.ask("Lamps without brass")
        self.assertEqual({h["id"] for h in hits}, {"L01", "L02"})

    def test_stock(self):
        self.assertEqual(self.ask("green chairs in stock"), [])
