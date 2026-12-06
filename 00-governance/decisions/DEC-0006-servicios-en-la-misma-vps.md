---
id: DEC-0006
titulo: EspoCRM, Chatwoot, n8n y Postgres del agente en la misma VPS de Hostinger
estado: CONFIRMADO
fecha: 2026-12-05
ambito: Infraestructura del PROJ-0002
dominio: tecnologia-seguridad
alto_impacto: true
revision_cruzada: pendiente
fuente: "Indicación de la dirección en sesión de trabajo, 2026-12-05"
---

# DEC-0006: Todos los servicios del PROJ-0002 en la misma VPS

## Contexto
Corresponde a la decisión D1 del [PROJ-0002](../../10-projects/whatsapp-ia-triage-leads/ANALISIS-DEPENDENCIAS.md). La dirección confirmó el 2026-12-05 que EspoCRM, Chatwoot (con la API de WhatsApp configurada) y n8n ya corren en la misma VPS de Hostinger. El Postgres con pgvector para el agente ([`DEC-0005`](DEC-0005-postgres-pgvector-para-el-agente.md)) también se instalará ahí.

## Decisión
Mantener **todos los servicios del proyecto en la misma VPS**. n8n se conecta al Postgres del agente por la red interna de Docker, **sin exponer su puerto a internet**.

## Consecuencias
- Ventaja: no hay tráfico de base de datos por internet ni puertos de Postgres abiertos.
- Riesgo de **punto único de falla**: si la VPS cae, se caen el CRM, la bandeja de WhatsApp y el agente al mismo tiempo. Por eso la decisión es de alto impacto y requiere revisión cruzada de infraestructura.
- Riesgo de **memoria**: Chatwoot es el servicio que más consume. [POR VALIDAR] Recursos de la VPS (P2) y monitoreo básico de memoria y disco.
- Hacen falta **respaldos** que salgan de la VPS. [POR VALIDAR] Destino de las copias y política de Hostinger.

## Fuente / trazabilidad
Indicada por la dirección el 2026-12-05. Revisión cruzada de infraestructura: pendiente.
