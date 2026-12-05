---
id: PROJ-0001
titulo: WhatsApp con IA para triage de leads de pauta
estado: PLANIFICADO
fase: EN ANÁLISIS
dominio: tecnologia-seguridad
ambito: Atender por WhatsApp con IA a los leads que llegan por pauta, hacerles un triage inicial y registrarlos en el CRM
fuente: "Análisis de dependencias de conocimiento; alcance indicado por la dirección, 2026-12-05"
fecha_inicio: 2026-12-05
ultima_actualizacion: 2026-12-05
---

# PROJ-0001: Análisis de dependencias

## 0. Resumen

Los leads que llegan por pauta escriben a un WhatsApp. Un agente de IA, orquestado con n8n y conectado por Chatwoot, les hace un triage inicial y los registra en el CRM autohospedado en una VPS de Hostinger. Así nadie tiene que hacer a mano la primera respuesta, la calificación inicial ni la carga en el CRM.

## 1. Qué necesita saber este proyecto

**De negocio**
- Qué se le ofrece al lead y qué preguntas forman el triage.
- Qué hace que un lead esté calificado, no calificado o requiera atención humana inmediata.
- Qué campos del lead deben quedar en el CRM y en qué estado o etapa.
- Quién recibe al lead después del triage, en qué horario y con qué tiempo de respuesta.
- Qué temas no debe tratar la IA (por ejemplo, asesoría concreta o precios).

**Técnico**
- Qué CRM es, qué versión, y si tiene API (autenticación, endpoints para crear y actualizar leads, detección de duplicados).
- Cómo se conecta WhatsApp a Chatwoot.
- Dónde se alojan Chatwoot y n8n, y si la VPS tiene capacidad.
- Qué proveedor y modelo de IA se usa.
- Cómo se identifica de qué campaña o anuncio viene cada lead.

## 2. Qué conocimiento ya existe en el repositorio

- Reglas de sistemas productivos y automatización: [`CLAUDE.md`](../../CLAUDE.md), secciones "Sistemas productivos" y "Automatización e IA".
- Gobierno y estados: [`00-governance/standards/KNOWLEDGE_GOVERNANCE.md`](../../00-governance/standards/KNOWLEDGE_GOVERNANCE.md).
- Nombres de workflows: [`00-governance/standards/NAMING_STANDARD.md`](../../00-governance/standards/NAMING_STANDARD.md) (el patrón sigue POR VALIDAR).
- No hay todavía conocimiento de servicios, procesos comerciales ni herramientas documentado en `02-business/` ni `04-technology/`.

## 3. Qué está CONFIRMADO

Nada todavía, según el criterio de `KNOWLEDGE_GOVERNANCE.md` sección 4: no hay administrador del repositorio definido que confirme.

## 4. Qué está POR VALIDAR o PLANIFICADO

Indicado por la dirección el 2026-12-05:

| Afirmación | Estado | Qué falta para confirmar |
|---|---|---|
| El proyecto usa Chatwoot y n8n | PLANIFICADO | Que se instalen y entren en operación |
| El canal es WhatsApp con IA | PLANIFICADO | Definir número y forma de conexión (decisión D2) |
| Los leads vienen de pauta | POR VALIDAR | Qué plataformas y campañas (pregunta P5) |
| Existe un CRM autohospedado | POR VALIDAR | Nombre, versión y acceso a su API (pregunta P1) |
| El CRM está en una VPS de Hostinger | POR VALIDAR | Plan, recursos y sistema operativo (pregunta P2) |

## 5. Qué conocimiento falta (preguntas abiertas)

| # | Pregunta | Por qué importa |
|---|---|---|
| P1 | ¿Qué CRM es, qué versión, y tiene API para crear y actualizar leads? | **Respondida en parte (2026-12-05):** EspoCRM autohospedado. Falta la versión y confirmar la API. Ver [`04-technology/crm/`](../../04-technology/crm/README.md) |
| P2 | ¿Qué plan tiene la VPS (CPU, RAM, disco, sistema operativo)? ¿Usa Docker? | Chatwoot necesita bastante memoria. Hay que saber si cabe junto al CRM. **Dato nuevo (2026-12-05):** en la VPS no hay Postgres ni Redis. |
| P3 | ¿Chatwoot y n8n ya existen en algún servidor, o se instalan desde cero? | **Respondida (2026-12-05):** Chatwoot ya está instalado en la VPS de Hostinger y conectado a la API de WhatsApp. n8n ya existe en la misma VPS. |
| P4 | ¿Qué número de WhatsApp se usa? ¿La empresa tiene Meta Business verificado? | Necesario para conectar la API oficial |
| P5 | ¿En qué plataformas está la pauta (Meta, Google…) y cómo llega el lead al WhatsApp? | Define cómo se rastrea la campaña de origen |
| P6 | ¿Cuáles son las preguntas del triage y los criterios de calificación? | **Respondida (2026-12-05):** criterios del flujo de referencia con un ingreso mínimo de 5 millones, en [`CRITERIOS-CALIFICACION-LEADS.md`](../../02-business/commercial/CRITERIOS-CALIFICACION-LEADS.md). El interés no descarta. |
| P7 | ¿Qué campos y qué etapa debe tener el lead en el CRM? | Define el mapeo de datos |
| P8 | ¿Quién atiende al lead después del triage, en qué horario y cómo se le avisa? | Define el traspaso de la IA a una persona |
| P9 | ¿Qué hace la IA fuera de horario, con audios, imágenes o temas que no debe tratar? | Define las excepciones |
| P10 | ¿Qué aviso de tratamiento de datos se le muestra al lead? | Cumplimiento de protección de datos |
| P11 | ¿Quién es el responsable del proyecto y quién administra los servidores? | Necesario para aprobar y operar |

## 6. Qué decisiones humanas requiere

| # | Decisión | Opciones | Escalar a DEC |
|---|---|---|---|
| D1 | Dónde se alojan Chatwoot, n8n y Postgres | **Decidida:** todo en la misma VPS de Hostinger, con Postgres sin puerto expuesto | [`DEC-0006`](../../00-governance/decisions/DEC-0006-servicios-en-la-misma-vps.md) |
| D2 | Cómo se conecta WhatsApp | **Decidida:** API oficial de Meta | [`DEC-0003`](../../00-governance/decisions/DEC-0003-whatsapp-api-oficial-meta.md) |
| D3 | Proveedor y modelo de IA | **Decidida:** OpenAI. El modelo concreto está pendiente | [`DEC-0004`](../../00-governance/decisions/DEC-0004-modelo-ia-openai.md) |
| D4 | Criterios de triage y calificación | **Decidida:** criterios del flujo de referencia con un mínimo de 5 millones | No. Ver [`CRITERIOS-CALIFICACION-LEADS.md`](../../02-business/commercial/CRITERIOS-CALIFICACION-LEADS.md) |
| D8 | Bases de datos del agente (memoria, agrupación de mensajes y, en la fase 2, vectores para el RAG) | **Decidida:** un solo Postgres con pgvector, sin Redis ni Qdrant | [`DEC-0005`](../../00-governance/decisions/DEC-0005-postgres-pgvector-para-el-agente.md) |
| D7 | Arquitectura de agentes | **Decidida (2026-12-05):** agente único con herramientas, sin orquestador | No: solo afecta a este proyecto |
| D5 | Cuándo y cómo pasa el lead a una persona | Ver P8 | No |
| D6 | Entorno de pruebas | Número y CRM de prueba, o pruebas controladas en PROD | Sí, si no hay DEV/TEST |

## 7. Qué sistemas e integraciones necesita

| Sistema | ¿Existe? | Integración necesaria |
|---|---|---|
| WhatsApp Business (API) | POR VALIDAR | Canal de entrada en Chatwoot |
| Chatwoot | No (PLANIFICADO) | Webhook o Agent Bot hacia n8n; API para responder, etiquetar y asignar |
| n8n | No (PLANIFICADO) | Webhook de entrada; llamadas a la IA, a la API de Chatwoot y a la API del CRM |
| Modelo de IA | POR VALIDAR | Credencial API, guardada solo en las credenciales de n8n |
| CRM | POR VALIDAR (existe según la dirección) | API para crear o actualizar el lead |
| VPS de Hostinger | POR VALIDAR | Dominio, SSL, copias de seguridad |

## 8. Qué entorno necesita

- **Diseño:** ninguno.
- **Desarrollo:** DEV/TEST. Lo ideal es un número de prueba, un buzón de Chatwoot de prueba y un CRM o pipeline de prueba.
- **Activación en PROD:** solo con autorización humana explícita (`CLAUDE.md`, "Sistemas productivos").

## 9. Riesgos

| Riesgo | Tipo | Revisión cruzada |
|---|---|---|
| Datos personales de leads circulando por Chatwoot, n8n, la IA y el CRM | Privacidad | Sí |
| Bloqueo del número si se usa una conexión no oficial o se incumplen las políticas de WhatsApp | Operativo | Sí |
| La IA responde algo incorrecto o da asesoría que no debe | Operativo / reputacional | Sí |
| La VPS se queda sin recursos y se cae también el CRM | Infraestructura | Sí |
| Leads duplicados en el CRM | Datos | No |
| Credenciales expuestas en workflows, capturas o en este repositorio, que es **público** | Seguridad | Sí |
| Mensajes fuera de la ventana de 24 h de WhatsApp: requieren plantillas aprobadas | Operativo | No |

## Escalamiento a DEC-XXXX

Sí. D1, D2, D3 y D8 ya están registradas (`DEC-0006`, `DEC-0003`, `DEC-0004` y `DEC-0005`). D6 se registrará cuando se tome.
