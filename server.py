"""Local dashboard for NASA's Astronomy Picture of the Day feed."""
from datetime import date
from html import unescape
from html.parser import HTMLParser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
from urllib.parse import parse_qs, urlparse
from urllib.request import Request, urlopen

API = "https://science.nasa.gov/wp-json/wp/v2/apod-basic"


class TextParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []

    def handle_data(self, data):
        self.parts.append(data)


def plain_text(value):
    parser = TextParser()
    parser.feed(str(value))
    return " ".join(unescape(" ".join(parser.parts)).split())


def date_code(value):
    d = date.fromisoformat(value)
    return d.strftime("%y%m%d")


def normalize(item):
    return {"date": item.get("date", ""), "title": plain_text(item.get("title", "")),
            "explanation": plain_text(item.get("explanation", "")),
            "media_type": item.get("media_type", ""), "url": item.get("permalink", item.get("url", "")),
            "image": item.get("hdurl", "")}


def fetch_feed(day=None):
    url = API + ("/" + date_code(day) if day else "?per_page=10")
    request = Request(url, headers={"User-Agent": "MissionControl/1.0"})
    with urlopen(request, timeout=20) as response:
        result = json.load(response)
    items = result if isinstance(result, list) else [result]
    normalized = [normalize(item) for item in items if isinstance(item, dict)]
    if day:
        normalized = [item for item in normalized if item["date"] == day]
    return normalized


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(Path(__file__).parent), **kwargs)

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path != "/api/apod":
            return super().do_GET()
        day = parse_qs(parsed.query).get("date", [None])[0]
        try:
            if day:
                date_code(day)
        except ValueError:
            return self.reply(400, {"error": "Use a valid YYYY-MM-DD date."})
        try:
            return self.reply(200, {"items": fetch_feed(day)})
        except (OSError, ValueError, TypeError) as exc:
            return self.reply(502, {"error": "NASA feed unavailable. Please try again later."})

    def reply(self, status, data):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    print("Mission Control: http://127.0.0.1:8000")
    ThreadingHTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
