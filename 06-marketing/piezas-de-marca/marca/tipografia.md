---
titulo: Tipografía para piezas gráficas — Ánfora
estado: POR VALIDAR
ambito: Imágenes de redes creadas con el kit de piezas de marca
dominio: marca-y-comunicacion
fuente: "SRC-0001; 06-marketing/brand/identidad-visual.md"
ultima_actualizacion: 2026-12-05
---

# Tipografía

Fuentes del manual de marca ([identidad visual](../../brand/identidad-visual.md)).

| Variable CSS | Fuente | Pesos | Uso |
|---|---|---|---|
| `--fuente-titulos` | Playfair Display | Regular (400) e Italic | Títulos y cifras grandes; la itálica, para el énfasis y los taglines |
| `--fuente-texto` | DM Sans | Light (300) y Medium (500) | Light para texto corrido, notas y descargo; Medium en mayúsculas con espaciado amplio para etiquetas |

`assets/marca.css` y `plantilla-pieza/fuentes/pieza.css` ya aplican estos pesos: títulos en Playfair Regular, énfasis en Playfair Italic, texto en DM Sans Light y etiquetas en DM Sans Medium.

## Archivos

- **Archivos en `assets/fuentes/`:**
  - `PlayfairDisplay.ttf`
  - `PlayfairDisplay-Italic.ttf`
  - `DMSans.ttf`

  Son las versiones variables del repositorio oficial de Google Fonts (`github.com/google/fonts`, carpetas `ofl/playfairdisplay` y `ofl/dmsans`), descargadas el 2026-12-05.
- **Licencia:** SIL Open Font License 1.1 para las dos familias, que permite usarlas en imágenes. Los textos de la licencia están junto a las fuentes (`OFL-PlayfairDisplay.txt`, `OFL-DMSans.txt`) y deben acompañarlas si se redistribuyen.

## Tamaños de referencia (feed 1080 × 1350)

Valores de partida del kit, sin definición propia de la marca:

- **Título:** 84 px (portada: 104 px).
- **Texto:** 32 px; nunca menos de 22 px.
- **Descargo:** 21 px.
