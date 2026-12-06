---
id: PROJ-0002
titulo: Diseño del RAG de Laura y de la base de conocimiento
estado: CONFIRMADO
fase: EN DESARROLLO
dominio: tecnologia-seguridad
ambito: Cómo se estructura la base de conocimiento en GitHub, cómo se carga en pgvector, cómo se actualiza y cómo la consulta Laura
fuente: "Diseño de Claude Code, 2026-12-06, a pedido de la dirección; basado en DEC-0004 y DEC-0005"
ultima_actualizacion: 2026-12-06
---

# Diseño del RAG de Laura

> **Aprobado por la dirección el 2026-12-06** ([`DEC-0007`](../../00-governance/decisions/DEC-0007-rag-desde-github.md)): R1 a R6. En R3, el equipo escribe y la dirección aprueba. **Construido y publicado el 2026-12-06**: tablas, workflow Sincronizar KB y herramienta `consultar_informacion` en Laura. El repositorio sigue público por ahora; la credencial de GitHub y el paso a privado se harán después de cargar la base de conocimiento. Estado y pasos para activar en [`WORKFLOWS-N8N.md`](WORKFLOWS-N8N.md), sección 2.1.

## 1. Objetivo

Que Laura responda las dudas de los leads sobre Anfora con información **aprobada**, sin inventar. La regla de fondo:

> **GitHub es la única fuente de verdad del contenido. pgvector es solo una copia indexada, que se puede borrar y reconstruir en cualquier momento.**

Nadie edita el conocimiento directamente en la base de vectores ni en n8n. Todo cambio pasa por GitHub, con revisión y estados.

## 2. Vista general

```mermaid
flowchart LR
    A[Equipo escribe o edita<br/>un documento KB] --> B[Pull request<br/>en GitHub]
    B --> C{Revisión y<br/>aprobación}
    C -->|merge a main| D[Rama main<br/>fuente de verdad]
    D -->|aviso de GitHub<br/>+ revisión nocturna| E[n8n: workflow<br/>de sincronización]
    E -->|solo CONFIRMADO| F[Dividir por secciones<br/>+ embeddings OpenAI]
    F --> G[(pgvector<br/>kb_fragmentos)]
    H[Lead pregunta<br/>por WhatsApp] --> I[Laura]
    I -->|herramienta<br/>consultar_informacion| G
    G --> I
```

## 3. Estructura de la base de conocimiento en GitHub

**Ubicación:** [`09-ai/knowledge-base/`](../../09-ai/knowledge-base/README.md).

**Qué entra:** solo **información para el público**, lo que Laura puede decirle a un lead. El repositorio es público, así que aquí nunca van precios internos, comisiones, datos de clientes, procesos internos sensibles ni nada que no se diría en una conversación con un lead.

**Organización:** una carpeta por tema y **un archivo por asunto**.

```
09-ai/knowledge-base/
├── README.md                 ← reglas de la base de conocimiento
├── KB_TEMPLATE.md            ← plantilla de documento
├── empresa/                  ← quiénes somos, cobertura, contacto
├── servicios/                ← qué ofrecemos, en términos generales
├── asesoria/                 ← cómo funciona la asesoría gratuita
├── preguntas-frecuentes/     ← dudas típicas de los leads
└── limites/                  ← lo que Laura NO debe decir y cómo responder en su lugar
```

**Formato de cada documento** ([`KB_TEMPLATE.md`](../../09-ai/knowledge-base/KB_TEMPLATE.md)):
- Frontmatter con `id: KB-XXXX`, `estado`, `audiencia`, `etiquetas`, `vigencia`, `responsable` y `ultima_revision`.
- **Cada `##` es una pregunta o un tema**, con una respuesta corta y autocontenida: se tiene que entender sola, sin leer el resto del archivo. Esto es lo más importante para la calidad del RAG, porque cada sección se convierte en un fragmento independiente.
- Lenguaje como el que usaría Laura: claro, sin jerga y sin cifras que no estén aprobadas.

**Estados:** el RAG **solo carga documentos `CONFIRMADO`**. `POR VALIDAR` y `RECOMENDACIÓN` se pueden escribir y revisar en GitHub, pero Laura no los ve. Si un documento pasa a `HISTÓRICO`, sus fragmentos se borran del índice.

## 4. Carga en pgvector (ingesta)

| Aspecto | Propuesta | Por qué |
|---|---|---|
| Fragmentación | **Por sección `##`**, no por número de caracteres | Cada fragmento es una pregunta con su respuesta completa. Si una sección pasa de ~1.500 caracteres, se divide por párrafos |
| Contexto de cada fragmento | Se antepone "Documento › Sección" al texto | El buscador sabe de qué trata el fragmento aunque la respuesta no repita el tema |
| Embeddings | OpenAI ([`DEC-0004`](../../00-governance/decisions/DEC-0004-modelo-ia-openai.md)). [POR VALIDAR] modelo; candidato: `text-embedding-3-small` | Económico y suficiente para una base pequeña. Se confirma con la credencial al construir |
| Tabla | `kb_fragmentos` en el Postgres del agente ([`DEC-0005`](../../00-governance/decisions/DEC-0005-postgres-pgvector-para-el-agente.md)), con índice HNSW | Separada de la memoria y del buffer |
| Metadatos por fragmento | `kb_id`, `titulo`, `seccion`, `etiquetas`, `ruta`, `commit`, `hash` | Permite borrar y actualizar por documento, filtrar por tema y saber de qué versión viene cada respuesta |

## 5. Actualización del RAG

### 5.1 Cuándo se sincroniza

| Opción | Cómo funciona | Ventajas | Desventajas |
|---|---|---|---|
| **A. Aviso de GitHub + revisión nocturna (RECOMENDACIÓN)** | Un webhook de GitHub avisa a n8n en cada merge a `main`, y además una revisión diaria compara todo | Cambios en minutos, y la revisión nocturna corrige cualquier aviso perdido | Hay que configurar el webhook en GitHub con un secreto, guardado según `DEC-0002` |
| B. Solo revisión programada | n8n revisa GitHub cada noche (o cada hora) | Lo más simple: sin webhook | Un cambio tarda hasta el siguiente ciclo |
| C. Solo manual | Alguien pulsa "sincronizar" en n8n | Control total | Se olvida; el índice queda desactualizado |

**Solo se sincroniza la rama `main`.** Como a `main` solo llega lo que la dirección aprueba (`CLAUDE.md`, "Ramas de git"), Laura nunca ve borradores.

### 5.2 Cómo se sincroniza sin duplicar ni dejar basura

1. n8n lista los documentos de `09-ai/knowledge-base/` en `main` y calcula un **hash** de cada uno.
2. Lo compara con los hashes guardados en `kb_documentos`, una tabla de control de lo indexado:
   - **Documento nuevo o modificado y `CONFIRMADO`:** borra sus fragmentos anteriores por `kb_id` y carga los nuevos.
   - **Sin cambios:** no hace nada, así que no gasta en embeddings.
   - **Documento eliminado, `HISTÓRICO` o ya no `CONFIRMADO`:** borra sus fragmentos.
3. Guarda en `kb_documentos` el hash, el commit y la fecha.
4. Al terminar, envía un resumen a Telegram, por ejemplo: "KB sincronizada: 2 actualizados, 1 eliminado".
5. La **reconstrucción total** (vaciar todo y recargar) queda como botón manual, por si se cambia el modelo de embeddings.

## 6. Consulta por parte de Laura

- **Nueva herramienta `consultar_informacion`**: busca en `kb_fragmentos` los 4 fragmentos más parecidos a la pregunta.
- **Reglas que se agregan al prompt:**
  - Ante cualquier duda sobre Anfora, sus servicios o la asesoría, **primero** usar `consultar_informacion`.
  - Responder **solo** con lo que devuelva la herramienta, resumido en lenguaje de WhatsApp.
  - Si la herramienta no trae nada relevante: "Eso te lo explica mejor el asesor en la asesoría gratuita", sin inventar.
  - Lo que esté en `limites/` manda sobre cualquier otra respuesta.
- **Trazabilidad:** cada respuesta que use la base queda en la ejecución de n8n con los `kb_id` consultados, así se sabe de dónde salió.

## 7. Calidad: preguntas de prueba

- Un archivo en [`09-ai/evaluations/`](../../09-ai/evaluations/) con preguntas reales de leads y lo que se espera que responda Laura (o "no debe responder esto").
- Después de cada actualización importante de la base de conocimiento, se prueban esas preguntas y se revisan las respuestas.
- Las preguntas que Laura no sepa responder en las conversaciones reales se agregan a esa lista y se convierten en nuevo contenido.

## 8. Decisiones

| # | Decisión | Recomendación |
|---|---|---|
| R1 | Ubicación de la base de conocimiento | `09-ai/knowledge-base/`, con solo contenido público |
| R2 | Mecanismo de sincronización | Opción A: aviso de GitHub más revisión nocturna |
| R3 | Quién escribe y quién aprueba el contenido | **Decidida (2026-12-06):** el equipo escribe en una rama; la dirección aprueba el merge a `main` |
| R4 | Modelo de embeddings | Confirmar `text-embedding-3-small` con la credencial al construir |
| R5 | Cuántos fragmentos trae cada consulta | 4. Se ajusta con las pruebas de la sección 7 |
| R6 | Primer contenido | Empezar por `preguntas-frecuentes/` y `limites/`, con las preguntas reales que salgan de las pruebas de Laura |
