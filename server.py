import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from excuse import generate_excuse

ROOT = Path(__file__).resolve().parent
FILES = {
    "/index.html": "text/html; charset=utf-8",
    "/assets/app.js": "text/javascript; charset=utf-8",
    "/assets/clock.svg": "image/svg+xml",
}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlsplit(self.path)
        path = "/index.html" if url.path == "/" else url.path
        if path == "/api/excuse":
            previous = parse_qs(url.query).get("previous", [""])[0]
            body = json.dumps({"excuse": generate_excuse(previous)}).encode()
            content_type = "application/json"
        elif path in FILES:
            body = (ROOT / path.lstrip("/")).read_bytes()
            content_type = FILES[path]
        else:
            self.send_error(404)
            return

        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    with ThreadingHTTPServer(("127.0.0.1", 8000), Handler) as server:
        print("Open http://127.0.0.1:8000/")
        server.serve_forever()
