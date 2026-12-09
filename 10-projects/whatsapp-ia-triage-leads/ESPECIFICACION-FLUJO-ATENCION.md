---
id: PROJ-0002
titulo: Especificación del flujo de atención inicial por WhatsApp
estado: RECOMENDACIÓN
fase: EN DISEÑO
dominio: tecnologia-seguridad
ambito: Diseño detallado de los workflows de n8n del PROJ-0002, para aprobar antes de construir
fuente: "Diseño de Claude Code, 2026-12-05, basado en DEC-0002, DEC-0003, DEC-0004, la decisión D7 (agente único) y ANALISIS-FLUJOS-REFERENCIA.md"
ultima_actualizacion: 2026-12-05
version: "0.2"
---

# Especificación del flujo de atención inicial

> **Cambios en la v0.2 (2026-12-05):** ingreso mínimo de 5 millones, CRM EspoCRM, y decisión D8: un solo Postgres con pgvector, sin Redis ni Qdrant (sección 3.1, `DEC-0005`).

> **RECOMENDACIÓN, versión 0.2.** No se construye nada en n8n hasta que la dirección apruebe este documento y dé la orden explícita. Lo marcado `[POR VALIDAR]` bloquea la parte que depende de ello, no el resto.

## 1. Alcance

**Fase 1 (esta especificación):** recibir los mensajes de WhatsApp desde Chatwoot, agrupar los mensajes seguidos, entender audios e imágenes, hacer el triage con un agente único, guardar la calificación, pasar la conversación a un asesor y responder.

**Fase 2 (fuera de este documento):**
- Agendamiento: consultar disponibilidad, agendar, reagendar y cancelar. [POR VALIDAR] Qué calendario se usa y cómo se asignan los consultores.
- Base de conocimiento (RAG). [POR VALIDAR] Contenido aprobado sobre el servicio.

## 2. Workflows

Nombres propuestos con el patrón `PROJ-0002 | <componente> | <entorno>`. [POR VALIDAR] El patrón definitivo en `NAMING_STANDARD.md`.

| # | Workflow | Tipo | Función |
|---|---|---|---|
| W1 | `PROJ-0002 \| Atención WhatsApp \| DEV` | Webhook | Flujo principal: recibe, agrupa, llama al agente y responde |
| W2 | `PROJ-0002 \| Herramienta guardar calificación \| DEV` | Subflujo | Guarda o actualiza el lead y su calificación en el CRM |
| W3 | `PROJ-0002 \| Herramienta pasar a asesor \| DEV` | Subflujo | Nota privada, etiqueta y apertura de la conversación para asesores |
| W4 | `PROJ-0002 \| Alertas de error \| DEV` | Error workflow | Avisa cuando falla cualquiera de los anteriores |

## 3. Credenciales (DEC-0002)

Todas se crean en n8n. Ningún nodo lleva secretos.

| Credencial | Tipo en n8n | Para qué | Quién la crea |
|---|---|---|---|
| `OpenAI Anfora` | OpenAI | Agente, transcripción de audio y descripción de imágenes | Dirección |
| `Chatwoot API Anfora` | Header Auth: `api_access_token` (token del usuario técnico de Chatwoot) | Responder, notas, etiquetas y cambio de estado | Dirección |
| `Postgres Anfora` | Postgres | Memoria del agente, agrupación de mensajes y, en la fase 2, vectores con pgvector ([`DEC-0005`](../../00-governance/decisions/DEC-0005-postgres-pgvector-para-el-agente.md)) | Dirección |
| `Telegram Laura Anfora` | Telegram | Alertas de error (W4) | Dirección |
| `CRM Anfora` | Header Auth: `X-Api-Key` | Buscar, crear y actualizar leads en EspoCRM | Dirección (API Key de un usuario de tipo API en EspoCRM) |

Postgres y Redis **no existen** en la VPS (dirección, 2026-12-05). Postgres con pgvector se instalará en la misma VPS. Chatwoot trae su propio Postgres y Redis internos, que **no** se comparten con n8n. Los pasos de instalación y de creación de credenciales están en la [guía de configuración](GUIA-CONFIGURACION.md).

### 3.1 Decisión D8: bases de datos del agente

> **Decidida el 2026-12-05: opción A, un solo Postgres con pgvector** ([`DEC-0005`](../../00-governance/decisions/DEC-0005-postgres-pgvector-para-el-agente.md)). La tabla queda como registro de lo que se comparó.

Había que instalar al menos un Postgres. La pregunta era si también hacían falta Redis y Qdrant.

| Opción | Servicios nuevos | Ventajas | Desventajas |
|---|---|---|---|
| **A. Solo Postgres con pgvector (RECOMENDACIÓN)** | 1 | Un solo servicio que instalar, respaldar y vigilar, y menos memoria en una VPS que ya tendrá EspoCRM y Chatwoot. La memoria del agente, la agrupación de mensajes y los vectores del RAG viven en la misma base. n8n tiene nodos nativos para la memoria y para pgvector. | El panel visual de pgvector es más pobre que el de Qdrant. Para millones de vectores rinde menos, pero una base de conocimiento de servicios es pequeña. |
| B. Postgres + Redis + Qdrant | 3 | Igual que los flujos de referencia. Redis es muy rápido para la agrupación. Qdrant tiene panel propio y escala a colecciones grandes. | Tres servicios que mantener y respaldar, más memoria y más superficie de fallo. |

Con la opción A, la agrupación de mensajes (nodos 7, 9 y 10) usa una tabla pequeña en Postgres, `buffer_mensajes`, en lugar de listas de Redis, con la misma lógica: guardar el texto, marcar el último `mensaje_id`, esperar, comparar y vaciar. Las tablas no se crean hasta que la dirección apruebe esta especificación.

Si en el futuro el volumen lo exige, se puede pasar a Qdrant sin tocar al agente: solo cambia el nodo del vector store.

## 4. Configuración no secreta

Un nodo Set al inicio de W1, `Configuración`, con datos que no son secretos:

| Campo | Ejemplo | Estado |
|---|---|---|
| `chatwoot_url` | URL base de Chatwoot | [POR VALIDAR] |
| `cuenta_id` | ID de la cuenta en Chatwoot | [POR VALIDAR] |
| `bandeja_id` | ID del buzón de WhatsApp | [POR VALIDAR] |
| `equipo_asesores_id` | Equipo de Chatwoot que recibe los traspasos | [POR VALIDAR] |
| `ventana_agrupacion_s` | 15 | RECOMENDACIÓN |
| `etiqueta_humano` | `humano` | RECOMENDACIÓN |

## 5. W1: flujo principal, nodo por nodo

```mermaid
flowchart TD
    A[1 Webhook] --> B[2 Configuración]
    B --> C[3 Normalizar mensaje]
    C --> D{4 ¿Le toca a la IA?}
    D -- no --> X[Fin]
    D -- sí --> E{5 Tipo de mensaje}
    E -- audio --> E1[Transcribir]
    E -- imagen --> E2[Describir]
    E -- otro adjunto --> E3[Texto de respaldo]
    E -- texto --> F
    E1 --> F[6 Texto final]
    E2 --> F
    E3 --> F
    F --> G[7 Guardar en buffer<br/>y marcar último ID]
    G --> H[8 Esperar ventana]
    H --> I{9 ¿Sigo siendo<br/>el último?}
    I -- no --> X
    I -- sí --> J[10 Leer y vaciar buffer]
    J --> K[11 Agente único]
    K -- error --> M[14 Respaldo:<br/>mensaje fijo + pasar a asesor]
    K --> L[12 Dividir respuesta]
    L --> N[13 Enviar partes<br/>con pausa]
```

| # | Nodo | Tipo n8n | Qué hace |
|---|---|---|---|
| 1 | Webhook | Webhook (POST) | Recibe el evento del webhook de la cuenta de Chatwoot (decisión 2026-12-06: se dispara en cualquier estado de la conversación). La opción *Only run if* deja pasar solo `event = message_created`, `message_type = incoming` y `private = false`; el resto no crea ejecución. La ruta es aleatoria y no se publica en el repositorio. |
| 2 | Configuración | Set | Datos de la sección 4. |
| 3 | Normalizar mensaje | Set | Extrae `cuenta_id`, `bandeja_id`, `conversacion_id`, `mensaje_id`, `contacto_id`, `telefono`, `nombre_perfil`, `texto`, `adjunto_tipo`, `adjunto_url`, `estado_conversacion` y `etiquetas`, con valores por defecto si falta algo. |
| 4 | ¿Le toca a la IA? | Filter | Pasa solo si `cuenta_id` y `bandeja_id` coinciden con la configuración y si `etiquetas` no incluye `humano`. No revisa el estado de la conversación (dirección, 2026-12-06). |
| 5 | Tipo de mensaje | Switch | Rutas: audio, imagen, otro adjunto y texto. **Siempre hay salida de respaldo** (corrige el error E9 de la referencia). |
| 5a | Transcribir | OpenAI (audio) | Descarga el audio y lo transcribe. |
| 5b | Describir | OpenAI (imagen) | Describe la imagen en una frase y le suma el texto que la acompañe. |
| 5c | Texto de respaldo | Set | `[El cliente envió un archivo de tipo <tipo>]` más el texto que haya. |
| 6 | Texto final | Set | Une las rutas en un único campo `texto_final`. |
| 7 | Guardar en buffer | Postgres (tabla `buffer_mensajes`) | Guarda el texto con `conversacion_id` y `mensaje_id`, y marca ese `mensaje_id` como el último de la conversación. Los registros caducan a los 10 min. |
| 8 | Esperar ventana | Wait | `ventana_agrupacion_s` segundos. |
| 9 | ¿Sigo siendo el último? | Postgres + If | Lee el último `mensaje_id` de la conversación. Si no es el mío, termina: otra ejecución responderá. Se compara **por ID, no por texto** (corrige E10). |
| 10 | Leer y vaciar buffer | Postgres | Lee los textos pendientes de la conversación en orden, los borra y los une con saltos de línea. |
| 11 | Agente único | AI Agent | Ver la sección 6. Error configurado como salida de error. |
| 12 | Dividir respuesta | Code | Separa la salida del agente por la línea `---`, quita las partes vacías y deja como máximo 4. **Sin otro LLM** (mejora 3 del análisis). |
| 13 | Enviar partes | Loop + HTTP Request + Wait | Por cada parte, `POST /api/v1/accounts/{cuenta_id}/conversations/{conversacion_id}/messages` con la credencial de Chatwoot; pausa de 1,5 s entre partes. El ID de cuenta sale de la configuración, no va escrito fijo (corrige E13). |
| 14 | Respaldo | Set + HTTP + Execute Workflow | Si falla el agente: envía "En un momento te atiende una persona de nuestro equipo 🙌" y llama a W3 con el motivo `error-ia`. |

Configuración del workflow: zona horaria `America/Bogota`, workflow de error = W4, guardar las ejecuciones con error.

## 6. Agente único

| Parámetro | Valor |
|---|---|
| Modelo | OpenAI ([`DEC-0004`](../../00-governance/decisions/DEC-0004-modelo-ia-openai.md)). [POR VALIDAR] Modelo concreto; la referencia usaba `gpt-4.1-mini`. Se elegirá entre los disponibles en la credencial al construir. |
| Memoria | Postgres Chat Memory, clave `wa:<telefono>`, ventana de 20 mensajes. La clave es el teléfono para conservar el contexto si el lead vuelve en otra conversación. |
| Máximo de iteraciones | 6 |
| Mensaje de usuario | Mensajes agrupados, más `Fecha y hora actual (Bogotá)`, más el nombre del perfil de WhatsApp |
| Herramientas | `guardar_calificacion` (W2) y `pasar_a_asesor` (W3) |

### 6.1 Herramientas

**`guardar_calificacion`** → W2. El modelo la usa cuando ya tiene los datos del triage, sea el resultado CUMPLE o NO CUMPLE.

| Entrada | Origen |
|---|---|
| `conversacion_id`, `telefono` | Fijos, desde el nodo 3 (el modelo no los inventa) |
| `nombre`, `edad`, `rango_ingresos`, `interes`, `ciudad` | El modelo, con lo que dijo el cliente |
| `resultado` | El modelo: `CUMPLE` o `NO_CUMPLE`, según [`CRITERIOS-CALIFICACION-LEADS.md`](../../02-business/commercial/CRITERIOS-CALIFICACION-LEADS.md) |
| `modalidad` | El modelo: `presencial` o `virtual` |
| `resumen` | El modelo, en una o dos frases |

Salida al modelo: `{ ok, mensaje }`.

W2 en EspoCRM ([ficha del CRM](../../04-technology/crm/README.md)):
1. `GET /api/v1/Lead` filtrando por `phoneNumber`.
2. Si existe, `PUT /api/v1/Lead/{id}`; si no, `POST /api/v1/Lead`. Así se evitan duplicados.
3. Los campos estándar son nombre, teléfono, `source`, `status` y `description`. Para edad, rango de ingresos, interés, ciudad, resultado, modalidad y el enlace a Chatwoot hacen falta campos personalizados. [POR VALIDAR] Hay que crearlos en EspoCRM con autorización explícita, y definir los valores de `source` y `status`.
4. Si EspoCRM falla, devuelve `ok: false` al modelo y deja una nota privada en Chatwoot con los datos, para que no se pierda el lead.

**`pasar_a_asesor`** → W3. El modelo la usa cuando el cliente pide hablar con una persona, cuando califica y la fase 2 de agendamiento aún no existe, cuando pregunta algo que el agente no debe responder, o cuando hay un problema.

| Entrada | Origen |
|---|---|
| `cuenta_id`, `conversacion_id`, `chatwoot_url`, `equipo_asesores_id` | Fijos, desde los nodos 2 y 3 |
| `motivo` | El modelo |

W3 hace tres cosas: deja una nota privada con el motivo y el resumen, agrega la etiqueta `humano` y asigna la conversación al equipo, y la cambia a estado `open`. Desde ahí la IA deja de responder (nodo 4).

### 6.2 Prompt del sistema (borrador v0)

```text
# Rol
Eres Laura, asistente virtual de Anfora Arquitectura Financiera
por WhatsApp. Atiendes a personas que escribieron después de ver un anuncio.
Hablas en español colombiano, cercano, claro y breve.

# Objetivo
Saludar, presentarte en una frase y hacer el triage inicial para saber si la
persona encaja con una asesoría financiera personalizada y gratuita.

# Triage (una pregunta a la vez)
1. Nombre.
2. Edad.
3. Si sus ingresos mensuales son de 5 millones o más, o menos de 5 millones.
4. Qué le interesó para pedir la asesoría.
5. Ciudad o municipio donde vive.
Calificación:
- 5 millones o más: CUMPLE.
- Menos de 5 millones: NO CUMPLE.
El interés no descarta: regístralo para orientar al asesor.

# Cuando termines el triage
- Usa la herramienta guardar_calificacion con todos los datos.
- Si CUMPLE: dile que un asesor lo contactará para coordinar la asesoría y usa
  pasar_a_asesor con el motivo "lead calificado".
- Si NO CUMPLE: despídete con amabilidad y explica que por ahora el servicio no
  se ajusta a su situación.

# Reglas
- No des precios, cifras de rentabilidad ni asesoría financiera concreta.
- Si no sabes algo, di que el asesor lo resolverá en la asesoría.
- Si la persona pide hablar con alguien, usa pasar_a_asesor de inmediato.
- Si te preguntan si eres una IA, responde que sí.
- [POR VALIDAR: aviso de tratamiento de datos antes de pedir edad e ingresos].
- [POR VALIDAR con cumplimiento: cómo se nombra el producto].

# Formato de respuesta
- Mensajes cortos, como en WhatsApp.
- Si necesitas enviar más de un mensaje, sepáralos con una línea que solo diga ---
- Máximo 3 mensajes por respuesta.
```

## 7. W4: alertas de error

Workflow con Error Trigger. Envía el nombre del workflow, el nodo que falló, el mensaje de error y el enlace a la ejecución. Canal de aviso: **Telegram** (dirección, 2026-12-05), con la credencial `Telegram Laura Anfora` y el chat de alertas definido en la configuración. No incluye datos personales del lead, solo el ID de la conversación.

## 8. Casos de prueba (antes de pasar a PROD)

| # | Caso | Resultado esperado |
|---|---|---|
| T1 | Lead con 5 millones o más | Triage completo, lead creado en EspoCRM con CUMPLE, pasa a asesor |
| T2 | Lead con menos de 5 millones | Triage, lead creado en EspoCRM con NO_CUMPLE, despedida amable |
| T3 | El mismo lead escribe otra vez | Se actualiza el lead existente en EspoCRM; no se duplica |
| T4 | Pide hablar con una persona | Pasa a asesor de inmediato |
| T5 | Envía un audio | Lo entiende y responde al contenido |
| T6 | Envía una imagen | Responde con base en la descripción |
| T7 | Envía un PDF o una ubicación | Respuesta de respaldo, no se pierde el mensaje |
| T8 | Tres mensajes en menos de 15 s | Una sola respuesta que atiende los tres |
| T9 | Dos mensajes iguales ("sí", "sí") | Una sola respuesta |
| T10 | Conversación con etiqueta `humano` o abierta | La IA no responde |
| T11 | Falla la API de OpenAI | Mensaje de respaldo, pasa a asesor y llega la alerta de W4 |
| T12 | El lead vuelve días después | El agente recuerda lo hablado (memoria por teléfono) |

## 9. Pendientes que bloquean la construcción

| Pendiente | Bloquea | Referencia |
|---|---|---|
| ~~Umbral de ingresos~~ | Resuelto: mínimo 5 millones | [`CRITERIOS-CALIFICACION-LEADS.md`](../../02-business/commercial/CRITERIOS-CALIFICACION-LEADS.md) |
| ~~Si el interés también descarta~~ | Resuelto: no descarta | Mismo documento |
| EspoCRM: versión, usuario API, campos personalizados y valores de `source` y `status` | W2 | [Ficha del CRM](../../04-technology/crm/README.md) |
| ~~Datos de Chatwoot (URL, cuenta, bandeja, equipo)~~ Resuelto. Falta conectar el webhook de la cuenta | W1 | [`WORKFLOWS-N8N.md`](WORKFLOWS-N8N.md), sección 4 |
| Instalar Postgres con pgvector (D8 decidida, [`DEC-0005`](../../00-governance/decisions/DEC-0005-postgres-pgvector-para-el-agente.md)) y definir dónde (D1) | W1 (memoria y agrupación) | Sección 3.1 |
| ~~Nombre del asistente y nombre comercial~~ | Resuelto: Laura, de Anfora Arquitectura Financiera | — |
| Aviso de tratamiento de datos | Prompt | P10 |
| Revisión de cumplimiento sobre cómo se nombra el producto | Prompt | Análisis de referencia, sección 6 |
| ~~Canal de alertas Telegram: bot, credencial `Telegram Laura Anfora` y `chat_id`~~ (hecho el 2026-12-09) | W4 | Sección 7 y guía, sección 4.1 |
| Aprobación de esta especificación y orden de construir | Todo | — |
