---
titulo: Paleta para piezas gráficas — Ánfora
estado: POR VALIDAR
ambito: Imágenes de redes creadas con el kit de piezas de marca
dominio: marca-y-comunicacion
fuente: "SRC-0001; 06-marketing/brand/identidad-visual.md"
ultima_actualizacion: 2026-12-05
---

# Paleta de colores

Colores del manual de marca ([identidad visual](../../brand/identidad-visual.md)). Los mismos valores van como variables en `assets/marca.css`.

| Variable CSS | Nombre | Código | Uso en las piezas | Restricciones |
|---|---|---|---|---|
| `--color-principal` | Noche | `#0A0A0F` | Fondo de láminas oscuras (portadas), círculos de la lista numerada | Fondo principal según el manual |
| `--color-secundario` | Terracota | `#C4633A` | Etiquetas sobre fondo claro | — |
| `--color-acento` | Terracota | `#C4633A` | Una sola palabra o frase destacada por lámina | — |
| `--color-dorado` | Dorado | `#D4A96A` | Detalles y énfasis sobre fondo Noche | `[RECOMENDACIÓN]` No usarlo para texto sobre Pergamino: el contraste es bajo |
| `--color-texto` | Noche | `#0A0A0F` | Texto sobre fondos claros | — |
| `--color-texto-suave` | Noche al 72 % | `rgba(10,10,15,.72)` | Bajadas, notas y descargo | `[RECOMENDACIÓN]` Se usa en lugar de Ceniza porque Ceniza sobre Pergamino no se lee bien en textos pequeños |
| `--color-fondo-claro` | Pergamino | `#F2EDE4` | Fondo claro | — |
| `--color-blanco` | Pergamino | `#F2EDE4` | Texto sobre Noche y fondo de tarjetas | La marca no define blanco puro |
| `--color-ceniza` | Ceniza | `#9A9590` | Neutro: líneas y detalles decorativos | — |

## Pendientes

- **Color del logo.** El logo es `#DF6334`, más vivo que el Terracota del manual (`#C4633A`). `[POR VALIDAR]` Cuál es el oficial.
- **Proporciones de color en una pieza:** POR DEFINIR.
- **Degradados y sombras:** POR DEFINIR. Las plantillas usan una sombra suave en las tarjetas.
- **Mapeo de roles** (qué color hace de "secundario" y de "acento"): `[RECOMENDACIÓN]` hecho para este kit, pendiente de aprobación.
