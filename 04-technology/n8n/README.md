---
titulo: n8n
estado: PLANIFICADO
ambito: Plataforma de automatización y orquestación
dominio: tecnologia-seguridad
fuente: "Indicación de la dirección, 2026-12-05"
ultima_actualizacion: 2026-12-05
---

# n8n

## Para qué se usa
Orquesta las automatizaciones. En el PROJ-0001 recibe los mensajes de Chatwoot, llama al modelo de IA, aplica el triage y registra el lead en el CRM.

## Proyectos que lo usan
- [`PROJ-0001`](../../10-projects/whatsapp-ia-triage-leads/README.md): WhatsApp con IA para triage de leads.

## Instalación
| Dato | Valor |
|---|---|
| ¿Instalado? | [POR VALIDAR] pregunta P3 del PROJ-0001 |
| Servidor | [POR VALIDAR] decisión D1 del PROJ-0001 |
| URL | [POR VALIDAR] |
| Versión | [POR VALIDAR] |
| Forma de despliegue | [RECOMENDACIÓN] Docker, con PostgreSQL como base de datos |
| Administrador | [POR VALIDAR] |

## Workflows
Fichas en [`04-technology/workflows/`](../workflows/) cuando estén estables (`WF-XXXX`). Patrón de nombres: [POR VALIDAR] ver `NAMING_STANDARD.md`.

## Credenciales
Las claves de la IA, de Chatwoot y del CRM se guardan solo en el gestor de credenciales de n8n. Nunca van en este repositorio ni en exportaciones de workflows que se suban aquí.
