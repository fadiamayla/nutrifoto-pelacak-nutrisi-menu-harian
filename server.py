"""
Server lokal ringan untuk menjalankan NutriFoto (tanpa perlu Node.js/npm).
Jalankan: python server.py
Lalu buka: http://localhost:8080
"""
import functools
import http.server
import mimetypes
import os
import socketserver
import sys

PORT = int(os.environ.get("PORT", 8080))
DIRECTORY = os.path.dirname(os.path.abspath(__file__))

mimetypes.add_type("application/javascript", ".js")
mimetypes.add_type("application/manifest+json", ".json")
mimetypes.add_type("image/svg+xml", ".svg")


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


def main():
    handler = functools.partial(QuietHandler, directory=DIRECTORY)
    socketserver.TCPServer.allow_reuse_address = True
    try:
        with socketserver.TCPServer(("127.0.0.1", PORT), handler) as httpd:
            print(f"NutriFoto berjalan di http://localhost:{PORT}")
            print("Tekan Ctrl+C untuk menghentikan server.")
            httpd.serve_forever()
    except OSError as exc:
        print(f"Gagal membuka port {PORT}: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
