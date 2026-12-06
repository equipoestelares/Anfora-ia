"""Crea la carpeta de una pieza nueva a partir de plantilla-pieza/ y de la marca (marca/assets).

Uso:
  python herramientas/nueva_pieza.py "Nombre de la pieza" --formato feed
  python herramientas/nueva_pieza.py "Nombre del carrusel" --formato feed --laminas 5
Opciones: --formato feed|historia|cuadrado|horizontal  --laminas N (2 a 10)  --destino CARPETA (por defecto contenido/)
"""
import argparse, json, shutil, sys, unicodedata, re
from pathlib import Path

kit = Path(__file__).resolve().parent.parent
plantilla = kit / "plantilla-pieza"

# ancho, alto, zona segura arriba, zona segura abajo, margen (marca/formatos.md)
FORMATOS = {
    "feed": (1080, 1350, 0, 0, 72),
    "historia": (1080, 1920, 250 - 72, 450 - 72, 72),
    "cuadrado": (1080, 1080, 0, 0, 72),
    "horizontal": (1920, 1080, 0, 0, 96),
}

def slug(texto):
    t = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")

a = argparse.ArgumentParser()
a.add_argument("nombre")
a.add_argument("--formato", choices=FORMATOS, default="feed")
a.add_argument("--laminas", type=int, default=1)
a.add_argument("--destino", default=str(kit / "contenido"))
args = a.parse_args()
if not 1 <= args.laminas <= 10:
    sys.exit("--laminas va de 1 a 10 (1 = pieza única; 2 o más = carrusel).")

ancho, alto, seg_arriba, seg_abajo, margen = FORMATOS[args.formato]
carpeta = Path(args.destino) / args.nombre
if carpeta.exists():
    sys.exit(f"Ya existe {carpeta}. Elige otro nombre.")
fuentes = carpeta / "fuentes"
(fuentes / "herramientas").mkdir(parents=True)

# Marca (copia: la pieza queda congelada aunque la marca cambie después) y estructura
shutil.copytree(kit / "marca" / "assets", fuentes / "assets")
(fuentes / "assets" / "fotos").mkdir(exist_ok=True)
shutil.copy(plantilla / "fuentes" / "pieza.css", fuentes / "pieza.css")
shutil.copy(plantilla / "fuentes" / "herramientas" / "render.py", fuentes / "herramientas" / "render.py")

variables = (f"--ancho:{ancho}px;--alto:{alto}px;--margen:{margen}px;"
             f"--seguro-arriba:{seg_arriba}px;--seguro-abajo:{seg_abajo}px")
base = slug(args.nombre)

def escribir(origen, destino, titulo, lamina=""):
    s = (plantilla / "fuentes" / origen).read_text(encoding="utf-8")
    s = s.replace("{{VARIABLES}}", variables).replace("{{TITULO}}", titulo).replace("{{LAMINA}}", lamina)
    (fuentes / destino).write_text(s, encoding="utf-8")

piezas = []
if args.laminas == 1:
    escribir("pieza.html", "pieza.html", base)
    piezas.append({"html": "pieza.html", "salida": f"{base}.png", "ancho": ancho, "alto": alto})
else:
    n = args.laminas
    for i in range(1, n + 1):
        origen = "lamina-portada.html" if i == 1 else "lamina-cierre.html" if i == n else "lamina-desarrollo.html"
        html = f"lamina-{i}.html"
        escribir(origen, html, f"{base}-{i}", f"{i}/{n}")
        piezas.append({"html": html, "salida": f"{base}-{i}.png", "ancho": ancho, "alto": alto})
(fuentes / "piezas.json").write_text(json.dumps(piezas, ensure_ascii=False, indent=2), encoding="utf-8")

t = (plantilla / "texto-y-pendientes.md").read_text(encoding="utf-8")
t = (t.replace("{{TITULO}}", args.nombre)
      .replace("{{SALIDAS}}", ", ".join(f"`{p['salida']}`" for p in piezas))
      .replace("{{FORMATO}}", f"{args.formato}, {ancho} × {alto}" + (f", carrusel de {args.laminas} láminas" if args.laminas > 1 else "")))
(carpeta / "texto-y-pendientes.md").write_text(t, encoding="utf-8")

print(f"ok {carpeta}")
print(f"Renderizar: python \"{fuentes / 'herramientas' / 'render.py'}\"")
