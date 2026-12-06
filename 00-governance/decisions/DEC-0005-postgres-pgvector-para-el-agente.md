---
id: DEC-0005
titulo: Un solo Postgres con pgvector para el agente (sin Redis ni Qdrant)
estado: CONFIRMADO
fecha: 2026-12-05
ambito: Infraestructura de datos de los agentes de IA en n8n (PROJ-0002 y siguientes)
dominio: tecnologia-seguridad
alto_impacto: false
revision_cruzada: no-aplica
fuente: "Indicación de la dirección en sesión de trabajo, 2026-12-05"
---

# DEC-0005: Un solo Postgres con pgvector para el agente

## Contexto
La VPS no tiene Postgres ni Redis (dirección, 2026-12-05). El agente necesita:
- memoria de la conversación;
- una forma de agrupar los mensajes seguidos;
- en la fase 2, una base de vectores para el RAG.

Los flujos de referencia usaban Postgres, Redis y Qdrant. La VPS ya aloja EspoCRM y alojará Chatwoot, que consume bastante memoria. Corresponde a la decisión D8 del [PROJ-0002](../../10-projects/whatsapp-ia-triage-leads/ANALISIS-DEPENDENCIAS.md).

## Decisión
Instalar **un solo Postgres con la extensión pgvector** para los agentes de n8n. En esa base viven:
- la memoria del agente;
- la agrupación de mensajes, en lugar de Redis;
- los vectores del RAG en la fase 2, en lugar de Qdrant.

## Alternativas consideradas
**Postgres + Redis + Qdrant**, como en los flujos de referencia. Se descartó por tener tres servicios que mantener y respaldar, y por el consumo de memoria en la VPS. Para una base de conocimiento pequeña, Qdrant no aporta una diferencia de calidad perceptible.

## Consecuencias
- Este Postgres es independiente de los Postgres internos de Chatwoot y de EspoCRM.
- [POR VALIDAR] En qué servidor se instala (decisión D1) y su política de respaldos.
- Las tablas del agente (memoria, buffer de mensajes y vectores) se crean solo cuando la dirección apruebe la especificación y dé la orden.
- Si la base de conocimiento crece mucho o se necesita búsqueda híbrida, se puede revisar esta decisión y pasar a Qdrant cambiando solo el nodo del vector store.

## Fuente / trazabilidad
Indicada por la dirección el 2026-12-05, después de comparar pgvector con Qdrant.
