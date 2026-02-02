import http.server

class MyHandler(http.server.BaseHTTPRequestHandler):

    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()
        self.wfile.write(b"Hello from Effective Mobile!")

server = http.server.HTTPServer(("0.0.0.0", 8080), MyHandler)

try:
    print("server starting...")
    server.serve_forever()
except KeyboardInterrupt:
    print("server stopping...")
    server.server_close()
