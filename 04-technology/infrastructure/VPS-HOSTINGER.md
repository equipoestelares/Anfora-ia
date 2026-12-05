---
titulo: VPS de Hostinger
estado: POR VALIDAR
ambito: Servidor donde está autohospedado el CRM
dominio: tecnologia-seguridad
fuente: "Indicación de la dirección, 2026-12-05"
ultima_actualizacion: 2026-12-05
---

# VPS de Hostinger

## Qué aloja
| Servicio | Estado |
|---|---|
| CRM (EspoCRM) | Existe, según la dirección |
| Chatwoot | Por decidir: decisión D1 del [`PROJ-0001`](../../10-projects/whatsapp-ia-triage-leads/ANALISIS-DEPENDENCIAS.md) |
| n8n | Ya existe una instancia. [POR VALIDAR] Si corre en esta VPS o en otro servidor |
| Postgres con pgvector (para el agente) | **No existe.** PLANIFICADO: instalarlo ([`DEC-0005`](../../00-governance/decisions/DEC-0005-postgres-pgvector-para-el-agente.md)). [POR VALIDAR] Si va en esta VPS (decisión D1) |
| Redis | No existe y no hace falta ([`DEC-0005`](../../00-governance/decisions/DEC-0005-postgres-pgvector-para-el-agente.md)) |

Chatwoot trae su propio Postgres y Redis internos cuando se instala. Esos no se comparten con n8n.

## Datos del servidor
| Dato | Valor |
|---|---|
| Plan | [POR VALIDAR] |
| CPU / RAM / disco | [POR VALIDAR] |
| Sistema operativo | [POR VALIDAR] |
| Docker | [POR VALIDAR] |
| Proxy inverso y SSL | [POR VALIDAR] |
| Dominios y subdominios | [POR VALIDAR] |
| Copias de seguridad | [POR VALIDAR] |
| Administrador | [POR VALIDAR] |

## Reglas
- Es un sistema productivo: cualquier cambio requiere autorización explícita (`CLAUDE.md`, "Sistemas productivos").
- No documentar aquí IPs, usuarios, contraseñas ni claves SSH. Este repositorio es público.
