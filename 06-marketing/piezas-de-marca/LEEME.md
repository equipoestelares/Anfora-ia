---
titulo: Kit de piezas de marca — Ánfora
estado: POR VALIDAR
ambito: Creación de imágenes para redes de Ánfora con Claude Code
dominio: marca-y-comunicacion
fuente: "Kit genérico kit-piezas-de-marca, adaptado con SRC-0001 y SRC-0011"
ultima_actualizacion: 2026-12-05
---

# Kit de piezas de marca

Sirve para crear imágenes de redes (feed, historia, carrusel, cuadrado) de Ánfora con Claude Code. Cada pieza es una página HTML con la marca, y Chrome o Edge la convierten en PNG al tamaño exacto.

`marca/` ya está llena con la marca de Ánfora a partir de [`06-marketing/brand/`](../brand/), que sigue siendo la fuente oficial. La skill que guía a Claude está en `.claude/skills/piezas-de-marca/`, en la raíz del repositorio.

## Qué necesitas en el computador

- Claude Code.
- Google Chrome o Microsoft Edge.
- Python 3 con Pillow: `pip install pillow`.

## Estado

| Elemento | Estado |
|---|---|
| Paleta y tipografía en `marca/assets/marca.css` | Lista |
| Logo para fondo claro | Listo (`marca/assets/logos/logo-positivo.png`) |
| Logo para fondo oscuro | No existe. POR VALIDAR |
| Archivos de fuentes (Playfair Display, DM Sans) | Listos, con su licencia OFL |
| Descargo legal | POR DEFINIR |
| Tú, vos o usted | POR VALIDAR |
| Quién aprueba las piezas | POR VALIDAR |

## Cómo pedir una pieza

Abre Claude Code en la raíz del repositorio y pídela, por ejemplo: «quiero un carrusel de 4 láminas sobre la brecha pensional». La skill `piezas-de-marca` guía el trabajo: primero el texto, después el diseño.

## Crear y renderizar una pieza a mano

Desde la raíz del repositorio:

```
python 06-marketing/piezas-de-marca/herramientas/nueva_pieza.py "Nombre de la pieza" --formato feed
python 06-marketing/piezas-de-marca/herramientas/nueva_pieza.py "Nombre del carrusel" --formato feed --laminas 4
python "06-marketing/piezas-de-marca/contenido/Nombre de la pieza/fuentes/herramientas/render.py"
```

Formatos disponibles: `feed` (1080 × 1350), `historia` (1080 × 1920), `cuadrado` (1080 × 1080) y `horizontal` (1920 × 1080).

Cada pieza queda en `contenido/<nombre>/`:

```
<nombre>/
  <nombre>.png               imagen final (o una por lámina)
  texto-y-pendientes.md      texto aprobado, decisiones y lo que falta validar
  fuentes/
    pieza.html               editable (o lamina-1.html, lamina-2.html…)
    piezas.json              qué HTML se renderiza, con qué nombre y tamaño
    assets/                  copia de marca/assets (logos, fuentes, marca.css) y fotos
    herramientas/render.py
```

## Reglas del método

- Primero se aprueba el texto y después se diseña.
- El logo, el descriptor y el descargo siempre salen de archivos reales o de texto. Nunca los dibuja una IA.
- No se inventan datos de la empresa (precios, plazos, promesas). Lo que no está confirmado se anota como POR VALIDAR en `texto-y-pendientes.md`.
- No se copian marcas, textos ni reglas de otra empresa.
- No se guardan en el repositorio fotos de clientes ni datos personales.
