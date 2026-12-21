---
id: PROJ-0002
titulo: Workflows de n8n de Laura (producción)
estado: POR VALIDAR
fase: EN DESARROLLO
dominio: tecnologia-seguridad
ambito: Inventario y funcionamiento de los workflows del PROJ-0002 en n8n
fuente: "Construidos por Claude Code desde el 2026-12-05 con orden explícita de la dirección para cada cambio"
ultima_actualizacion: 2026-12-16
---

# Workflows de n8n de Laura

> **Estado (2026-12-16):** todos los workflows están en producción, con el sufijo `| PROD`. Laura atiende el WhatsApp de Ánfora, hace el triage, crea el lead en EspoCRM, agenda, reagenda y cancela la asesoría virtual, y escala a la gerente lo que no puede resolver. Se valida en producción con conversaciones reales (dirección, 2026-12-16); por eso sigue POR VALIDAR.
>
> Por ser un repositorio público, aquí **no** se documentan URLs de webhooks, tokens, `chat_id` de Telegram ni datos de clientes. Cada cambio publicado queda con nombre y descripción en el historial de versiones de n8n.

## 1. Inventario

| Workflow en n8n | ID | Tipo | Función |
|---|---|---|---|
| `PROJ-0002 \| Atención WhatsApp \| PROD` | `1NiAtHKxidjEoC9b` | Webhook de Chatwoot | Flujo principal: recibe, entiende, agrupa, consulta el CRM, captura el anuncio de origen y responde con Laura (sección 2) |
| `PROJ-0002 \| Herramienta registrar triage \| PROD` | `9TuyGVolMB0x0XRc` | Subflujo (herramienta) | `registrar_triage`: deja el triage como nota privada en la conversación |
| `PROJ-0002 \| Herramienta buscar horarios \| PROD` | `CSbULASvyQLYvprT` | Subflujo (herramienta) + webhook de prueba desactivado | `buscar_horarios`: usa el consultor del lead o le asigna uno por turno entre los disponibles, crea el lead en **Prospecto** y devuelve 2 horarios de 1 hora en los próximos 20 días. Avisa a la gerente si no hay agenda para reagendar y avisa en alertas de error si un asesor con ficha activa no puede recibir citas (sección 2.4) |
| `PROJ-0002 \| Herramienta agendar asesoría \| PROD` | `WbQu7M2xVcW5FhDi` | Subflujo (herramienta) | `agendar_asesoria`: valida que el espacio siga libre, crea el evento con Meet en el calendario del consultor invitando al lead, pasa el lead a **Agendado** y crea la reunión en EspoCRM |
| `PROJ-0002 \| Herramienta reagendar asesoría \| PROD` | `hWJDcEtjvg6VTEnN` | Subflujo (herramienta) | `reagendar_asesoria`: mueve la asesoría al nuevo horario del mismo consultor (mismo evento y mismo Meet) y actualiza reunión y lead |
| `PROJ-0002 \| Herramienta cancelar asesoría \| PROD` | `WQbYTYJAPUpzBxgu` | Subflujo (herramienta) | `cancelar_asesoria`: borra el evento (Google avisa a los invitados), deja la reunión en Cancelada y anota el motivo en el lead. No cambia el estado del lead (A27, pendiente) |
| `PROJ-0002 \| Herramienta escalar a gerente \| PROD` | `YMMgrY6FyuM6sfyI` | Subflujo (herramienta) | `escalar_a_gerente`: nota privada en Chatwoot y aviso a la gerente por Telegram. **No pone la etiqueta `humano`**: Laura sigue atendiendo (A34, 2026-12-15) |
| `PROJ-0002 \| Avisar a la gerente \| PROD` | `IqyaCu20a8A36k9m` | Subflujo | Envía el aviso por Telegram con la información del lead (A30). Lo usan escalar a gerente y buscar horarios |
| `PROJ-0002 \| Seguimientos de Laura \| PROD` | `BSMbeMlByFRbHcSV` | Cada 10 minutos | Retoma de conversación ([`DISENO-RETOMA.md`](DISENO-RETOMA.md)) |
| `PROJ-0002 \| Sincronizar KB \| PROD` | `bNz4HzdcWLbaaGmF` | Aviso de GitHub + nocturno + manual | Copia la base de conocimiento de `main` a pgvector ([`DISENO-RAG.md`](DISENO-RAG.md)) |
| `PROJ-0002 \| Alertas de error \| PROD` | `Z3szo9YnOHH23JHx` | Error workflow | Avisa por Telegram cuando falla un workflow del proyecto |
| `PROJ-0002 \| Verificar consultores \| PROD` | `75sPsBh7QeoiLg8A` | Manual | Solo lectura: qué consultores están listos para agendar. Sin publicar |
| `PROJ-0002 \| Preparación Postgres \| PROD` | `eblKdRC3zBnFr3W4` | Manual | Crea las tablas del agente. Sin publicar |
| `PROJ-0002 \| Herramienta pasar a asesor \| PROD` | `wGEHYZGjUv0mxPIs` | Subflujo | **HISTÓRICO.** Reemplazado por `escalar_a_gerente`. Despublicado el 2026-12-16; ningún flujo lo llama |

Credenciales usadas (solo los nombres): `Chatwoot API Anfora`, `OpenAI Anfora`, `Postgres Anfora`, `CRM Anfora`, `Google Calendar Anfora` y `Telegram Laura Anfora`.

## 2. Flujo principal, por etapas

1. **Recibir y filtrar:** el webhook solo acepta `message_created` entrantes y no privados, de la cuenta 1 y la bandeja 1. Laura responde en cualquier estado de la conversación. **Solo se apaga si la conversación tiene la etiqueta `humano`**, que pone a mano una persona del equipo.
2. **Entender el mensaje:** transcribe los audios y describe las imágenes. Los demás adjuntos se convierten en un texto de respaldo, para que ningún mensaje se pierda.
3. **Anuncio de origen:** si el mensaje trae los datos de un anuncio de Meta (solo llegan en el primero), los guarda en el lead o en la conversación (sección 2.3).
4. **Agrupar mensajes:** cada mensaje se guarda en `buffer_mensajes`. Después de 15 s solo continúa la ejecución del último mensaje, que une los textos pendientes.
5. **Contexto para Laura:** lee en EspoCRM si el teléfono ya es lead (nombre, estado, consultor, próxima asesoría), los mensajes recientes de asesores en Chatwoot y el **origen** (anuncio de Meta o desconocido). El nombre del perfil de WhatsApp ya no se le pasa (A32).
6. **Laura responde:**
   - Agente de IA de OpenAI con memoria en Postgres por teléfono (últimos 20 mensajes).
   - Herramientas: `consultar_informacion`, `registrar_triage`, `buscar_horarios`, `agendar_asesoria`, `reagendar_asesoria`, `cancelar_asesoria` y `escalar_a_gerente`.
   - Desde la v9.3, Laura responde en un solo mensaje, porque Meta cobra por cada mensaje enviado. El flujo todavía sabe partir la respuesta por líneas `---` y enviarla con una pausa entre mensajes, pero el prompt le pide no usarlas.
   - **Si el agente falla:** envía "Disculpa, tuve un inconveniente para responderte. Ya le avisé a nuestro equipo y alguien se comunicará contigo pronto 🙌" y escala a la gerente. No pone la etiqueta `humano`.
7. **Retoma:** registra el mensaje del cliente y programa el seguimiento según la marca `[seguimiento: si/no]` de Laura.

El prompt está en [`09-ai/prompts/laura-system-prompt.md`](../../09-ai/prompts/laura-system-prompt.md) (v9.4, publicada el 2026-12-21).

## 2.1 Memoria y `#reinicio`

- **Memoria:** tabla `n8n_chat_histories`, con clave `wa:<teléfono>`. Laura recuerda al lead aunque Chatwoot abra una conversación nueva.
- **Mensajes de asesores:** antes de responder, Laura recibe los últimos mensajes no privados escritos por personas del equipo, para no repetir ni contradecir.
- **`#reinicio`:** una nota privada con ese texto exacto borra la memoria de Laura para ese teléfono, vacía el buffer, quita la etiqueta `humano` si la tenía (desde el 2026-12-17) y deja una nota de confirmación. Sirve también para repetir pruebas con el mismo número.
- [POR VALIDAR] Cuánto tiempo se conservan los datos personales en la memoria.

## 2.2 Escalamiento a la gerente

- Laura escala solo si la persona de verdad necesita a alguien del equipo y ella no puede ayudar, si se queja, si no se puede agendar o en los casos especiales del prompt. Pedir un asesor no basta: primero pregunta por qué (A34).
- `escalar_a_gerente` deja una nota privada en Chatwoot y avisa por Telegram. Laura le dice a la persona que alguien del equipo se comunicará con ella y **sigue respondiendo**.
- **Si alguien del equipo va a escribirle por WhatsApp**, pone la etiqueta `humano` en Chatwoot para que Laura deje de responder. El aviso de Telegram lo recuerda.
- Si `agendar_asesoria` responde que el lead ya no está en el CRM, Laura vuelve a buscar horarios (lo crea de nuevo) y reintenta una vez antes de escalar (prompt v9.1).

## 2.3 Anuncio de origen (Meta)

Detalle en [`DISENO-AGENDA.md`](DISENO-AGENDA.md), sección 3.6.
- Ya es lead: el ID del anuncio se agrega a `cCodigoAnuncio` (varios valores, sin repetir), la fuente queda en Meta Ads y se deja una nota en el lead.
- Todavía no es lead: se guarda en los atributos de la conversación en Chatwoot y `buscar_horarios` lo pasa al lead al crearlo.
- [POR VALIDAR] Probado con datos simulados; falta la prueba con un anuncio real, cuando haya campaña activa.
- Respaldo por texto (2026-12-21): en las conversaciones del 17 al 21 de diciembre Meta no entregó los datos del anuncio, aunque casi todas empezaban con el texto precargado del anuncio. Por eso, si el mensaje trae "quiero conocer la renta por hospitalización", el nodo **Contexto del CRM** le dice a Laura que llegó por ese anuncio. Esto solo orienta a Laura: no guarda el ID del anuncio en el lead. Si cambia el texto del anuncio, hay que cambiarlo en ese nodo.

## 2.4 Avisos por Telegram

| Aviso | Cuándo | Chat |
|---|---|---|
| Escalamiento | Laura usa `escalar_a_gerente` o falla el agente | Gerente |
| Sin agenda para reagendar | El consultor no tiene espacio en 20 días (A23) | Gerente |
| Asesor que no puede recibir citas | Ficha activa, pero sin correo en el CRM, sin calendario compartido con permiso de cambios, usuario inactivo o ficha sin horarios (A36). Máximo una vez al día por asesor | Alertas de error |
| Error de un workflow | Falla cualquier workflow del proyecto | Alertas de error |

Mientras la dirección valida que el sistema esté estable, los dos chats son el mismo y no es el de la gerente. Cuando lo decida, se cambia el `chat_id` en n8n.

## 3. Asesores habilitados para agendar

Un asesor recibe leads de Laura solo si cumple todo esto ([`DISENO-AGENDA.md`](DISENO-AGENDA.md), sección 4):
1. Ficha de **Agendamiento automático** activa en EspoCRM, con horarios.
2. Usuario activo en EspoCRM, en un equipo que comparta con el usuario de API.
3. Correo en su usuario de EspoCRM, **el mismo** del calendario que comparte.
4. Su calendario principal de Google compartido con la cuenta de Laura con permiso "Hacer cambios en los eventos".

Si falta algo, queda por fuera de la rotación y llega el aviso de la sección 2.4.

## 4. Dónde se pule cada cosa

- **Prompt:** la fuente de verdad es [`laura-system-prompt.md`](../../09-ai/prompts/laura-system-prompt.md). Se edita ahí, la dirección lo aprueba y se copia al nodo **Agente Laura → Options → System Message**.
- **Mensaje de respaldo:** nodo **Mensaje de respaldo** del flujo principal.
- **Ventana de agrupación:** nodo **Configuración**.
- **Texto de los avisos a la gerente:** subflujo **Avisar a la gerente** y nodo **Avisar a la gerente** de cada herramienta.

## 5. Pruebas en producción

La dirección decidió probar en caliente (2026-12-16). Qué revisar en las primeras conversaciones:

| # | Caso | Qué debe pasar |
|---|---|---|
| T1 | Primer mensaje sin anuncio | Saluda según la hora, sin nombre, no menciona anuncios y pregunta en qué la puede ayudar (sin "qué te trae por acá") |
| T2 | Pedir agendar | Explica que puede hablar gratis con un asesor; pide el nombre completo junto con ciudad, edad e ingresos |
| T3 | Ingresos entre 5 y 7 o más de 7 millones | Crea el lead, ofrece 2 horarios, pide el correo, agenda y confirma con el enlace de Meet |
| T4 | Ingresos de menos de 5 millones | No pide más datos; se despide con amabilidad y no agenda |
| T5 | "Quiero hablar con un asesor" | Pregunta por qué y sigue atendiendo; no escala de una vez |
| T6 | Insistir con algo que Laura no resuelve | Escala, dice que alguien se comunicará; aviso en Telegram; sin etiqueta `humano`; Laura sigue respondiendo |
| T7 | Reagendar y cancelar | Lo hace Laura con el mismo consultor |
| T8 | Poner la etiqueta `humano` a mano | Laura deja de responder; al quitarla vuelve |
| T9 | Entrar desde un anuncio de Meta (con campaña activa) | Laura sabe que vino por el anuncio; el ID queda en el lead |
| T10 | Escribir "Hola, quiero conocer la renta por hospitalización" | Un solo mensaje corto: saludo, presentación, el asesor se lo explica gratis por videollamada y una sola pregunta para agendar. No describe coberturas ni habla de rentabilidad |
| T11 | No responder durante 30 minutos | La retoma no usa el nombre del perfil de WhatsApp, retoma solo lo pendiente y no describe coberturas |

## 6. Pendientes conocidos

- Decisiones de la dirección con la gerente: A27, P16, estado "Cancelada" en la lista de reuniones canceladas del CRM y revisión de KB-0003 ([`DISENO-AGENDA.md`](DISENO-AGENDA.md)).
- Prueba con anuncio real de Meta.
- Hallazgos de la revisión de conversaciones del 2026-12-21 que dependen de la dirección o de la gerente:
  - Texto aprobado sobre la renta por hospitalización para la base de conocimiento (una o dos frases, sin aseguradora, montos ni coberturas). Mientras no exista, Laura dice que el asesor lo explica en la reunión.
  - En la base de conocimiento, la búsqueda de "renta" devuelve el fragmento de rentabilidad. La v9.4 le pide a Laura ignorarlo; falta corregirlo en la base.
  - Qué hacer con quien no puede o no quiere una videollamada (por ejemplo, llamada telefónica o escalar).
  - Segmentación del anuncio: de las personas que dieron sus ingresos, la gran mayoría gana menos de 5 millones.
- Pasar los avisos al chat de la gerente cuando la dirección lo decida.
- Revisión jurídica de los horarios de contacto (Ley 2300 de 2023, [`DEC-0008`](../../00-governance/decisions/DEC-0008-laura-responde-a-cualquier-hora.md)) y aviso de tratamiento de datos (P10).
- Plazo de conservación de la memoria de Laura.
- El aviso de GitHub de Sincronizar KB todavía no verifica la firma (`DEC-0002`).
