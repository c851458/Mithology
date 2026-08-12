"""Servidor local para Mitología Car.

Ejecuta: python3 codigo.py
Después abre http://localhost:8000 en el navegador.
"""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import os

os.chdir(Path(__file__).parent)
print("Mitología Car disponible en http://localhost:8000")
try:
    ThreadingHTTPServer(("127.0.0.1", 8000), SimpleHTTPRequestHandler).serve_forever()
except KeyboardInterrupt:
    print("\nServidor detenido.")
