---
titulo: n8n
estado: POR VALIDAR
ambito: Plataforma de automatización y orquestación
dominio: tecnologia-seguridad
fuente: "Indicación de la dirección, 2026-12-05"
ultima_actualizacion: 2026-12-05
---

# n8n

## Para qué se usa
Orquesta las automatizaciones. En el PROJ-0002 recibe los mensajes de Chatwoot, llama al modelo de IA, aplica el triage y registra el lead en el CRM.

## Proyectos que lo usan
- [`PROJ-0002`](../../10-projects/whatsapp-ia-triage-leads/README.md): WhatsApp con IA para triage de leads.

## Instalación
| Dato | Valor |
|---|---|
| ¿Instalado? | Sí (dirección, 2026-12-05) |
| Servidor | VPS de Hostinger, junto a Chatwoot y EspoCRM ([`DEC-0006`](../../00-governance/decisions/DEC-0006-servicios-en-la-misma-vps.md)) |
| URL | [POR VALIDAR] |
| Versión | [POR VALIDAR] |
| Forma de despliegue | [RECOMENDACIÓN] Docker, con PostgreSQL como base de datos |
| Administrador | [POR VALIDAR] |

## Workflows
Fichas en [`04-technology/workflows/`](../workflows/) cuando estén estables (`WF-XXXX`). Patrón de nombres: [POR VALIDAR] ver `NAMING_STANDARD.md`.

## Credenciales

Creadas el 2026-12-05 para el PROJ-0002 (solo los nombres; los valores viven en n8n):

| Nombre | Tipo |
|---|---|
| `Chatwoot API Anfora` | Header Auth (`api_access_token`) |
| `CRM Anfora` | Header Auth (`X-Api-Key`) |
| `OpenAI Anfora` | OpenAI |
| `Postgres Anfora` | Postgres (servicio interno `postgres-agentes`) |

Regla vigente: [`DEC-0002`](../../00-governance/decisions/DEC-0002-secretos-como-credenciales-de-n8n.md). Todo token, API key o contraseña se crea como credencial de n8n. Nunca va dentro de un nodo, una expresión o un nodo de configuración, ni en este repositorio.

Antes de exportar o compartir un workflow, quitar los datos fijados (*pinData*), porque pueden contener datos personales de contactos.
