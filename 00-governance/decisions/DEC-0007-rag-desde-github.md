---
id: DEC-0007
titulo: La base de conocimiento de Laura vive en GitHub y se sincroniza a pgvector desde main
estado: CONFIRMADO
fecha: 2026-12-06
ambito: Base de conocimiento y RAG de los agentes de IA (PROJ-0002 y siguientes)
dominio: tecnologia-seguridad
alto_impacto: false
revision_cruzada: no-aplica
fuente: "Aprobación de la dirección, 2026-12-06, sobre 10-projects/whatsapp-ia-triage-leads/DISENO-RAG.md"
---

# DEC-0007: Base de conocimiento en GitHub, sincronizada a pgvector desde main

## Contexto
Laura no tenía base de conocimiento y respondía las dudas sobre Anfora remitiendo al asesor. La dirección pidió un RAG bien armado, con el conocimiento estructurado en GitHub, y decidir primero cómo se carga y cómo se actualiza. El diseño está en [`DISENO-RAG.md`](../../10-projects/whatsapp-ia-triage-leads/DISENO-RAG.md).

## Decisión
1. **GitHub es la única fuente de verdad** del contenido. pgvector es una copia indexada, reconstruible.
2. La base de conocimiento vive en `09-ai/knowledge-base/`, con **solo contenido público** (R1).
3. n8n sincroniza **solo la rama `main`** y **solo documentos `CONFIRMADO`**: lo hace cuando GitHub avisa de un merge y en una revisión nocturna (R2).
4. Los fragmentos se cortan por sección `##`, con embeddings de OpenAI (candidato `text-embedding-3-small`, R4), y Laura recibe 4 fragmentos por consulta (R5).
5. El primer contenido es `preguntas-frecuentes/` y `limites/` (R6).
6. Los documentos se identifican como `KB-XXXX`.

## Consecuencias
- Para que Laura vea un cambio de contenido hace falta un merge a `main` aprobado por la dirección.
- El **equipo escribe** el contenido en una rama de trabajo y la **dirección aprueba** el merge a `main` (R3).
- La credencial de GitHub (solo lectura) y el secreto del aviso de GitHub se guardan según [`DEC-0002`](DEC-0002-secretos-como-credenciales-de-n8n.md).

## Fuente / trazabilidad
Aprobada por la dirección el 2026-12-06 ("continuamos con eso"), después de la explicación de cómo n8n lee GitHub y carga pgvector.
