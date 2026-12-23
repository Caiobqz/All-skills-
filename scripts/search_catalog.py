"""Read-only catalog search shared by CLI and MCP."""
import argparse
import json
import unicodedata
from scripts.generate import load

def search_text(value):
    """Case- and accent-insensitive discovery, without modifying catalog data."""
    return "".join(c for c in unicodedata.normalize("NFD", value.casefold())
                   if not unicodedata.combining(c))


def search(query="", category="", limit=20, environment=""):
    terms = search_text(query).split()
    data = load()
    result = []
    for x in data["entries"]:
        if category and x["category"] != category:
            continue
        if environment and environment.casefold() not in [t.casefold() for t in x["environment_tags"]]:
            continue
        text = search_text(json.dumps(x, ensure_ascii=False))
        if all(term in text for term in terms):
            result.append(x)
    return result[:max(1, min(int(limit), 50))]

def categories():
    return load()["categories"]

def get_entry(id_):
    return next((x for x in load()["entries"] if x["id"] == id_), None)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("query", nargs="?", default="")
    parser.add_argument("--category", default="")
    parser.add_argument("--environment", default="")
    parser.add_argument("--limit", type=int, default=20)
    a = parser.parse_args()
    print(json.dumps(search(a.query, a.category, a.limit, a.environment), ensure_ascii=False, indent=2))
