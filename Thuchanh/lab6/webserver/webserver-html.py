from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from os import getenv

PORT = int(getenv("LAB6_PORT", "8080"))
BASE = Path(__file__).resolve().parent
PAGES = {
    "/": "index.html",
    "/admin": "admin.html"
}


class LabHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        filename = PAGES.get(self.path)
        if filename and (BASE / filename).is_file():
            body = (BASE / filename).read_bytes()
            status = 200
        else:
            body = b"<h1>404 - Page not found</h1>"
            status = 404
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    with HTTPServer(("127.0.0.1", PORT), LabHandler) as server:
        print(f"Server listening: http://127.0.0.1:{PORT}", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("Server stopped.")