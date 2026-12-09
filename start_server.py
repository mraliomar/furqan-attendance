from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import os

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)
address = ("127.0.0.1", 8000)
print(f"Furqan Attendance demo: http://localhost:{address[1]}")
print("Press Ctrl+C to stop the server.")
ThreadingHTTPServer(address, SimpleHTTPRequestHandler).serve_forever()
