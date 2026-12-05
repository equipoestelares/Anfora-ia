---
titulo: CRM — EspoCRM
estado: POR VALIDAR
ambito: Registro y seguimiento de leads y clientes
dominio: tecnologia-seguridad
fuente: "Indicación de la dirección, 2026-12-05"
ultima_actualizacion: 2026-12-05
---

# CRM — EspoCRM

## Para qué se usa
Registra los leads y los clientes y les hace seguimiento. En el PROJ-0001 es donde se guarda cada lead después del triage.

## Proyectos que lo usan
- [`PROJ-0001`](../../10-projects/whatsapp-ia-triage-leads/README.md): WhatsApp con IA para triage de leads.

## Datos conocidos
| Dato | Valor |
|---|---|
| Producto | **EspoCRM**, autohospedado (indicado por la dirección el 2026-12-05) |
| Versión | [POR VALIDAR] |
| Alojamiento | VPS de Hostinger. Ver [`VPS-HOSTINGER.md`](../infrastructure/VPS-HOSTINGER.md) |
| URL | No se documenta aquí: el repositorio es público |
| API | EspoCRM trae una API REST. [POR VALIDAR] Que esté habilitada y la versión que usa |
| Administrador | [POR VALIDAR] |

## Integración propuesta con n8n (RECOMENDACIÓN)

Pasos para configurarla en EspoCRM: [guía de configuración](../../10-projects/whatsapp-ia-triage-leads/GUIA-CONFIGURACION.md), sección 2.

n8n no trae un nodo de EspoCRM, así que se usa el nodo HTTP Request contra la API REST.

**Acceso**
- Crear en EspoCRM un **usuario de tipo API** solo para n8n, con autenticación por API Key.
- Darle un **rol con permisos mínimos**: leer, crear y editar la entidad Lead, y nada más.
- La API Key se guarda como credencial de n8n `CRM Anfora` de tipo Header Auth, con el header `X-Api-Key` ([`DEC-0002`](../../00-governance/decisions/DEC-0002-secretos-como-credenciales-de-n8n.md)).

**Operaciones**
| Operación | Llamada |
|---|---|
| Buscar lead por teléfono | `GET /api/v1/Lead` con un filtro `where` por `phoneNumber` |
| Crear lead | `POST /api/v1/Lead` |
| Actualizar lead | `PUT /api/v1/Lead/{id}` |

Antes de crear se busca por teléfono, para no duplicar leads.

**Campos**
| Dato del triage | Campo en EspoCRM | Estado |
|---|---|---|
| Nombre | `firstName` / `lastName` | Campo estándar |
| Teléfono | `phoneNumber` | Campo estándar |
| Origen | `source` | Campo estándar. [POR VALIDAR] Valor a usar (por ejemplo "WhatsApp pauta") |
| Estado | `status` | Campo estándar. [POR VALIDAR] Valor para lead calificado o no calificado |
| Resumen | `description` | Campo estándar |
| Edad, rango de ingresos, interés, ciudad, resultado del triage, modalidad, enlace a la conversación de Chatwoot | Campos personalizados | [POR VALIDAR] Hay que crearlos en EspoCRM con el Entity Manager. Es un cambio en un sistema productivo y requiere autorización explícita |

## Credenciales
No se guardan aquí. La API Key vive solo en la credencial `CRM Anfora` de n8n.
