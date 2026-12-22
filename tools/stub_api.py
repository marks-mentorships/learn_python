"""The practice API. Start it from the course folder: python tools/stub_api.py [port]"""

import csv
import json
import socketserver
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

DATA = Path(__file__).resolve().parents[1] / "data"


def read_csv(name):
    with open(DATA / name, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        for key in row.keys() & {"price_vnd", "max_guests", "nights", "guests", "amount_vnd"}:
            row[key] = int(row[key])
    return rows


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        server, url = self.server, urlsplit(self.path)
        query = {key: values[0] for key, values in parse_qs(url.query).items()}
        server.log.append({"path": url.path, "query": query, "headers": dict(self.headers)})
        status, body = self.answer(url.path, query)
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def answer(self, path, query):
        server = self.server
        if path == "/health":
            return 200, {"status": "ok"}
        if path.startswith("/listings/"):
            wanted = path.removeprefix("/listings/")
            for listing in server.listings:
                if listing["listing_id"] == wanted:
                    return 200, listing
            return 404, {"error": f"no listing {wanted}"}
        if path == "/bookings":
            try:
                page, size = int(query.get("page", 1)), min(int(query.get("per_page", 50)), 100)
            except ValueError:
                return 400, {"error": "page and per_page must be numbers"}
            if page < 1 or size < 1:
                return 400, {"error": "page and per_page start at 1"}
            rows = [b for b in server.bookings if b["check_in"].startswith(query.get("month", ""))]
            return 200, {"page": page, "total": len(rows), "bookings": rows[(page - 1) * size:page * size],
                         "next_page": page + 1 if page * size < len(rows) else None}
        if path == "/payouts":
            if self.headers.get("Authorization") != f"Bearer {server.token}":
                return 401, {"error": "missing or wrong token"}
            return 200, {"payouts": [{"listing_id": row["listing_id"], "paid_vnd": row["price_vnd"] * 10} for row in server.listings]}
        if path == "/rate":
            server.rate_calls += 1
            return (503, {"error": "try again"}) if server.rate_calls <= 2 else (200, {"usd_vnd": 25400})
        return 404, {"error": "no such path"}

    def log_message(self, format, *args):
        if self.server.verbose:
            super().log_message(format, *args)


class StubServer(ThreadingHTTPServer):
    daemon_threads = True

    def server_bind(self):
        # http.server looks up the machine's name here, which can take seconds on a Mac.
        socketserver.TCPServer.server_bind(self)
        self.server_name, self.server_port = self.server_address


def make_server(port=8642, verbose=False):
    server = StubServer(("127.0.0.1", port), Handler)
    server.listings, server.bookings = read_csv("listings.csv"), read_csv("bookings.csv")
    server.log, server.rate_calls, server.verbose = [], 0, verbose
    server.token = "demo-token"
    server.url = f"http://127.0.0.1:{server.server_port}"
    return server


if __name__ == "__main__":
    server = make_server(int(sys.argv[1]) if len(sys.argv) > 1 else 8642, verbose=True)
    print(f"Practice API running at {server.url} (press Ctrl + C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
