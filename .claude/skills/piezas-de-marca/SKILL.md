---
name: piezas-de-marca
description: Crear imágenes de marca de Ánfora para redes (publicación de feed, historia, carrusel, cuadrado, banner) como HTML renderizado a PNG con Chrome o Edge, siguiendo la marca documentada en 06-marketing/piezas-de-marca/marca/. Usar cuando se pida una imagen, pieza, post, historia, carrusel o arte para redes de Ánfora.
---

# Piezas de marca

Las imágenes se hacen como páginas HTML con la marca de Ánfora y se convierten en PNG con Chrome (o Edge) headless al tamaño exacto. Así el logo, las fuentes y los textos legales son reales y se pueden corregir sin rehacer la imagen.

El kit vive en `06-marketing/piezas-de-marca/` (en adelante, `KIT/`). Todas las rutas de esta skill son relativas a la raíz del repositorio.

## 1. Antes de diseñar

1. **Lee la marca.**
   - Primero `KIT/marca/README.md`.
   - Según la pieza: `paleta.md`, `tipografia.md`, `logo.md`, `tono-y-reglas.md` y `formatos.md`.
   - La fuente oficial de la marca está en `06-marketing/brand/`. Si encuentras diferencias entre los dos, avisa y no elijas por tu cuenta.
2. **Si falta algo, no lo inventes.** Si `KIT/marca/` tiene campos marcados `POR DEFINIR` o `POR VALIDAR` que la pieza necesita, dilo y pregunta. No inventes colores, fuentes ni reglas. Lo más probable es que falten:
   - el descargo legal;
   - la versión del logo para fondo oscuro;
   - la decisión entre tú, vos o usted.
3. **Propón el texto primero.** Presenta el copy en una tabla con sus partes (etiqueta, título, bajada, datos, cierre, descargo) y espera la aprobación antes de armar la imagen. Respeta [voz y tono](../../../06-marketing/brand/voz-y-tono.md) y la [estrategia de contenido](../../../06-marketing/content/estrategia-de-contenido.md).
4. **No inventes datos del negocio.**
   - Precios, plazos, condiciones, coberturas, cifras y promesas deben venir de quien pide la pieza o de un documento del repositorio, como `02-business/services/portafolio-metlife.md`.
   - Nunca prometas rentabilidad.
   - Lo dudoso se pregunta o se anota como POR VALIDAR.

## 2. Armar la pieza

1. **Crea la carpeta.** Usa `python 06-marketing/piezas-de-marca/herramientas/nueva_pieza.py "<nombre>" --formato <feed|historia|cuadrado|horizontal> [--laminas N]`. Crea `KIT/contenido/<nombre>/` con:
   - el HTML base;
   - `piezas.json`;
   - `render.py`;
   - la copia de `KIT/marca/assets`;
   - `texto-y-pendientes.md`.
2. **Edita el HTML** en `fuentes/`:
   - **Estilos:** colores y fuentes siempre con las variables de `assets/marca.css` (`var(--color-...)`, `var(--fuente-...)`). Nada de colores sueltos que no estén en la paleta.
   - **Márgenes y zonas seguras:** los de `formatos.md`. En historias, los textos importantes van fuera de las zonas que tapa la aplicación.
   - **Logo:** solo `<img>` con el archivo de `assets/logos/`, en la versión que `logo.md` permite sobre ese fondo. Hoy solo existe `logo-positivo.png`, para fondos claros: no lo pongas sobre Noche mientras eso siga POR VALIDAR.
   - **Descargo legal:** si `tono-y-reglas.md` lo exige, va como texto real.
   - **Fotos:** en `fuentes/assets/fotos/`. Si son generadas con IA, cumple lo que diga `tono-y-reglas.md` sobre personas generadas.
3. **En un carrusel:**
   - una lámina por archivo (`lamina-1.html`, `lamina-2.html`…), todas con la misma retícula;
   - la primera engancha, las del medio desarrollan y la última cierra con el logo y el descargo.
4. **Renderiza** con `python "06-marketing/piezas-de-marca/contenido/<nombre>/fuentes/herramientas/render.py"`.
   - Necesita Pillow (`pip install pillow`) y Chrome o Edge.
   - El script comprueba el tamaño de cada PNG.
   - Avisa si faltan el logo o los archivos de fuentes.

## 3. Revisar antes de entregar

- **Mira la imagen.** Abre el PNG y revisa:
  - que no haya textos cortados ni encimados;
  - que no haya títulos partidos en un renglón de más;
  - que los elementos no se toquen;
  - que las fuentes sean Playfair Display y DM Sans, no una sustituta.
- **Contrasta con la marca:** colores de la paleta, logo en la versión correcta, un solo énfasis por lámina.
- **Corrige y renderiza de nuevo** hasta que quede limpia. Después muéstrala.

## 4. Dejar registro

Actualiza `KIT/contenido/<nombre>/texto-y-pendientes.md` con:

- el texto aprobado y quién lo aprobó, con su fecha;
- las decisiones de diseño, sobre todo las excepciones a la marca que pidió alguien;
- los pendientes (POR VALIDAR): datos sin confirmar, riesgos y vigencia de la pieza.

## Reglas fijas

- El logo, el descriptor y el descargo nunca los dibuja una IA.
- No se copian marcas, textos ni reglas de otras empresas.
- Las condiciones de producto no se presentan como propias de Ánfora: rigen los clausulados de MetLife.
- No se publica ni se envía nada: la pieza se entrega a la persona que la pidió.
