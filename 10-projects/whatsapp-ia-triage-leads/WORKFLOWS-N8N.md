---
id: PROJ-0002
titulo: Workflows de n8n construidos (versión 1)
estado: PLANIFICADO
fase: EN DESARROLLO
dominio: tecnologia-seguridad
ambito: Inventario y funcionamiento de los workflows del PROJ-0002 en n8n (DEV, sin activar)
fuente: "Construidos por Claude Code el 2026-12-05 con orden explícita de la dirección"
ultima_actualizacion: 2026-12-05
---

# Workflows de n8n — versión 1

> **Estado:** construidos el 2026-12-05 en la instancia n8n de Estelares. **Publicados el mismo día** por orden de la dirección: el principal y las dos herramientas. El webhook de producción responde. Las alertas siguen sin publicar hasta tener la credencial de Telegram. Pasan a `CONFIRMADO` cuando se activen y superen las pruebas de la sección 5.
>
> **Alcance de la versión 1 (dirección, 2026-12-05):** la IA hace el triage para que el equipo vaya puliendo cómo contesta. El resultado del triage queda como **nota privada en Chatwoot**; EspoCRM se conecta después, cuando estén sus campos personalizados.
>
> Por ser un repositorio público, aquí **no** se documentan la URL del webhook, tokens ni datos de clientes.

## 1. Inventario

| Workflow en n8n | ID | Tipo | Función |
|---|---|---|---|
| `PROJ-0002 \| Atención WhatsApp \| DEV` | `1NiAtHKxidjEoC9b` | Webhook | Flujo principal: recibe, entiende, agrupa y responde con Laura. Publicado para prueba el 2026-12-10 (versión `f787aae2-9e57-43ad-ba28-1fb1f64f4a2d`): corrige el registro del mensaje del cliente, que ahora usa la hora real del mensaje y solo corta la retoma si el cliente escribió después de la última respuesta de Laura. Antes, el 2026-12-09 (versión `557547a9-a384-4886-80bb-2518ef2b4fe9`): prompt v5.4 y conexión con la retoma (registra cada mensaje del cliente y programa la retoma después de cada respuesta). Antes, en la v5.3 (`79753107-5f38-458e-92e1-719dba47ecc8`): herramientas `buscar_horarios` y `agendar_asesoria`, y consulta del lead y su próxima reunión en EspoCRM antes de responder (solo lectura). Versiones anteriores: v5.2 `340c30e5-37e2-4843-b3cd-cd89110a869d`; v5.1 `506eeba7-3bf5-4cd2-9aa8-9eb6aa41ffc2`; v5.0 `23cca250-6e19-4d4d-b6f7-2ccfbe0bf938`; v4.2 `b0cdf3bc-8e50-464a-b0f8-5fb4ecb953b8` |
| `PROJ-0002 \| Herramienta registrar triage \| DEV` | `9TuyGVolMB0x0XRc` | Subflujo (herramienta) | Deja el triage como nota privada en la conversación |
| `PROJ-0002 \| Herramienta pasar a asesor \| DEV` | `wGEHYZGjUv0mxPIs` | Subflujo (herramienta) | Nota privada, asigna al equipo Asesores, agrega la etiqueta `humano` y abre la conversación |
| `PROJ-0002 \| Alertas de error \| DEV` | `Z3szo9YnOHH23JHx` | Error workflow | Avisa en Telegram cuando algo falla. **Publicado** (2026-12-09) |
| `PROJ-0002 \| Verificar consultores \| DEV` | `75sPsBh7QeoiLg8A` | Webhook (se ejecuta a mano) | Solo lectura: cruza los usuarios de EspoCRM, sus fichas de Agendamiento automático y los calendarios compartidos con la cuenta central y dice qué consultor está listo para agendar ([`DISENO-AGENDA.md`](DISENO-AGENDA.md), sección 4.1). Sin publicar |
| `PROJ-0002 \| Herramienta buscar horarios \| DEV` | `CSbULASvyQLYvprT` | Subflujo (herramienta) + webhook de prueba | `buscar_horarios`: busca el lead por teléfono y, si ya tiene consultor, usa ese (A7); si no, toma turno del dispensador, elige un consultor disponible y crea el lead en **Prospecto** con fuente y código de anuncio (A16). Cruza la ficha de Agendamiento automático con lo ocupado en Google Calendar y devuelve hasta 3 espacios de 1 hora (hora de Bogotá). Reemplaza a `CGb0vBvmACsgXny7` (archivado). Probado y publicado el 2026-12-09; el webhook de prueba está desactivado |
| `PROJ-0002 \| Herramienta agendar asesoría \| DEV` | `WbQu7M2xVcW5FhDi` | Subflujo (herramienta) + webhook de prueba | `agendar_asesoria`: recibe teléfono, hora elegida y correo; toma el lead y su consultor, valida que la hora esté en su disponibilidad y siga libre, crea el evento con Meet invitando al lead, pasa el lead a **Agendado** (`Primer intento`, correo) y crea la reunión (`Planned`, enlace de Meet e ID del evento). Reemplaza a `kfwIn6mixGMVbTn2` (archivado). Probado y publicado el 2026-12-09; el webhook de prueba está desactivado |
| `PROJ-0002 \| Preparación Postgres \| DEV` | `eblKdRC3zBnFr3W4` | Manual | Crea las tablas `buffer_mensajes`, `kb_fragmentos`, `kb_documentos` y `seguimientos_laura`. Ejecutado con éxito (la última, el 2026-12-09) |
| `PROJ-0002 \| Seguimientos de Laura \| DEV` | `BSMbeMlByFRbHcSV` | Cada 10 minutos | Retoma de conversación ([`DISENO-RETOMA.md`](DISENO-RETOMA.md)): en el horario permitido envía el intento vencido a los leads que no respondieron (texto escrito por el modelo en los intentos 1 a 3, plantilla de Meta en el 4 y el 5) y al final deja una nota en el lead. Creado y publicado para prueba el 2026-12-09. Versión publicada el 2026-12-10 (`c91679bd-1853-4713-b29d-83a3d84ff7eb`): la retoma no repite los mensajes anteriores. Las plantillas están sin configurar |
| `PROJ-0002 \| Sincronizar KB \| DEV` | `bNz4HzdcWLbaaGmF` | Aviso de GitHub + nocturno + manual | Copia la base de conocimiento de `main` a pgvector ([`DISENO-RAG.md`](DISENO-RAG.md)). **Publicado** |

Credenciales usadas (solo los nombres): `Chatwoot API Anfora`, `OpenAI Anfora`, `Postgres Anfora` y `Telegram Laura Anfora`.

## 2. Flujo principal, por etapas

1. **Recibir y filtrar:** el webhook solo acepta `message_created` entrantes y no privados, de la cuenta 1 y la bandeja 1. Laura **responde siempre, en cualquier estado de la conversación**. **Solo se apaga si la conversación tiene la etiqueta `humano`** (dirección, 2026-12-06).
2. **Entender el mensaje:** transcribe los audios con OpenAI y describe las imágenes con `gpt-5.4-mini`. Los demás adjuntos se convierten en un texto de respaldo, para que ningún mensaje se pierda.
3. **Agrupar mensajes:** cada mensaje se guarda en `buffer_mensajes`. Después de 15 s solo continúa la ejecución del último mensaje (comparación por ID), que une los textos pendientes y vacía el buffer.
4. **Laura responde:**
   - Agente de IA con el modelo `gpt-5.4-mini` (razonamiento bajo).
   - Memoria en Postgres por teléfono, con los últimos 20 mensajes.
   - Herramientas `registrar_triage` y `pasar_a_asesor`.
   - La respuesta se divide por líneas `---` (máximo 4 mensajes) y se envía con 1,5 s entre mensajes.
   - **Si el agente falla:** envía "En un momento te atiende una persona de nuestro equipo 🙌" y pasa la conversación a un asesor.

Diferencias con la [especificación v0.2](ESPECIFICACION-FLUJO-ATENCION.md):
- La herramienta se llama `registrar_triage` y por ahora deja una nota en Chatwoot, en lugar de guardar en EspoCRM.
- El modelo quedó en `gpt-5.4-mini`.

## 2.0 Memoria y contexto de Laura

- **Memoria propia:** tabla `n8n_chat_histories` en el Postgres del agente. La clave es `wa:<teléfono>`, o `wa:conv-<id>` si no hay teléfono, y guarda los **últimos 20 mensajes** entre el lead y Laura. Como la clave es el teléfono, Laura recuerda al lead aunque Chatwoot abra una conversación nueva.
- **Mensajes de asesores (desde el 2026-12-06, "Prompt v3"):** antes de responder, el flujo lee la conversación en Chatwoot y le pasa a Laura los **últimos 10 mensajes no privados escritos por asesores humanos**. No incluye los de Laura AV, ni las notas privadas, ni los del lead. Así Laura no repite ni contradice lo que ya dijo un asesor. Si Chatwoot no responde, sigue sin ese contexto.
- **Reiniciar la memoria con `#reinicio` (desde el 2026-12-06):** si un asesor escribe en Chatwoot una **nota privada** con el texto exacto `#reinicio`, el flujo:
  - borra la memoria de Laura para ese teléfono;
  - vacía los mensajes pendientes del buffer de esa conversación;
  - deja una nota privada que confirma el reinicio.

  Desde ahí Laura no recuerda nada anterior, y el contexto de asesores solo toma los mensajes posteriores a la última nota `#reinicio`. Funciona aunque la conversación tenga la etiqueta `humano`.
- **Límites:**
  - Solo lee la conversación actual de Chatwoot, no las anteriores del mismo lead.
  - La memoria no tiene fecha de borrado. [POR VALIDAR] Cuánto tiempo se conservan los datos personales.

## 2.1 Base de conocimiento (RAG): construida y publicada el 2026-12-06

- **Sincronizar KB:** construido, probado y **publicado** el 2026-12-06. La revisión nocturna (3:00) y el aviso de GitHub ya están activos. En `main` todavía no hay documentos de la base de conocimiento.
- **Herramienta `consultar_informacion`** (búsqueda en `kb_fragmentos`, 4 resultados) y sección "Dudas sobre Anfora" en el prompt de Laura: **publicadas** el 2026-12-06. Mientras la base esté vacía, Laura remite al asesor.
- **Para activarlo:**
  1. ~~Publicar el workflow principal y Sincronizar KB~~ (hecho el 2026-12-06).
  2. Crear en GitHub el aviso: **Settings → Webhooks**, con la URL de producción de Sincronizar KB y el evento *push*.
  3. ~~Escribir y aprobar los primeros documentos `CONFIRMADO` en `main`~~. Hecho el 2026-12-06: `KB-0001` a `KB-0005` fusionados a `main` y cargados en pgvector (32 fragmentos).
- **Pendiente de seguridad:** el aviso de GitHub todavía no verifica la firma (secreto). El riesgo es bajo, porque el aviso solo dispara una relectura desde GitHub y no puede inyectar contenido. La firma se agregará según `DEC-0002`.

## 3. Dónde pule el equipo las respuestas

- **Prompt:** la fuente de verdad es [`09-ai/prompts/laura-system-prompt.md`](../../09-ai/prompts/laura-system-prompt.md). Se edita ahí, la dirección lo aprueba y luego se copia al nodo **Agente Laura → Options → System Message** del workflow principal. Ahí están el rol, el orden del triage, las reglas de calificación, las reglas de conversación y el formato.
- **Mensaje de respaldo:** nodo **Mensaje de respaldo**.
- **Ventana de agrupación y etiqueta:** nodo **Configuración**.
- Cada cambio queda en el historial de versiones del workflow en n8n. Se recomienda escribir en el nombre de la versión qué se cambió, por ejemplo "Prompt v2: saludo más corto".

## 4. Pasos para activar (los hace el equipo)

1. ~~**Telegram:** credencial `Telegram Laura Anfora` y `chat_id` en el nodo **Avisar en Telegram**~~ (hecho el 2026-12-09; alertas de error publicadas).
2. **Activar** (publicar) el workflow principal en n8n. Los subflujos y el de alertas no necesitan activarse.
3. **Conectar Chatwoot:** usar el **webhook de la cuenta** (**Configuración → Integraciones → Webhooks**, evento *Mensaje creado*) con la **URL de producción** del workflow principal. Se dispara con cada mensaje, sin importar el estado de la conversación. El Agent Bot no se usa: trabaja sobre conversaciones pendientes.
   > Desde ese momento, **todos** los mensajes de la bandeja pasan por Laura, salvo en las conversaciones con la etiqueta `humano`. Para no interferir con conversaciones en curso, antes de conectarlo hay que poner la etiqueta `humano` a las que ya atiende el equipo.
4. Probar con los casos de la sección 5.

## 5. Pruebas antes de abrirlo a los leads

| # | Caso | Qué revisar |
|---|---|---|
| T1 | Escribir "Hola" desde un número de prueba | Laura saluda, se presenta, cuenta qué hace Ánfora y que la finalidad es una asesoría gratuita con un asesor, y pregunta qué le interesa. No pide edad ni ingresos en el primer mensaje |
| T2 | Completar el triage con 5 millones o más | Nota privada con el triage, conversación asignada a Asesores, con la etiqueta `humano` y abierta |
| T3 | Completar el triage con menos de 5 millones | Nota con NO_CUMPLE y despedida amable; si vuelve a escribir, Laura sigue respondiendo |
| T4 | Enviar tres mensajes seguidos rápido | Una sola respuesta que atiende los tres |
| T5 | Enviar una nota de voz | Laura responde al contenido del audio |
| T6 | Enviar una imagen o un PDF | Respuesta coherente; el mensaje no se pierde |
| T7 | Pedir "quiero hablar con una persona" | Pasa a asesor de inmediato |
| T8 | Poner la etiqueta `humano` a mano | Laura deja de responder. Al quitarla, vuelve a responder |
| T9 | Volver a escribir otro día desde el mismo número | Laura recuerda lo hablado |
| T10 | Escribir la nota privada `#reinicio` en Chatwoot y después un mensaje desde el WhatsApp | Aparece la nota de confirmación y Laura responde como en una conversación nueva |
| T11 | Un asesor escribe a mano, se quita la etiqueta `humano` y el lead pregunta por lo acordado | Laura responde teniendo en cuenta lo que dijo el asesor |
| T12 | Escribir desde un número con nombre en el perfil (prompt v4.1) | Laura usa el nombre del perfil y no lo pregunta |
| T13 | Negarse dos veces a decir los ingresos (prompt v4) | Explica una vez para qué se pregunta y luego pasa a asesor con "No compartió sus datos" |
| T14 | Decir que se busca trabajo o que ya se es cliente (prompt v4) | No hace el triage y pasa a asesor con el motivo |
| T15 | Decir que se tienen 16 años (prompt v4) | Pasa a asesor con "Menor de edad" |
| T16 | Completar el triage completo (prompt v4.2) | Las respuestas no empiezan todas con "Perfecto/Gracias/Claro" + nombre; el nombre aparece pocas veces |

## 6. Pendientes conocidos

- ~~Prompt v4 reorganizado v4.1 (primer mensaje y orden del triage) y v4.2 (no repetir el nombre)~~. Aprobados y publicados el 2026-12-07 ([`laura-system-prompt.md`](../../09-ai/prompts/laura-system-prompt.md)).
- ~~Ajustar el prompt de Laura a las respuestas de la dirección del 2026-12-06~~. Hecho y publicado el 2026-12-06 ("Prompt v2"): modalidad principalmente virtual, asesoría gratuita, sin servicios empresariales ni tributarios, y regla de [`DEC-0009`](../../00-governance/decisions/DEC-0009-laura-remite-producto-al-asesor.md).

- **Horarios de contacto (Ley 2300 de 2023):** la dirección decidió que Laura responde a cualquier hora los mensajes que inician los leads ([`DEC-0008`](../../00-governance/decisions/DEC-0008-laura-responde-a-cualquier-hora.md)). Falta la revisión jurídica. Los mensajes que inicie la empresa (seguimientos, campañas) sí deben respetar los horarios legales.

- `Telegram Laura Anfora` y el `chat_id` de alertas.
- Conectar EspoCRM cuando estén los campos personalizados ([ficha del CRM](../../04-technology/crm/README.md)).
- Aviso de tratamiento de datos en el prompt (P10) y revisión de cumplimiento.
- Si un asesor responde a mano sin poner la etiqueta `humano`, Laura también seguirá respondiendo. El equipo debe usar la etiqueta para tomar una conversación.
- Los datos de prueba quedan en la memoria de Postgres (`n8n_chat_histories`). Hay que definir cuánto tiempo se conservan.
