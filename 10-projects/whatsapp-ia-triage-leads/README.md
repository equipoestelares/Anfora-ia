---
id: PROJ-0002
titulo: WhatsApp con IA para triage de leads de pauta
estado: PLANIFICADO
fase: EN DESARROLLO
dominio: tecnologia-seguridad
ambito: Atender por WhatsApp con IA a los leads que llegan por pauta, hacerles un triage inicial y registrarlos en el CRM
fuente: "Indicación de la dirección en sesión de trabajo, 2026-12-05"
fecha_inicio: 2026-12-05
ultima_actualizacion: 2026-12-16
---

# PROJ-0002: WhatsApp con IA para triage de leads de pauta

> **Renumerado el 2026-12-06:** este proyecto nació como `PROJ-0001`, pero ese número ya era de ProspectaCRM en `main`, registrado 20 minutos antes. La dirección aprobó pasarlo a `PROJ-0002`. La rama de trabajo conserva su nombre histórico, `proj-0001-whatsapp-ia-triage`.

## Qué es

Un número de WhatsApp atendido por un agente de IA. Recibe a los leads que llegan desde la pauta publicitaria, les hace un **triage inicial** y los **registra en el CRM**.

Componentes indicados por la dirección (PLANIFICADO):

| Componente | Papel en el proyecto | Ficha |
|---|---|---|
| WhatsApp | Canal por el que escribe el lead | — |
| Chatwoot | Bandeja de conversaciones: conecta WhatsApp y permite que una persona tome la conversación | [`04-technology/chatwoot/`](../../04-technology/chatwoot/README.md) |
| n8n | Orquestación: recibe los mensajes, llama a la IA, aplica el triage y escribe en el CRM | [`04-technology/n8n/`](../../04-technology/n8n/README.md) |
| Modelo de IA | Un agente único conduce la conversación, califica al lead y usa herramientas | OpenAI ([`DEC-0004`](../../00-governance/decisions/DEC-0004-modelo-ia-openai.md)); modelo concreto POR VALIDAR |
| CRM autohospedado | Destino del registro del lead | [`04-technology/crm/`](../../04-technology/crm/README.md) |
| VPS de Hostinger | Servidor donde está el CRM | [`04-technology/infrastructure/VPS-HOSTINGER.md`](../../04-technology/infrastructure/VPS-HOSTINGER.md) |

## Misión del equipo en este proyecto

El foco es **desarrollar tecnología de automatización** y **documentar todo el proyecto** en este repositorio. No se trabaja aquí la marca ni la comunicación.

## Documentos del proyecto

| Archivo | Contenido |
|---|---|
| [`ANALISIS-DEPENDENCIAS.md`](ANALISIS-DEPENDENCIAS.md) | Qué se sabe, qué falta y qué decisiones hacen falta. Obligatorio antes de diseñar. |
| [`ARQUITECTURA.md`](ARQUITECTURA.md) | Propuesta de arquitectura y del flujo de triage. Es una RECOMENDACIÓN y todavía no está aprobada. |
| [`ESPECIFICACION-FLUJO-ATENCION.md`](ESPECIFICACION-FLUJO-ATENCION.md) | Diseño detallado de los workflows (nodos, herramientas, prompt, errores y pruebas). Es una RECOMENDACIÓN pendiente de aprobar antes de construir. |
| [`DISENO-RAG.md`](DISENO-RAG.md) | Diseño del RAG de Laura: base de conocimiento en GitHub, carga en pgvector, actualización y consulta. Aprobado (`DEC-0007`), construido y en uso. |
| [`DISENO-AGENDA.md`](DISENO-AGENDA.md) | Agendamiento automático: Laura elige consultor desde EspoCRM, valida su horario y su Google Calendar, agenda y reagenda la asesoría virtual con Meet (avisando al consultor), crea el lead en el CRM y escala al gerente por Telegram. Es una RECOMENDACIÓN pendiente de aprobar (`DEC-0010`). |
| [`09-ai/prompts/laura-system-prompt.md`](../../09-ai/prompts/laura-system-prompt.md) | Prompt de sistema de Laura: fuente de verdad y versiones. En producción, la v9.3 (2026-12-17). |
| [`WORKFLOWS-N8N.md`](WORKFLOWS-N8N.md) | Workflows en n8n (en producción): inventario, cómo funcionan, escalamiento, anuncio de origen, avisos por Telegram, asesores habilitados, pruebas y pendientes. |
| [`GUIA-CONFIGURACION.md`](GUIA-CONFIGURACION.md) | Pasos que hace el equipo en Chatwoot, EspoCRM, la VPS (Postgres) y las credenciales de n8n antes de construir. |
| [`ANALISIS-FLUJOS-REFERENCIA.md`](ANALISIS-FLUJOS-REFERENCIA.md) | Revisión de tres flujos existentes de atención por WhatsApp: errores, mejoras y base propuesta. Es una RECOMENDACIÓN. |

## Estado actual

- **Fase:** EN DESARROLLO.
- **En producción (2026-12-16):** Laura atiende el WhatsApp, hace el triage, crea el lead en EspoCRM, agenda, reagenda y cancela la asesoría virtual con Meet, y escala a la gerente lo que no puede resolver ([`WORKFLOWS-N8N.md`](WORKFLOWS-N8N.md)).
- **Siguiente paso:** validar en producción con conversaciones reales (pruebas de [`WORKFLOWS-N8N.md`](WORKFLOWS-N8N.md), sección 5) y habilitar a los asesores reales (sección 3 del mismo documento).
- **Pendientes de la dirección:** A27, P16, estado "Cancelada" en el CRM y revisión de KB-0003 ([`DISENO-AGENDA.md`](DISENO-AGENDA.md)).
- Cuando quede estable, la ficha de los workflows irá a `04-technology/workflows/` con un `WF-XXXX`.
