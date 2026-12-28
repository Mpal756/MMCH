import http.server
import os
import posixpath
import socketserver
import urllib.parse

PROJECT_ROOT = r"C:\Users\MEGHDIP\Desktop\New folder (2)"
PUBLIC_DIR = os.path.join(PROJECT_ROOT, "public")
PORT = 3000


class ViteLikeHandler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        path = path.split("?", 1)[0].split("#", 1)[0]
        path = posixpath.normpath(urllib.parse.unquote(path))
        words = [w for w in path.split("/") if w and w not in (os.curdir, os.pardir)]

        if not words:
            return os.path.join(PROJECT_ROOT, "index.html")

        public_candidate = os.path.join(PUBLIC_DIR, *words)
        if os.path.exists(public_candidate):
            return public_candidate

        root_candidate = os.path.join(PROJECT_ROOT, *words)
        if os.path.exists(root_candidate):
            return root_candidate

        return public_candidate

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


if __name__ == "__main__":
    socketserver.ThreadingTCPServer.allow_reuse_address = True
    with socketserver.ThreadingTCPServer(("127.0.0.1", PORT), ViteLikeHandler) as httpd:
        print(f"Serving MMCH Cooperative Accounting at http://localhost:{PORT}", flush=True)
        httpd.serve_forever()
