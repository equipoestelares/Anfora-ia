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
| `PROJ-0002 \| Atención WhatsApp \| DEV` | `1NiAtHKxidjEoC9b` | Webhook | Flujo principal: recibe, entiende, agrupa y responde con Laura |
| `PROJ-0002 \| Herramienta registrar triage \| DEV` | `9TuyGVolMB0x0XRc` | Subflujo (herramienta) | Deja el triage como nota privada en la conversación |
| `PROJ-0002 \| Herramienta pasar a asesor \| DEV` | `wGEHYZGjUv0mxPIs` | Subflujo (herramienta) | Nota privada, asigna al equipo Asesores, agrega la etiqueta `humano` y abre la conversación |
| `PROJ-0002 \| Alertas de error \| DEV` | `Z3szo9YnOHH23JHx` | Error workflow | Avisa en Telegram cuando algo falla |
| `PROJ-0002 \| Preparación Postgres \| DEV` | `eblKdRC3zBnFr3W4` | Manual | Crea las tablas `buffer_mensajes`, `kb_fragmentos` y `kb_documentos`. Ejecutado con éxito |
| `PROJ-0002 \| Sincronizar KB \| DEV` | `bNz4HzdcWLbaaGmF` | Aviso de GitHub + nocturno + manual | Copia la base de conocimiento de `main` a pgvector ([`DISENO-RAG.md`](DISENO-RAG.md)). **Publicado** |

Credenciales usadas (solo los nombres): `Chatwoot API Anfora`, `OpenAI Anfora`, `Postgres Anfora` y `Telegram Anfora` (esta última aún no existe).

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

## 2.1 Base de conocimiento (RAG): construida y publicada el 2026-12-06

- **Sincronizar KB:** construido, probado y **publicado** el 2026-12-06. La revisión nocturna (3:00) y el aviso de GitHub ya están activos. En `main` todavía no hay documentos de la base de conocimiento.
- **Herramienta `consultar_informacion`** (búsqueda en `kb_fragmentos`, 4 resultados) y sección "Dudas sobre Anfora" en el prompt de Laura: **publicadas** el 2026-12-06. Mientras la base esté vacía, Laura remite al asesor.
- **Para activarlo:**
  1. ~~Publicar el workflow principal y Sincronizar KB~~ (hecho el 2026-12-06).
  2. Crear en GitHub el aviso: **Settings → Webhooks**, con la URL de producción de Sincronizar KB y el evento *push*.
  3. Escribir y aprobar los primeros documentos `CONFIRMADO` en `main`.
- **Pendiente de seguridad:** el aviso de GitHub todavía no verifica la firma (secreto). El riesgo es bajo, porque el aviso solo dispara una relectura desde GitHub y no puede inyectar contenido. La firma se agregará según `DEC-0002`.

## 3. Dónde pule el equipo las respuestas

- **Prompt:** en el workflow principal, nodo **Agente Laura → Options → System Message**. Ahí están el rol, el orden del triage, las reglas de calificación, las reglas de conversación y el formato.
- **Mensaje de respaldo:** nodo **Mensaje de respaldo**.
- **Ventana de agrupación y etiqueta:** nodo **Configuración**.
- Cada cambio queda en el historial de versiones del workflow en n8n. Se recomienda escribir en el nombre de la versión qué se cambió, por ejemplo "Prompt v2: saludo más corto".

## 4. Pasos para activar (los hace el equipo)

1. **Telegram:** crear la credencial `Telegram Anfora` y poner el `chat_id` en el nodo **Avisar en Telegram** del workflow de alertas ([guía](GUIA-CONFIGURACION.md), sección 4.1).
2. **Activar** (publicar) el workflow principal en n8n. Los subflujos y el de alertas no necesitan activarse.
3. **Conectar Chatwoot:** usar el **webhook de la cuenta** (**Configuración → Integraciones → Webhooks**, evento *Mensaje creado*) con la **URL de producción** del workflow principal. Se dispara con cada mensaje, sin importar el estado de la conversación. El Agent Bot no se usa: trabaja sobre conversaciones pendientes.
   > Desde ese momento, **todos** los mensajes de la bandeja pasan por Laura, salvo en las conversaciones con la etiqueta `humano`. Para no interferir con conversaciones en curso, antes de conectarlo hay que poner la etiqueta `humano` a las que ya atiende el equipo.
4. Probar con los casos de la sección 5.

## 5. Pruebas antes de abrirlo a los leads

| # | Caso | Qué revisar |
|---|---|---|
| T1 | Escribir "Hola" desde un número de prueba | Laura saluda, se presenta y pregunta el nombre |
| T2 | Completar el triage con 5 millones o más | Nota privada con el triage, conversación asignada a Asesores, con la etiqueta `humano` y abierta |
| T3 | Completar el triage con menos de 5 millones | Nota con NO_CUMPLE y despedida amable; si vuelve a escribir, Laura sigue respondiendo |
| T4 | Enviar tres mensajes seguidos rápido | Una sola respuesta que atiende los tres |
| T5 | Enviar una nota de voz | Laura responde al contenido del audio |
| T6 | Enviar una imagen o un PDF | Respuesta coherente; el mensaje no se pierde |
| T7 | Pedir "quiero hablar con una persona" | Pasa a asesor de inmediato |
| T8 | Poner la etiqueta `humano` a mano | Laura deja de responder. Al quitarla, vuelve a responder |
| T9 | Volver a escribir otro día desde el mismo número | Laura recuerda lo hablado |

## 6. Pendientes conocidos

- **Ajustar el prompt de Laura a las respuestas de la dirección del 2026-12-06.** Cambiar la regla de modalidad: hoy dice "presencial en el área metropolitana", y debe decir "principalmente virtual; presencial si está en Medellín". Agregar la regla de [`DEC-0009`](../../00-governance/decisions/DEC-0009-laura-remite-producto-al-asesor.md): no mencionar productos, seguros ni MetLife, y remitir al asesor. Es un cambio en un workflow en producción, así que se hace con autorización.

- **Horarios de contacto (Ley 2300 de 2023):** la dirección decidió que Laura responde a cualquier hora los mensajes que inician los leads ([`DEC-0008`](../../00-governance/decisions/DEC-0008-laura-responde-a-cualquier-hora.md)). Falta la revisión jurídica. Los mensajes que inicie la empresa (seguimientos, campañas) sí deben respetar los horarios legales.

- `Telegram Anfora` y el `chat_id` de alertas.
- Conectar EspoCRM cuando estén los campos personalizados ([ficha del CRM](../../04-technology/crm/README.md)).
- Aviso de tratamiento de datos en el prompt (P10) y revisión de cumplimiento.
- Si un asesor responde a mano sin poner la etiqueta `humano`, Laura también seguirá respondiendo. El equipo debe usar la etiqueta para tomar una conversación.
- Los datos de prueba quedan en la memoria de Postgres (`n8n_chat_histories`). Hay que definir cuánto tiempo se conservan.
