from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            self.path = "/phantom-index.html"
        return super().do_GET()

ThreadingHTTPServer(("127.0.0.1", 8080), Handler).serve_forever()
