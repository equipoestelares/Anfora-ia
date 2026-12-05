---
id: PROJ-0001
titulo: Arquitectura propuesta — WhatsApp con IA para triage de leads
estado: RECOMENDACIÓN
fase: EN ANÁLISIS
dominio: tecnologia-seguridad
ambito: Propuesta de componentes y flujo del PROJ-0001
fuente: "Propuesta técnica de Claude Code, 2026-12-05; pendiente de aprobación"
ultima_actualizacion: 2026-12-05
---

# Arquitectura propuesta

> **RECOMENDACIÓN.** Este documento todavía no está aprobado. Las decisiones abiertas están en [`ANALISIS-DEPENDENCIAS.md`](ANALISIS-DEPENDENCIAS.md), sección 6.
>
> **Decidido el 2026-12-05:**
> - WhatsApp por la API oficial de Meta ([`DEC-0003`](../../00-governance/decisions/DEC-0003-whatsapp-api-oficial-meta.md)).
> - Modelos de OpenAI ([`DEC-0004`](../../00-governance/decisions/DEC-0004-modelo-ia-openai.md)).
> - **Un agente único con herramientas**, sin orquestador. Así se evitan el turno extra al cambiar de agente, las llamadas adicionales a la IA y los errores del orquestador vistos en el [análisis de flujos de referencia](ANALISIS-FLUJOS-REFERENCIA.md).
> - Criterios de triage en [`CRITERIOS-CALIFICACION-LEADS.md`](../../02-business/commercial/CRITERIOS-CALIFICACION-LEADS.md).

## 1. Vista general

```mermaid
flowchart LR
    A[Anuncio de pauta] -->|clic a WhatsApp| B[WhatsApp del lead]
    B --> C[Chatwoot<br/>buzón WhatsApp]
    C -->|webhook / Agent Bot| D[n8n<br/>workflow de triage]
    D <-->|conversación| E[Agente único<br/>modelo OpenAI]
    D -->|responder, etiquetar, asignar| C
    D -->|crear / actualizar lead| F[CRM autohospedado<br/>VPS Hostinger]
    C -->|traspaso| G[Asesor humano]
```

## 2. Flujo de una conversación

1. **Entrada.** El lead hace clic en un anuncio y escribe al WhatsApp. El mensaje llega a Chatwoot.
2. **Aviso a n8n.** Chatwoot envía el evento a un webhook de n8n. Se propone usar un *Agent Bot* de Chatwoot: así la conversación queda en estado "pendiente" mientras la atiende la IA y no aparece como abierta para los asesores.
3. **Contexto.** n8n identifica la conversación y el contacto, y recupera el historial y los datos ya recogidos.
4. **Respuesta de la IA.** n8n envía el historial y las instrucciones de triage al modelo. El modelo devuelve el mensaje para el lead y los datos que logró extraer, en formato estructurado.
5. **Envío.** n8n publica la respuesta en la conversación mediante la API de Chatwoot.
6. **Fin del triage.** Cuando están completos los datos mínimos, o cuando el lead pide hablar con una persona:
   - n8n busca el lead en el CRM por teléfono. Si existe lo actualiza; si no, lo crea.
   - Guarda la clasificación, el origen de la pauta y un resumen de la conversación.
   - En Chatwoot pone etiquetas y atributos (por ejemplo `triage-completo` y la calificación), asigna la conversación al equipo o asesor y la pasa a "abierta". Desde ese momento la IA deja de responder.
7. **Excepciones.** Para audios, imágenes, temas fuera de alcance, errores de la IA o del CRM, y mensajes fuera de horario: responder con un mensaje fijo y pasar la conversación a una persona. Nunca dejar al lead sin respuesta.

## 3. Datos que se capturan (borrador)

Los campos definitivos dependen de las preguntas P6 y P7. Mínimo técnico propuesto:

| Campo | Origen |
|---|---|
| Teléfono WhatsApp | Chatwoot (automático) |
| Nombre | Perfil de WhatsApp o preguntado por la IA |
| Campaña o anuncio de origen | Datos de referencia del anuncio, si el canal los entrega (POR VALIDAR) |
| Respuestas del triage | IA |
| Calificación | IA, según criterios aprobados |
| Resumen de la conversación | IA |
| Enlace a la conversación en Chatwoot | n8n |
| Consentimiento de tratamiento de datos | Flujo de bienvenida (P10) |

## 4. Principios de diseño

- **La IA no decide reglas de negocio.** Aplica los criterios aprobados. Si no sabe, pasa la conversación a una persona.
- **Una persona puede intervenir siempre.** Cuando un asesor responde o la conversación se abre, el bot se detiene.
- **Idempotencia.** Reintentar no debe crear leads duplicados: se busca por teléfono antes de crear.
- **Secretos solo como credenciales de n8n** ([`DEC-0002`](../../00-governance/decisions/DEC-0002-secretos-como-credenciales-de-n8n.md)). Las claves de la IA, de Chatwoot y del CRM nunca van dentro de un nodo ni en este repositorio, que es público.
- **Trazabilidad.** Cada lead en el CRM enlaza a su conversación, y cada ejecución de n8n queda registrada.

## 5. Despliegue propuesto (depende de D1)

- Contenedores Docker con proxy inverso y HTTPS.
- Subdominios separados, por ejemplo `chat.` para Chatwoot y `n8n.` para n8n (POR VALIDAR).
- Copias de seguridad de las bases de datos de Chatwoot, n8n y el CRM.
- Si todo va en la misma VPS, medir antes la memoria disponible: Chatwoot (con PostgreSQL, Redis y Sidekiq) es el componente que más consume.

## 6. Fases propuestas

1. **Infraestructura:** instalar Chatwoot y n8n en DEV/TEST.
2. **Canal:** conectar un número de prueba de WhatsApp a Chatwoot.
3. **Eco:** workflow mínimo en n8n que recibe el mensaje y responde, para probar la integración.
4. **Triage:** instrucciones del agente y extracción estructurada de datos.
5. **CRM:** crear o actualizar el lead, y evitar duplicados.
6. **Traspaso y excepciones.**
7. **Validación** con casos de prueba y **activación en PROD** con autorización explícita.
