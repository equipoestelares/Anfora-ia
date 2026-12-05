---
id: PROJ-0001
titulo: Workflows de n8n construidos (versión 1)
estado: PLANIFICADO
fase: EN DESARROLLO
dominio: tecnologia-seguridad
ambito: Inventario y funcionamiento de los workflows del PROJ-0001 en n8n (DEV, sin activar)
fuente: "Construidos por Claude Code el 2026-12-05 con orden explícita de la dirección"
ultima_actualizacion: 2026-12-05
---

# Workflows de n8n — versión 1

> **Estado:** construidos el 2026-12-05 en la instancia n8n de Estelares, **sin activar**. Pasan a `CONFIRMADO` cuando se activen y superen las pruebas de la sección 5.
>
> **Alcance de la versión 1 (dirección, 2026-12-05):** la IA hace el triage para que el equipo vaya puliendo cómo contesta. El resultado del triage queda como **nota privada en Chatwoot**; EspoCRM se conecta después, cuando estén sus campos personalizados.
>
> Por ser un repositorio público, aquí **no** se documentan la URL del webhook, tokens ni datos de clientes.

## 1. Inventario

| Workflow en n8n | ID | Tipo | Función |
|---|---|---|---|
| `PROJ-0001 \| Atención WhatsApp \| DEV` | `1NiAtHKxidjEoC9b` | Webhook | Flujo principal: recibe, entiende, agrupa y responde con Laura |
| `PROJ-0001 \| Herramienta registrar triage \| DEV` | `9TuyGVolMB0x0XRc` | Subflujo (herramienta) | Deja el triage como nota privada en la conversación |
| `PROJ-0001 \| Herramienta pasar a asesor \| DEV` | `wGEHYZGjUv0mxPIs` | Subflujo (herramienta) | Nota privada, asigna al equipo Asesores y abre la conversación |
| `PROJ-0001 \| Alertas de error \| DEV` | `Z3szo9YnOHH23JHx` | Error workflow | Avisa en Telegram cuando algo falla |
| `PROJ-0001 \| Preparación Postgres \| DEV` | `eblKdRC3zBnFr3W4` | Manual | Crea la tabla `buffer_mensajes`. Ya se ejecutó una vez, con éxito |

Credenciales usadas (solo los nombres): `Chatwoot API Anfora`, `OpenAI Anfora`, `Postgres Anfora` y `Telegram Anfora` (esta última aún no existe).

## 2. Flujo principal, por etapas

1. **Recibir y filtrar:** el webhook solo acepta `message_created` entrantes y no privados. Responde solo si la conversación es de la cuenta 1 y la bandeja 1, está en estado **pendiente** y no tiene la etiqueta `humano`.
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

## 3. Dónde pule el equipo las respuestas

- **Prompt:** en el workflow principal, nodo **Agente Laura → Options → System Message**. Ahí están el rol, el orden del triage, las reglas de calificación, las reglas de conversación y el formato.
- **Mensaje de respaldo:** nodo **Mensaje de respaldo**.
- **Ventana de agrupación y etiqueta:** nodo **Configuración**.
- Cada cambio queda en el historial de versiones del workflow en n8n. Se recomienda escribir en el nombre de la versión qué se cambió, por ejemplo "Prompt v2: saludo más corto".

## 4. Pasos para activar (los hace el equipo)

1. **Telegram:** crear la credencial `Telegram Anfora` y poner el `chat_id` en el nodo **Avisar en Telegram** del workflow de alertas ([guía](GUIA-CONFIGURACION.md), sección 4.1).
2. **Activar** (publicar) el workflow principal en n8n. Los subflujos y el de alertas no necesitan activarse.
3. **Agent Bot en Chatwoot:** crear el bot con la **URL de producción** del webhook del workflow principal y conectarlo a la bandeja ([guía](GUIA-CONFIGURACION.md), sección 1.2.4).
   > Al conectarlo, **todas** las conversaciones nuevas de la bandeja pasan por Laura. Se recomienda probar primero con números internos del equipo.
4. Probar con los casos de la sección 5.

## 5. Pruebas antes de abrirlo a los leads

| # | Caso | Qué revisar |
|---|---|---|
| T1 | Escribir "Hola" desde un número de prueba | Laura saluda, se presenta y pregunta el nombre |
| T2 | Completar el triage con 5 millones o más | Nota privada con el triage, conversación asignada a Asesores y abierta |
| T3 | Completar el triage con menos de 5 millones | Nota con NO_CUMPLE y despedida amable; la conversación sigue pendiente |
| T4 | Enviar tres mensajes seguidos rápido | Una sola respuesta que atiende los tres |
| T5 | Enviar una nota de voz | Laura responde al contenido del audio |
| T6 | Enviar una imagen o un PDF | Respuesta coherente; el mensaje no se pierde |
| T7 | Pedir "quiero hablar con una persona" | Pasa a asesor de inmediato |
| T8 | Poner la etiqueta `humano` o abrir la conversación a mano | Laura deja de responder |
| T9 | Volver a escribir otro día desde el mismo número | Laura recuerda lo hablado |

## 6. Pendientes conocidos

- `Telegram Anfora` y el `chat_id` de alertas.
- Conectar EspoCRM cuando estén los campos personalizados ([ficha del CRM](../../04-technology/crm/README.md)).
- Aviso de tratamiento de datos en el prompt (P10) y revisión de cumplimiento.
- Si un lead NO_CUMPLE vuelve a escribir, su conversación sigue pendiente y Laura le responderá. Hay que decidir si debe responder o pasar a asesor.
- Los datos de prueba quedan en la memoria de Postgres (`n8n_chat_histories`). Hay que definir cuánto tiempo se conservan.
