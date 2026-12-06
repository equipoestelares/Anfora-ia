---
titulo: Estándar de identificadores y nombres — Anfora AI
estado: POR VALIDAR
ambito: Todo el repositorio
dominio: gobierno-del-conocimiento
fuente: "Plantilla inicial"
ultima_actualizacion: 2026-12-05
---

# Estándar de identificadores y nombres

## Identificadores

| Prefijo | Qué identifica | Dónde vive |
|---|---|---|
| `DEC-XXXX` | Decisión | `00-governance/decisions/DEC-XXXX-titulo.md` |
| `SRC-XXXX` | Fuente | `90-sources/SOURCES_INDEX.md` y, si aplica, `90-sources/<estado>/SRC-XXXX-titulo.md` |
| `PROJ-XXXX` | Proyecto | `10-projects/<slug>/` |
| `WF-XXXX` | Workflow o automatización | `04-technology/workflows/WF-XXXX-titulo.md` |
| `KB-XXXX` | Documento de la base de conocimiento de Laura (`DEC-0007`) | `09-ai/knowledge-base/<tema>/<titulo>.md` |

Reglas comunes:

* Cuatro dígitos con ceros a la izquierda, secuenciales.
* Nunca se reutilizan, aunque el elemento pase a `HISTÓRICO`.
* Numeración plana, sin dividir por país ni por área.

## Nombres de archivo

* `kebab-case`, minúsculas, sin tildes ni caracteres especiales.
* Prohibidos `final`, `final2`, `nuevo`, `prueba`, `version-definitiva`.
* Los documentos de gobierno en mayúsculas (`KNOWLEDGE_GOVERNANCE.md`) para distinguirlos.

## Nombres de workflows

[POR VALIDAR] Patrón pendiente de definir en la herramienta de automatización, por ejemplo `WF-XXXX | AREA | PAIS | objeto | acción`.

## Ramas de git

Una rama por frente de trabajo, con nombre que lo diga (`equipo-comercial`, `proj-0001-agente-ventas`). Nunca se trabaja en `main`.
