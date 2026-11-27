import http.server
import socketserver
import socket
import platform

PORT = 8000

html_content = f"""<!DOCTYPE html>
<html>
<head>
    <title>My Simple Webserver</title>
</head>
<body>
    <h1>Name: Adhithi S</h1>
    <h1>Registration Number: 26015384</h1>
    <h1>My Simple Webserver</h1>
    <h2>Laptop Specifications</h2>
    <p>Operating System: {platform.system()}</p>
    <p>Computer Name: {socket.gethostname()}</p>
    <p>My webserver is working successfully!</p>
</body>
</html>"""

class MyHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(html_content.encode("utf-8"))

with socketserver.TCPServer(("", PORT), MyHandler) as server:
    print("Server started at http://localhost:8000")
    print("Operating System:", platform.system())
    print("Computer Name:", socket.gethostname())
    server.serve_forever()