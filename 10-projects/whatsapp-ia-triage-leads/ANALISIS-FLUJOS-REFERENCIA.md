---
id: PROJ-0002
titulo: Análisis de flujos de referencia de atención por WhatsApp
estado: RECOMENDACIÓN
fase: EN ANÁLISIS
dominio: tecnologia-seguridad
ambito: Revisión de tres workflows de n8n existentes, usados como base para el flujo de atención inicial del PROJ-0002
fuente: "Revisión técnica de Claude Code, 2026-12-05, sobre tres JSON exportados de n8n aportados por la dirección"
ultima_actualizacion: 2026-12-05
---

# Análisis de flujos de referencia

> **RECOMENDACIÓN.** Los hallazgos son una revisión técnica de los JSON exportados, no de ejecuciones reales. Las mejoras y la base propuesta no están aprobadas.
>
> Los JSON originales **no se guardan en este repositorio**: tenían un secreto escrito en un nodo y un mensaje real de un contacto fijado como dato de prueba (ver [`DEC-0002`](../../00-governance/decisions/DEC-0002-secretos-como-credenciales-de-n8n.md)).

## 1. Flujos revisados

| Flujo | Tipo | Qué hace |
|---|---|---|
| Flujo principal de atención al cliente (69 nodos) | Webhook de Chatwoot | Recibe el mensaje, lo agrupa, lo clasifica, responde con IA y agenda citas |
| Agendamiento | Subflujo (herramienta del agente) | Revisa disponibilidad, crea el evento en Google Calendar, lo registra en Google Sheets y asigna consultor |
| Reagendamiento | Subflujo (herramienta del agente) | Busca la cita, revisa disponibilidad, mueve el evento y actualiza Google Sheets |

## 2. Cómo funciona el flujo principal

1. **Entrada:** webhook de Chatwoot. Filtra los mensajes entrantes con contenido. Si la conversación tiene la etiqueta `humano`, no responde.
2. **Adjuntos:** transcribe los audios y describe las imágenes con IA.
3. **Agrupación:** guarda los mensajes del contacto en una lista de Redis, espera 30 s y continúa solo la última ejecución. Así responde a todos los mensajes juntos.
4. **Clasificación:** un agente orquestador lee los últimos 10 mensajes (de Postgres) y decide entre "Agente Atención" y "Agente Cita".
5. **Agente Atención:** saluda, presenta el servicio y califica al lead por edad, ingresos y ciudad. Su memoria está en Postgres.
6. **Agente Cita:** asigna un consultor por turnos (Google Sheets, con el consultor ya asignado guardado en Postgres) y usa herramientas de Google Calendar y los subflujos de agendar y reagendar.
7. **Respuesta:** otro LLM, con un corrector de formato, divide la respuesta en hasta 5 partes, que se envían a Chatwoot con pausas de 2 s.

Lo que vale la pena conservar: la agrupación de mensajes, el manejo de audio e imagen, la memoria persistente en Postgres, la etiqueta para apagar el bot, la regla de confirmar fechas relativas antes de agendar y la confirmación previa a cualquier acción.

## 3. Hallazgos de seguridad

| # | Hallazgo | Acción |
|---|---|---|
| S1 | El token de la API de Chatwoot está escrito dentro de un nodo Set | Rotar el token y crearlo como credencial de n8n ([`DEC-0002`](../../00-governance/decisions/DEC-0002-secretos-como-credenciales-de-n8n.md)) |
| S2 | El JSON exportado trae fijado (*pinData*) un mensaje real con nombre y teléfono de un contacto | Quitar los datos fijados antes de exportar o compartir |
| S3 | El webhook no tiene autenticación: cualquiera que conozca la URL puede dispararlo | Validar un token o filtrar por cuenta y bandeja de Chatwoot |

## 4. Errores encontrados

| # | Dónde | Qué pasa | Efecto |
|---|---|---|---|
| E1 | Herramienta "Crear cita" | `update_orden` y `update_conteo` están cruzados en el mapeo | Se desordena el reparto por turnos de consultores |
| E2 | Subflujo de agendamiento, nodo Postgres | Usa `Telefono` (con mayúscula) pero la entrada se llama `telefono`, y siempre inserta `id: 0` | El consultor asignado no queda guardado. Al reagendar no se encuentra |
| E3 | Subflujo de reagendamiento | Formatea la hora con `hh` (12 h) y la compara con valores guardados en `HH` (24 h) | No encuentra las citas de la tarde |
| E4 | Subflujo de reagendamiento | Si el evento no existe, "Get an event" falla sin manejo de error | El flujo se cae en vez de responder "no se encontró la cita" |
| E5 | Prompt del Agente Cita | Habla de una herramienta "Cancelar cita" que no existe, y llama `gcal_check_availability` a la herramienta `gcal_check_disponibilidad` | El agente no puede cancelar, y puede inventar acciones |
| E6 | Historial para el orquestador | Postgres devuelve los mensajes del más reciente al más antiguo y no se invierten | El orquestador lee la conversación al revés |
| E7 | Switch después del orquestador | Compara el texto exacto "Agente Atención" o "Agente Cita", y el prompt permite agregar una razón | Si el modelo agrega algo, no se responde nada |
| E8 | Envío de respaldo | La expresión está mal cerrada (`}` en lugar de `}}`) y siempre lee la salida del Agente Atención | Si falla la división de la respuesta, el respaldo también falla |
| E9 | Adjuntos | Documentos, videos o ubicaciones no tienen salida en el Switch | El mensaje se pierde sin respuesta |
| E10 | Agrupación en Redis | Decide cuál ejecución es la última comparando el texto. La lista no expira | Mensajes repetidos ("sí", "sí") generan respuestas dobles. Un fallo deja mensajes viejos en Redis |
| E11 | Nodo "Menos de 5 segundos?" | Sus dos salidas van al mismo nodo | La validación no hace nada |
| E12 | Base de conocimiento (vector store Qdrant) | No está conectada a ningún agente | El RAG no se usa |
| E13 | URLs hacia Chatwoot | El ID de cuenta está escrito fijo (`1`), aunque el flujo ya lo obtiene | Se rompe si cambia la cuenta |
| E14 | Descripción de la entrada `edad` en "Crear cita" | Dice "Nombre del cliente" | El modelo puede llenar mal la edad |

## 5. Mejoras de diseño recomendadas

1. **Un solo agente con herramientas** en lugar de orquestador más dos agentes. Hoy pasar de atención a cita exige otro mensaje del cliente, y cada turno usa al menos tres llamadas a modelos.
2. **Calificación estructurada:** una herramienta (por ejemplo `guardar_calificacion`) que guarde edad, rango de ingresos, ciudad e interés. Hoy esos datos solo viven en el texto del chat.
3. **Dividir la respuesta sin otro LLM:** pedir al agente la salida ya en partes, o dividir por párrafos con código. Así se ahorran hasta tres llamadas por turno.
4. **Asignación de consultores en base de datos con bloqueo** (por ejemplo Postgres), en lugar de Google Sheets, para evitar que dos leads simultáneos reciban el mismo turno.
5. **Manejo de errores:** si falla la IA o una herramienta, enviar un mensaje fijo, pasar la conversación a una persona y avisar con un flujo de errores.
6. **Agrupar por ID de mensaje** con expiración en Redis, y una ventana de 15 a 20 s.
7. **Secretos solo en credenciales de n8n** ([`DEC-0002`](../../00-governance/decisions/DEC-0002-secretos-como-credenciales-de-n8n.md)). En un nodo de configuración solo van datos no secretos.

## 6. Temas para la dirección

| Tema | Por qué importa | Revisión cruzada |
|---|---|---|
| Los prompts piden no usar nunca la palabra "seguro", mientras el producto se presenta asociado a una aseguradora | Riesgo regulatorio y reputacional por posible publicidad engañosa | Sí: jurídico / cumplimiento |
| Se piden edad e ingresos sin un aviso de tratamiento de datos | Protección de datos personales (en Colombia, Ley 1581 de 2012) | Sí: privacidad |
| Los umbrales de ingreso no coinciden dentro del mismo prompt ("3 a 7 millones" frente a "más de 5 millones") | El agente puede calificar distinto en cada conversación | No: decisión comercial |

## 7. Base propuesta para el flujo de atención inicial de Anfora

```mermaid
flowchart LR
    A[Webhook Chatwoot<br/>con validación] --> B[Normalizar y<br/>¿bot activo?]
    B --> C[Agrupar mensajes<br/>por ID con expiración]
    C --> D[Adjuntos: audio,<br/>imagen y respaldo]
    D --> E[Agente único]
    E --> F[Dividir respuesta<br/>sin LLM]
    F --> G[Enviar a Chatwoot]
    E -. error .-> H[Mensaje fijo +<br/>pasar a asesor]
```

Herramientas del agente (propuesta): base de conocimiento, guardar calificación, registrar en el CRM, consultar disponibilidad, agendar, reagendar, cancelar y pasar a asesor.

Antes de construir sigue faltando lo que pide el [`ANALISIS-DEPENDENCIAS.md`](ANALISIS-DEPENDENCIAS.md): los criterios de triage (P6), los campos del CRM (P1, P7), la conexión de WhatsApp (D2) y el proveedor de IA (D3).
