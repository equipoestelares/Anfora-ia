---
titulo: Gestión de Fuentes — Anfora AI
estado: POR VALIDAR
version: "0.1"
ambito: 90-sources/ y su relación con el resto del repositorio
dominio: gobierno-del-conocimiento
fuente: "Desarrollo de KNOWLEDGE_GOVERNANCE.md, secciones 2, 6, 7 y 9"
ultima_actualizacion: 2026-12-05
---

# Gestión de Fuentes — Anfora AI

Prevalece `CLAUDE.md`, después `KNOWLEDGE_GOVERNANCE.md`.

## 1. Propósito

Registrar, clasificar y trazar las fuentes del conocimiento para que cualquier afirmación pueda rastrearse hasta su origen, se sepa qué fuentes están revisadas y el repositorio no se convierta en un archivo documental paralelo.

## 2. Ciclo de vida

1. **Identificación** del material.
2. **Registro:** fila en `90-sources/SOURCES_INDEX.md` con un `SRC-XXXX` nuevo. Si lo amerita, archivo individual `SRC-XXXX-titulo.md` desde `SOURCE_TEMPLATE.md`.
3. **Revisión:** queda `POR VALIDAR` hasta evaluar vigencia y aplicabilidad.
4. **Confirmación o descarte** según la autoridad de `KNOWLEDGE_GOVERNANCE.md`.
5. **Uso:** si está `CONFIRMADO`, se cita como `fuente: SRC-XXXX`.
6. **Baja:** pasa a `HISTÓRICO`; el registro nunca se elimina.

## 3. Nomenclatura

`SRC-XXXX`, cuatro dígitos, secuencial, nunca se reutiliza. `SRC-0000` queda reservado como ejemplo. Archivo individual: `SRC-XXXX-titulo-en-kebab-case.md`. Numeración plana, sin dividir por país ni dominio.

## 4. Estados de una fuente

| Estado | Significado |
|---|---|
| **CONFIRMADO** | Revisada, vigente y citable. |
| **POR VALIDAR** | Registrada, sin confirmar. Estado por defecto. |
| **HISTÓRICO** | Ya no se usa como referencia; se conserva por trazabilidad. |

`PLANIFICADO` y `RECOMENDACIÓN` no aplican a fuentes: una fuente ya existe y no es una propuesta.

## 5. Clasificación

* **Tipo:** `documento`, `comunicacion`, `conversacion`, `exportacion-sistema`, `multimedia`, `publicacion-externa`, `otro`.
* **Origen:** `interna` o `externa`.
* **Dominio:** opcional, los de `KNOWLEDGE_GOVERNANCE.md`.
* **País o ámbito:** explícito. Nunca se asume que una fuente de un país aplica a otro.

Un campo desconocido se marca `por-determinar`; no se adivina.

## 6. Fuentes internas y externas

* **Internas:** el origen interno no exime de los criterios de confirmación.
* **Externas:** identificar emisor, fecha y jurisdicción. Las de dominios especializados necesitan validación del responsable antes de sostener conocimiento `CONFIRMADO`.

## 7. Fuentes parcialmente vigentes

Se registran una sola vez. Las observaciones indican qué partes siguen vigentes. Pasan a `HISTÓRICO` solo cuando ninguna parte es utilizable.

## 8. Contradicciones entre fuentes

No elegir por fecha. Anotar la contradicción en ambas (`SRC-XXXX` ↔ `SRC-YYYY`), dejarlas `POR VALIDAR`, escalar al responsable del dominio y pasar a `HISTÓRICO` la que no prevalezca, con el motivo.

## 9. Trazabilidad

El conocimiento cita su fuente (`fuente: SRC-XXXX`). Un mismo `SRC` puede servir a muchos documentos. No es obligatorio mantener la lista inversa.

## 10. Almacenamiento

* **En GitHub:** el registro y, opcionalmente, un archivo de metadatos. No el archivo original.
* **En el repositorio documental operativo (por definir: Drive, SharePoint…):** el archivo real.
* `ubicacion_original` (obligatorio) dice dónde vive el archivo real; `ubicacion_repositorio` solo apunta al archivo de metadatos.
* Los artefactos técnicos propios (prompts, código, configuraciones) no son fuentes: viven en su carpeta temática.

## 11. Fuentes sensibles

El contenido sensible nunca se copia, ni resumido. Se puede registrar la existencia de la fuente con `sensible: si`, sin `ubicacion_repositorio` y con una `ubicacion_original` que no exponga datos. Ante la duda, se trata como sensible.

## 12. Paso a HISTÓRICO

Cuando se reemplaza, pierde validez formal, se retracta, pierde una contradicción o ya no sostiene ningún conocimiento vigente.

## 13. Sin duplicados

Antes de registrar, buscar en el índice. Un mismo archivo tiene un solo `SRC-XXXX`. No se sube copia "por si acaso".

## 14. Subcarpetas

`validated/` (CONFIRMADO), `pending-review/` (POR VALIDAR), `historical/` (HISTÓRICO). Al cambiar de estado, el archivo individual se mueve y se actualiza su frontmatter.
