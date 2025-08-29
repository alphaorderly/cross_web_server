import http.server
import socketserver
import os
import webbrowser
import threading
import time

PORT = 8000
INDEX_FILE = "index.html"

class CustomHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            self.path = f"/{INDEX_FILE}"
        return http.server.SimpleHTTPRequestHandler.do_GET(self)

def open_browser():
    time.sleep(1)  # Wait for server to start
    webbrowser.open(f"http://localhost:{PORT}")

def main():
    if not os.path.exists(INDEX_FILE):
        print(f"{INDEX_FILE} not found in current directory.")
        return
    handler = CustomHandler
    with socketserver.TCPServer(("", PORT), handler) as httpd:
        print(f"Serving at http://localhost:{PORT}")
        threading.Thread(target=open_browser, daemon=True).start()
        httpd.serve_forever()

if __name__ == "__main__":
    main()
