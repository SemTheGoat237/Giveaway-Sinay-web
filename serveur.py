import http.server
import socketserver

PORT = 10000  # Render utilise souvent le port 10000

Handler = http.server.SimpleHTTPRequestHandler

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"Serveur lancé sur http://localhost:{PORT}")
    httpd.serve_forever()