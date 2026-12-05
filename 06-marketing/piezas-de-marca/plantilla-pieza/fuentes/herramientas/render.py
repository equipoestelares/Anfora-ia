"""Renderiza las piezas de fuentes/piezas.json a PNG con Chrome (o Edge) headless.

Uso: python fuentes/herramientas/render.py
Cada entrada de piezas.json: {"html": "pieza.html", "salida": "nombre.png", "ancho": 1080, "alto": 1350}
Los PNG quedan en la carpeta de la pieza (la que contiene fuentes/).
"""
import json, os, subprocess, sys
from pathlib import Path
from PIL import Image

fuentes = Path(__file__).resolve().parent.parent
carpeta = fuentes.parent

CANDIDATOS = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser",
]
navegador = next((p for p in CANDIDATOS if os.path.exists(p)), None)
if not navegador:
    sys.exit("No encontré Chrome ni Edge. Instala Google Chrome o agrega su ruta a CANDIDATOS.")

# Avisos que no detienen el render, pero impiden entregar la pieza
assets = fuentes / "assets"
if not any((assets / "logos").glob("logo-*.*")):
    print("AVISO: falta el logo en fuentes/assets/logos/. La pieza mostrará el recuadro «LOGO».")
if not [f for f in (assets / "fuentes").glob("*") if f.suffix.lower() in (".woff2", ".woff", ".ttf", ".otf")]:
    print("AVISO: no hay archivos de fuentes en fuentes/assets/fuentes/. Chrome usará fuentes de respaldo.")

piezas = json.loads((fuentes / "piezas.json").read_text(encoding="utf-8"))
for p in piezas:
    html, salida = fuentes / p["html"], carpeta / p["salida"]
    ancho, alto = int(p["ancho"]), int(p["alto"])
    subprocess.run([navegador, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    "--allow-file-access-from-files", f"--window-size={ancho},{alto}",
                    "--virtual-time-budget=10000", "--screenshot=" + str(salida), html.as_uri()],
                   capture_output=True, timeout=120)
    if not salida.exists():
        sys.exit(f"Chrome no generó {salida.name}.")
    img = Image.open(salida).convert("RGB")
    if img.size != (ancho, alto):
        sys.exit(f"{salida.name} salió de {img.size}, se esperaba {(ancho, alto)}.")
    img.save(salida)
    print("ok", salida.name, img.size)
