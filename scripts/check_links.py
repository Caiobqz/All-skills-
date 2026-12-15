"""Scheduled upstream checks. Never run catalog code. No redirect following."""
import json
import os
from urllib.request import Request, build_opener, HTTPRedirectHandler
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from scripts.generate import load
from scripts.validate_catalog import allowed_url

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

def main():
    opener = build_opener(NoRedirect())
    token = os.environ.get("GITHUB_TOKEN", "")
    broken = []
    for x in load()["entries"]:
        url = x["url"]
        if not allowed_url(url):
            broken.append(x["id"] + ": invalid URL")
            continue
        github = urlsplit(url).netloc == "github.com"
        target = "https://api.github.com/repos" + urlsplit(url).path.rstrip("/") if github else url
        headers = {"User-Agent": "All-Skills-link-check"}
        if github and token:
            headers["Authorization"] = "Bearer " + token
        try:
            with opener.open(Request(target, headers=headers), timeout=10) as response:
                if github:
                    repo = json.loads(response.read(1_000_000))
                    status = "archived" if repo.get("archived") else "active"
                    if repo.get("full_name", "").casefold() != urlsplit(url).path.strip("/").casefold():
                        status += "; canonical URL changed"
                else:
                    status = "reachable"
                print(x["id"], status)
        except HTTPError as error:
            if error.code in (404, 410):
                broken.append(x["id"] + ": HTTP " + str(error.code))
            else:
                print(x["id"], "inconclusive HTTP", error.code, "(including redirects/rate limits)")
        except (URLError, TimeoutError, ValueError) as error:
            print(x["id"], "inconclusive", type(error).__name__)
    if broken:
        raise SystemExit("\n".join(broken))

if __name__ == "__main__":
    main()
