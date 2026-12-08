from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlsplit


class HelloHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = urlsplit(self.path).path
        if path == "/live":
            message = "ok"
        else:
            message = "chao" if path == "/hola" else "Hola mundo"
        body = message.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8000), HelloHandler).serve_forever()
