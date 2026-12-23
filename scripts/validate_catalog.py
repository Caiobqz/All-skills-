"""Offline integrity checks. JSON Schema is also available for consumers."""
import datetime
import re
from urllib.parse import urlsplit
from scripts.generate import load

ID = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
GITHUB = re.compile(r"^/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+/?$")
EXTERNAL = {("openverse.org", "/about"), ("agentwikis.com", "")}
def allowed_url(url):
    if not isinstance(url, str):
        return False
    try:
        p = urlsplit(url)
    except ValueError:
        return False
    if p.scheme != "https" or p.username or p.password or p.query or p.fragment:
        return False
    if p.netloc == "github.com":
        return bool(GITHUB.fullmatch(p.path)) and all(x not in {".", ".."} for x in p.path.strip("/").split("/"))
    return (p.netloc, p.path.rstrip("/")) in EXTERNAL

def validate(data):
    errors = []
    def require(ok, message):
        if not ok:
            errors.append(message)
    require(data.get("schema_version") == 1, "Unsupported schema version")
    categories = data.get("categories", [])
    entries = data.get("entries", [])
    require(bool(categories) and bool(entries), "Empty catalog")
    cat_ids = [c["id"] for c in categories]
    require(len(cat_ids) == len(set(cat_ids)), "Duplicate category IDs")
    for c in categories:
        require(bool(ID.fullmatch(c["id"])), "Invalid category ID")
        for lang in ("pt", "en"):
            require(isinstance(c[lang], str) and bool(c[lang].strip()) and not any(t in c[lang] for t in "\r\n|"), "Invalid category label")
    ids, urls = set(), set()
    for x in entries:
        id_ = x["id"]
        tags = x.get("environment_tags")
        require(isinstance(tags, list) and all(isinstance(t, str) and t.strip() for t in tags) and len(tags) == len(set(tags)), f"Invalid environment tags: {id_}")
        require(bool(ID.fullmatch(id_)), f"Invalid ID: {id_}")
        require(id_ not in ids, f"Duplicate ID: {id_}")
        ids.add(id_)
        url = x["url"]
        require(allowed_url(url), f"URL not allowed: {id_}")
        key = url.lower().rstrip("/")
        require(key not in urls, f"Duplicate URL: {id_}")
        urls.add(key)
        require(x["category"] in cat_ids, f"Unknown category: {id_}")
        require(x["review_level"] in {"documentary", "tested"}, f"Invalid review level: {id_}")
        require(isinstance(x["test_evidence"], list) and all(isinstance(v, str) and v.strip() for v in x["test_evidence"]), f"Invalid evidence: {id_}")
        require(x["review_level"] != "tested" or bool(x["test_evidence"]), f"Missing test evidence: {id_}")
        require(type(x["experimental"]) is bool and type(x["compatibility_verified"]) is bool, f"Invalid flags: {id_}")
        require(not x["compatibility_verified"] or (x["review_level"] == "tested" and bool(x["test_evidence"])), f"Missing tested compatibility evidence: {id_}")
        try:
            datetime.date.fromisoformat(x["metadata_reviewed_on"])
        except (ValueError, TypeError):
            errors.append(f"Invalid metadata review date: {id_}")
        values = [x["name"]] + [x[l][k] for l in ("pt", "en") for k in ("type", "description", "usage")]
        if x["license"] is not None:
            values.append(x["license"])
        for value in values:
            require(isinstance(value, str) and bool(value.strip()) and not any(t in value for t in "\r\n|<>"), f"Unsafe or empty Markdown cell: {id_}")
        require(bool(x["name"]) and all(z not in x["name"] for z in "[]"), f"Invalid name: {id_}")
        for lang in ("pt", "en"):
            require(isinstance(x["compatibility_notes"][lang], str) and bool(x["compatibility_notes"][lang].strip()), f"Missing compatibility note: {id_}")
        require(x["license_source"] is None or allowed_url(x["license_source"]), f"Invalid license source: {id_}")
    for c in cat_ids:
        require(any(x["category"] == c for x in entries), f"Empty category: {c}")
    return errors

if __name__ == "__main__":
    errors = validate(load())
    if errors:
        raise SystemExit("\n".join(errors))
    print("Catalog integrity checks passed")
