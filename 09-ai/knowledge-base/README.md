---
titulo: Base de conocimiento de Laura (RAG)
estado: CONFIRMADO
ambito: 09-ai/knowledge-base/
dominio: tecnologia-seguridad
fuente: "DEC-0007"
ultima_actualizacion: 2026-12-06
---

# Base de conocimiento de Laura

Aquí vive todo lo que Laura, la asistente de WhatsApp, puede responderle a un lead sobre Anfora Arquitectura Financiera. Esta carpeta es la **fuente de verdad**: n8n copia su contenido a pgvector, y Laura lo consulta desde ahí. Diseño completo en [`DISENO-RAG.md`](../../10-projects/whatsapp-ia-triage-leads/DISENO-RAG.md).

## Reglas

1. **Solo contenido público.** Este repositorio es público. Aquí va únicamente lo que se le diría a un lead. Nunca precios internos, comisiones, datos de clientes ni procesos internos sensibles.
2. **Laura solo ve lo `CONFIRMADO`** y solo desde la rama `main`. Los borradores (`POR VALIDAR`) se escriben y revisan aquí, pero no llegan a Laura hasta que la dirección los apruebe y se fusionen a `main`.
3. **Un archivo por asunto**, creado desde [`KB_TEMPLATE.md`](KB_TEMPLATE.md), con un `id` `KB-XXXX` secuencial que nunca se reutiliza.
4. **Cada sección `##` es una pregunta o un tema**, con una respuesta corta que se entienda sola. Cada sección se convierte en un fragmento independiente para la búsqueda.
5. **No se inventa.** Si algo no está confirmado, no se escribe como cierto (`CLAUDE.md`, principios de trabajo).
6. **Nada se borra:** lo que deja de estar vigente pasa a `HISTÓRICO`, y la sincronización lo saca del índice.

## Carpetas

| Carpeta | Qué contiene |
|---|---|
| `empresa/` | Quiénes somos, dónde atendemos, cómo contactarnos |
| `servicios/` | Qué ofrecemos, explicado de forma general |
| `asesoria/` | Cómo funciona la asesoría gratuita: duración, modalidad, qué esperar |
| `preguntas-frecuentes/` | Dudas típicas de los leads, con la respuesta aprobada |
| `limites/` | Lo que Laura no debe decir y cómo responder en su lugar. Manda sobre todo lo demás |

## Cómo se agrega o cambia contenido

1. Crear o editar el documento en una rama de trabajo, con estado `POR VALIDAR`.
2. Abrir un pull request y pedir revisión. El equipo escribe y la **dirección aprueba** ([`DEC-0007`](../../00-governance/decisions/DEC-0007-rag-desde-github.md)).
3. Cuando se aprueba: pasar a `CONFIRMADO`, actualizar `ultima_revision` y fusionar a `main`.
4. La sincronización de n8n actualiza el índice de Laura: con el aviso de GitHub, cada noche o a mano. Está construida y todavía sin activar.

## Registro de documentos

| ID | Título | Carpeta | Estado |
|---|---|---|---|
| `KB-0001` | [Quiénes somos](empresa/quienes-somos.md) | `empresa/` | CONFIRMADO |
| `KB-0002` | [En qué te podemos ayudar](servicios/en-que-te-podemos-ayudar.md) | `servicios/` | CONFIRMADO |
| `KB-0003` | [Cómo funciona la asesoría](asesoria/como-funciona-la-asesoria.md) | `asesoria/` | CONFIRMADO |
| `KB-0004` | [Dudas frecuentes de los leads](preguntas-frecuentes/dudas-frecuentes.md) | `preguntas-frecuentes/` | CONFIRMADO |
| `KB-0005` | [Lo que Laura no debe decir](limites/lo-que-laura-no-debe-decir.md) | `limites/` | CONFIRMADO |

Redactados el 2026-12-06 a partir de la información de la empresa en `01-company/`, `02-business/` y `06-marketing/`, y actualizados con las respuestas de la dirección del mismo día. La dirección los aprobó como `CONFIRMADO` el 2026-12-06.
