"""Local preview server that behaves like GitHub Pages for clean URLs.

/services/seo  ->  serves services/seo.html

Run:  python serve.py [port]   (default 8417), then open http://localhost:8417
"""
import http.server
import os
import sys
from functools import partial

ROOT = os.path.dirname(os.path.abspath(__file__))


class CleanURLHandler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        local = super().translate_path(path)
        if not os.path.exists(local) and os.path.exists(local + ".html"):
            return local + ".html"
        return local


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8417
    handler = partial(CleanURLHandler, directory=ROOT)
    with http.server.ThreadingHTTPServer(("127.0.0.1", port), handler) as httpd:
        print(f"Serving Windfall at http://localhost:{port}")
        httpd.serve_forever()
