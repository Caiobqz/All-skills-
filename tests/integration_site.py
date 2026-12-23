"""Browser smoke test of the static site."""
import json
import unicodedata
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from playwright.sync_api import sync_playwright, expect

root = Path(__file__).resolve().parents[1]
entries = json.loads((root / "catalog/catalog.json").read_text(encoding="utf-8"))["entries"]
def normal(value):
    return "".join(c for c in unicodedata.normalize("NFD", value.casefold())
                   if not unicodedata.combining(c))

def expected(query="", environment="", status=""):
    return sum((not environment or environment in x["environment_tags"])
               and (not status or x["review_level"] == status)
               and normal(query) in normal(json.dumps(x, ensure_ascii=False))
               for x in entries)
server = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=str(root / "docs")))
Thread(target=server.serve_forever, daemon=True).start()
try:
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(f"http://127.0.0.1:{server.server_port}")
        expect(page.locator("#results article")).to_have_count(len(entries))
        page.locator("#search").fill("Playwright")
        expect(page.locator("#results article")).to_have_count(expected("Playwright"))
        page.locator("#environment").select_option("MCP")
        expect(page.locator("#results article")).to_have_count(expected("Playwright","MCP"))
        page.locator("#language").select_option("pt")
        expect(page.locator("#category-label")).to_have_text("Categoria")
        expect(page.locator("#results article")).to_have_count(expected("Playwright","MCP"))
        page.locator("#environment").select_option("")
        for query in ("avaliação", "avaliacao", "seguranca"):
            page.locator("#search").fill(query)
            expect(page.locator("#results article")).to_have_count(expected(query))
        page.locator("#search").fill("")
        page.locator("#environment").select_option("")
        page.locator("#status").select_option("tested")
        expect(page.locator("#results article")).to_have_count(expected(status="tested"))
        assert not errors, errors
        browser.close()
    print("Static site Chromium search, language and filter checks passed")
finally:
    server.shutdown()
    server.server_close()
