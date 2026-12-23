import copy
import unittest
from scripts.generate import load, outputs, ROOT
from scripts.validate_catalog import validate, allowed_url
from scripts.search_catalog import search, categories, get_entry

class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.data = load()

    def test_valid(self):
        self.assertEqual(validate(self.data), [])

    def test_generated(self):
        for name, expected in outputs().items():
            self.assertEqual((ROOT / name).read_bytes(), expected.encode("utf-8"), name)

    def test_duplicate_rejected(self):
        data = copy.deepcopy(self.data)
        data["entries"].append(data["entries"][0])
        self.assertTrue(validate(data))

    def test_unknown_category_rejected(self):
        data = copy.deepcopy(self.data)
        data["entries"][0]["category"] = "not-found"
        self.assertTrue(validate(data))

    def test_tested_requires_evidence(self):
        data = copy.deepcopy(self.data)
        data["entries"][0]["review_level"] = "tested"
        data["entries"][0]["test_evidence"] = []
        self.assertTrue(validate(data))

    def test_missing_license_does_not_allow_empty_localization(self):
        data = copy.deepcopy(self.data)
        data["entries"][0]["license"] = None
        data["entries"][0]["pt"]["description"] = None
        self.assertTrue(validate(data))

    def test_unsafe_urls_rejected(self):
        for url in ["https://[invalid", "http://github.com/a/b", "https://github.com@localhost/a/b", "https://github.com/a/..", "https://127.0.0.1/", "https://github.com/a/b?token=x"]:
            self.assertFalse(allowed_url(url))

    def test_verified_compatibility_requires_tested_status(self):
        data = copy.deepcopy(self.data)
        data["entries"][0]["compatibility_verified"] = True
        data["entries"][0]["test_evidence"] = ["example"]
        self.assertTrue(validate(data))

    def test_accent_insensitive_search(self):
        without = search("avaliacao", limit=50)
        self.assertEqual(without, search("avaliação", limit=50))
        self.assertTrue(without)
        self.assertEqual(search("seguranca", limit=50), search("segurança", limit=50))

    def test_search(self):
        self.assertTrue(search("playwright"))
        self.assertEqual([x["name"] for x in search("playwright", environment="MCP")], ["Playwright MCP"])
        self.assertEqual(search("zzzyyxxx-not-found"), [])
        self.assertEqual(len(search(limit=1)), 1)
        self.assertLessEqual(len(search(limit=1000)), 50)
        self.assertEqual(get_entry(self.data["entries"][0]["id"]), self.data["entries"][0])
        self.assertIsNone(get_entry("unknown"))
        cat = categories()[0]["id"]
        self.assertTrue(all(x["category"] == cat for x in search(category=cat)))

if __name__ == "__main__":
    unittest.main()
