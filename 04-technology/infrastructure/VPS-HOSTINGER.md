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
| Chatwoot | **Instalado**, con la API de WhatsApp configurada (dirección, 2026-12-05) |
| n8n | Ya existe y corre en esta VPS (dirección, 2026-12-05; [`DEC-0006`](../../00-governance/decisions/DEC-0006-servicios-en-la-misma-vps.md)) |
| Postgres con pgvector (para el agente) | **Instalado** el 2026-12-05 con Easypanel: servicio `postgres-agentes`, imagen `pgvector/pgvector:0.8.7-pg18`, sin puerto externo ([`DEC-0005`](../../00-governance/decisions/DEC-0005-postgres-pgvector-para-el-agente.md)). Extensión `vector` 0.8.7 activada y verificada el 2026-12-05. [POR VALIDAR] Respaldos configurados |
| Redis | No existe y no hace falta ([`DEC-0005`](../../00-governance/decisions/DEC-0005-postgres-pgvector-para-el-agente.md)) |

Chatwoot trae su propio Postgres y Redis internos cuando se instala. Esos no se comparten con n8n.

## Datos del servidor
| Dato | Valor |
|---|---|
| Plan | [POR VALIDAR] |
| CPU / RAM / disco | [POR VALIDAR] |
| Sistema operativo | [POR VALIDAR] |
| Docker | Sí, administrado con **Easypanel** |
| Proxy inverso y SSL | [POR VALIDAR] |
| Dominios y subdominios | [POR VALIDAR] |
| Copias de seguridad | [POR VALIDAR] |
| Administrador | [POR VALIDAR] |

## Reglas
- Es un sistema productivo: cualquier cambio requiere autorización explícita (`CLAUDE.md`, "Sistemas productivos").
- No documentar aquí IPs, usuarios, contraseñas ni claves SSH. Este repositorio es público.
