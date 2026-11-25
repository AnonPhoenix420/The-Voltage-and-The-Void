from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler

server = ThreadingHTTPServer(("127.0.0.1", 8080), SimpleHTTPRequestHandler)
print("Running at http://localhost:8080")
server.serve_forever()
