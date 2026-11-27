# EX01 Developing a Simple Webserver
## Date: 27.11.2026

## AIM:
To develop a simple webserver to serve html pages and display the Windows Specifications of your Laptop.

## DESIGN STEPS:
### Step 1: 
HTML content creation.

### Step 2:
Design of webserver workflow.

### Step 3:
Implementation using Python code.

### Step 4:
Import the necessary modules.

### Step 5:
Define a custom request handler.

### Step 6:
Start an HTTP server on a specific port.

### Step 7:
Run the Python script to serve web pages.

### Step 8:
Serve the HTML pages.

### Step 9:
Start the server script and check for errors.

### Step 10:
Open a browser and navigate to http://127.0.0.1:8000 (or the assigned port).

## PROGRAM:
'''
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
'''

## OUTPUT:
![alt text](<Screenshot 2026-11-27 214336.png>)

![alt text](<Screenshot 2026-11-27 214427.png>)

## RESULT:
The program for implementing simple webserver is executed successfully.
