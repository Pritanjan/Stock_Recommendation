import http.server
import socketserver
import urllib.request
import sys

PORT = 3000
TARGET = "http://127.0.0.1:8000"

class ProxyHTTPRequestHandler(http.server.BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        # Keep logs quiet
        pass

    def do_GET(self):
        self.proxy_request("GET")

    def do_POST(self):
        self.proxy_request("POST")

    def do_PUT(self):
        self.proxy_request("PUT")

    def do_DELETE(self):
        self.proxy_request("DELETE")

    def proxy_request(self, method):
        url = f"{TARGET}{self.path}"
        content_length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(content_length) if content_length > 0 else None

        req_headers = {}
        for key, val in self.headers.items():
            if key.lower() not in ["host", "content-length"]:
                req_headers[key] = val

        try:
            req = urllib.request.Request(url, data=body, headers=req_headers, method=method)
            with urllib.request.urlopen(req, timeout=15) as res:
                self.send_response(res.status)
                for h_key, h_val in res.getheaders():
                    if h_key.lower() not in ["transfer-encoding", "content-length"]:
                        self.send_header(h_key, h_val)
                data = res.read()
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
        except urllib.error.HTTPError as e:
            self.send_response(e.code)
            self.end_headers()
            self.wfile.write(e.read())
        except Exception as e:
            self.send_response(502)
            self.send_header("Content-Type", "text/plain")
            self.end_headers()
            self.wfile.write(f"Connecting to AlphaPulse Backend on {TARGET}... Please refresh in a moment.".encode())

def run():
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("", PORT), ProxyHTTPRequestHandler) as httpd:
        print(f"AlphaPulse Port 3000 Bridge listening on port {PORT} -> forwarding to {TARGET}")
        sys.stdout.flush()
        httpd.serve_forever()

if __name__ == "__main__":
    run()
