---
titulo: Chatwoot
estado: PLANIFICADO
ambito: Bandeja de conversaciones de WhatsApp
dominio: tecnologia-seguridad
fuente: "Indicación de la dirección, 2026-12-05"
ultima_actualizacion: 2026-12-05
---

# Chatwoot

## Para qué se usa
Bandeja de conversaciones de código abierto. Conecta el número de WhatsApp, deja que el agente de IA (vía n8n) responda y permite que los asesores tomen la conversación cuando haga falta.

## Proyectos que lo usan
- [`PROJ-0001`](../../10-projects/whatsapp-ia-triage-leads/README.md): WhatsApp con IA para triage de leads.

## Instalación
| Dato | Valor |
|---|---|
| ¿Instalado? | No (PLANIFICADO) |
| Servidor | [POR VALIDAR] decisión D1 del PROJ-0001 |
| URL | [POR VALIDAR] |
| Versión | [POR VALIDAR] |
| Forma de despliegue | [RECOMENDACIÓN] Docker |
| Administrador | [POR VALIDAR] |

## Configuración relevante
- **Buzones:** uno de WhatsApp conectado con la API oficial de Meta ([`DEC-0003`](../../00-governance/decisions/DEC-0003-whatsapp-api-oficial-meta.md)). [POR VALIDAR] Si ya existe.
- **Agent Bot o webhook hacia n8n:** [PLANIFICADO]
- **Equipos y asesores:** [POR VALIDAR]
- **Etiquetas y atributos personalizados:** [POR VALIDAR]. Se definirán con los criterios de triage.

## Credenciales
No se guardan aquí. El token de la API de Chatwoot se crea como credencial de n8n que envía el header `api_access_token` ([`DEC-0002`](../../00-governance/decisions/DEC-0002-secretos-como-credenciales-de-n8n.md)).
