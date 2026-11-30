import http.server
import json
import os
import socketserver

PORT = 8000
JSON_PATH = os.path.join("Repository", "DFE_08.json")

# 1. Vérification et assainissement du fichier JSON sur le disque
if os.path.exists(JSON_PATH):
  try:
    with open(JSON_PATH, "r", encoding="utf-8-sig", errors="ignore") as f:
      data = json.load(f)
    with open(JSON_PATH, "w", encoding="utf-8") as f:
      json.dump(data, f, indent=2)
    print(
        f"[SUCCES] Le fichier {JSON_PATH} a ete verifie et nettoye en UTF-8 !"
    )
  except Exception as e:
    print(
        f"[ATTENTION] Impossible de parser {JSON_PATH} avec Python : {e}"
    )
else:
  print(
      f"[INFO] Fichier non trouve a {JSON_PATH}. Verifiez que le script est"
      " bien lance depuis le dossier 'Scene'."
  )


# 2. Serveur avec CORS + PNA + Anti-Cache strict
class StrictRequestHandler(http.server.SimpleHTTPRequestHandler):

  def end_headers(self):
    self.send_header("Access-Control-Allow-Origin", "*")
    self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS, HEAD")
    self.send_header(
        "Access-Control-Allow-Headers",
        "X-Requested-With, Content-Type, Access-Control-Request-Private-Network",
    )
    self.send_header("Access-Control-Allow-Private-Network", "true")

    # Force le navigateur à TOUJOURS recharger le fichier sans utiliser le cache
    self.send_header(
        "Cache-Control", "no-store, no-cache, must-revalidate, max-age=0"
    )
    self.send_header("Pragma", "no-cache")
    self.send_header("Expires", "0")
    super().end_headers()

  def do_OPTIONS(self):
    self.send_response(200, "ok")
    self.end_headers()


socketserver.TCPServer.allow_reuse_address = True

print(f"Serveur actif sur http://localhost:{PORT}")
print("Appuyez sur Ctrl+C pour arreter.")

with socketserver.TCPServer(("", PORT), StrictRequestHandler) as httpd:
  try:
    httpd.serve_forever()
  except KeyboardInterrupt:
    print("\nArret du serveur.")