---
titulo: Identidad visual — Ánfora
estado: POR VALIDAR
ambito: Piezas gráficas, redes, presentaciones y web de Ánfora
dominio: marca-y-comunicacion
fuente: "SRC-0001; SRC-0011"
ultima_actualizacion: 2026-12-05
---

# Identidad visual — Ánfora

## Logotipo (`SRC-0011`)

- **Símbolo:** una "A" mayúscula estilizada, de serifa alta. El trazo izquierdo es una forma curva en hoja o llama, que evoca el asa o la silueta de un ánfora.
- **Logotipo:** "ÁNFORA" en mayúsculas con serifa; la tilde de la Á es un trazo oblicuo.
- **Separador:** línea horizontal con una estrella de cuatro puntas en el centro.
- **Descriptor:** "ARQUITECTURA FINANCIERA" en sans serif, mayúsculas y con espaciado amplio.
- **Versiones disponibles:** con fondo Pergamino (`#F4EEE4`) y sin fondo (PNG transparente). Ambas en un solo color sobre fondo claro, a 4067×4037 px.
- **Ubicación:** los originales están en la carpeta del equipo, en `imagenes/`. La versión sin fondo está copiada en el repositorio, en [`06-marketing/piezas-de-marca/marca/assets/logos/logo-positivo.png`](../piezas-de-marca/marca/assets/logos/logo-positivo.png), para crear piezas.

[POR VALIDAR] **Color del logo frente a la paleta.** El trazo del logo es `#DF6334`, un naranja más vivo que el Terracota del manual (`#C4633A`). Hay que decidir cuál es el oficial y unificarlos.

[POR VALIDAR] No existe versión del logo para fondo oscuro (Noche), aunque el manual define Noche como fondo principal.

## Sistema de íconos de las destacadas

Nueve portadas con el mismo estilo: ícono lineal en Terracota sobre Pergamino, título en serif con espaciado amplio y la firma "ÁNFORA · ARQUITECTURA FINANCIERA".

| Destacada | Ícono |
|---|---|
| Nosotros | Ánfora griega |
| Blindaje patrimonial | Escudo con una casa |
| Retiro inteligente | Sol en el horizonte |
| Legado familiar | Árbol con raíces |
| Inversión | Rombo con gráfica ascendente |
| Blindaje empresarial | Dos eslabones entrelazados |
| Optimización tributaria | Balanza con una planta |
| Clientes | Globo de diálogo con estrella |
| Contáctanos | Sobre con avión de papel |

La portada horizontal combina el símbolo "A", un ánfora ilustrada, gráficas ascendentes y las líneas de especialidad sobre fondo Pergamino.

## Paleta de color

| Nombre | HEX | Rol |
|---|---|---|
| Noche | `#0A0A0F` | Fondo principal |
| Pergamino | `#F2EDE4` | Texto / claro |
| Terracota | `#C4633A` | Acento principal |
| Dorado | `#D4A96A` | Acento secundario |
| Ceniza | `#9A9590` | Neutro / muted |

La paleta remite al ánfora (barro cocido, terracota) y a lo valioso (dorado) sobre un fondo oscuro.

```css
:root {
  --anfora-noche: #0A0A0F;
  --anfora-pergamino: #F2EDE4;
  --anfora-terracota: #C4633A;
  --anfora-dorado: #D4A96A;
  --anfora-ceniza: #9A9590;
}
```

## Tipografía

| Uso | Fuente | Ejemplo del manual |
|---|---|---|
| Display (títulos) | Playfair Display Regular | "Protege lo que construiste." |
| Display itálica (énfasis y taglines) | Playfair Display Italic | "Donde se guarda lo que vale." |
| Cuerpo | DM Sans Light | Textos largos |
| UI / etiquetas | DM Sans Medium en versalitas, con espaciado amplio | `PENSIÓN · INVERSIÓN · PROTECCIÓN · EDUCACIÓN` |

Ambas familias están en Google Fonts.

## Recursos gráficos

- El emoji 🏺 acompaña la marca en el perfil de Instagram de referencia.
- La inicial **Á** se usa como avatar en la referencia de perfil.

## Piezas para redes

Las imágenes de redes se crean con el [kit de piezas de marca](../piezas-de-marca/LEEME.md). El kit traduce esta paleta y esta tipografía a variables CSS.

## Pendiente

- Manual de uso del logotipo: área de seguridad, tamaños mínimos y usos incorrectos.
- Contraste mínimo para accesibilidad: verificar Terracota y Ceniza sobre Noche en textos pequeños.
- Estilo fotográfico y de ilustración: no definido.
