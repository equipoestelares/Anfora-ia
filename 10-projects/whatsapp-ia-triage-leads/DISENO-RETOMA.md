---
id: PROJ-0002
titulo: Diseño de la retoma de conversaciones de Laura
estado: RECOMENDACIÓN
fase: EN DESARROLLO
dominio: tecnologia-seguridad
ambito: Cómo Laura vuelve a escribirle a un lead que dejó de responder, con qué tiempos, en qué horario y cuándo se corta el ciclo
fuente: "Indicaciones de la dirección en sesión de trabajo, 2026-12-09; diseño técnico de Claude Code"
ultima_actualizacion: 2026-12-09
---

# Diseño de la retoma de conversaciones de Laura

> **RECOMENDACIÓN.** Las reglas de las secciones 1 a 3 las dio la dirección el 2026-12-09. El diseño técnico de la sección 4 se construyó el 2026-12-09 con autorización de la dirección: la tabla `seguimientos_laura`, el flujo `PROJ-0002 | Seguimientos de Laura | DEV` (`BSMbeMlByFRbHcSV`) y los cambios en el flujo de Laura. Ambos se publicaron para prueba el 2026-12-09. El 2026-12-10 se probó con la conversación de prueba: los intentos 1 y 2 llegaron. En esa prueba se corrigieron dos cosas: el registro del mensaje del cliente cortaba el ciclo recién programado, y el intento 2 repetía el 1.

## 1. Cuándo hay retoma (dirección, 2026-12-09)

Lo decide Laura en cada respuesta. Hay retoma cuando espera que el cliente conteste, cuando la conversación puede seguir o cuando algo quedó sin concretar. No hay una lista fija de etapas.

No hay retoma cuando la conversación ya quedó cerrada: el cliente dijo que no le interesa, se despidió, o ya tiene la asesoría agendada y no falta nada.

## 2. Tiempos (contados desde la última respuesta de Laura)

| Intento | Cuándo | Tipo |
|---|---|---|
| 1 | 30 minutos | Texto libre que escribe Laura |
| 2 | 4 horas | Texto libre |
| 3 | 23 horas | Texto libre (el último antes de que se cierren las 24 h) |
| 4 | 3 días | Plantilla aprobada por Meta |
| 5 | 7 días | Plantilla de despedida. Se deja una nota en el lead del CRM |

## 3. Reglas

- **Horario (dirección, 2026-12-09):** lunes a viernes de 8:00 a. m. a 7:00 p. m. y sábados de 8:00 a. m. a 3:00 p. m., hora de Colombia. Ni domingos ni festivos. Es el horario de la Ley 2300 ([`DEC-0008`](../../00-governance/decisions/DEC-0008-laura-responde-a-cualquier-hora.md)) empezando a las 8:00 a. m. Si un intento cae fuera de ese horario, sale al inicio del siguiente horario permitido.
- **Ventana de 24 h de WhatsApp** ([`DEC-0003`](../../00-governance/decisions/DEC-0003-whatsapp-api-oficial-meta.md)): pasadas 24 h desde el último mensaje del cliente, solo se pueden enviar plantillas. Un texto libre sale solo si faltan al menos 15 minutos para cumplir las 24 h. Si no alcanza, ese intento se salta y el siguiente es la plantilla de 3 días.
- **Un intento a la vez:** si se acumulan varios, por ejemplo porque el sistema estuvo detenido o por el horario, sale solo el más reciente y los demás se marcan como saltados.
- **Revisión cada 10 minutos:** un intento puede salir hasta unos 10 minutos después de su hora.
- **Se corta el ciclo** si el cliente escribe (Laura responde y decide si empieza uno nuevo), o si la conversación está en manos de una persona (etiqueta `humano`, que también pone `pasar_a_asesor`).
- **Al final (intento 5):** si el lead ya existe en el CRM, se agrega una nota a su descripción diciendo que no respondió a la retoma. **No se cambia el estado**: los estados los define la dirección.
- **Plantillas (intentos 4 y 5):** Claude propone el texto y la dirección las crea en el WhatsApp Manager de Meta. Mientras no estén aprobadas, esos intentos se saltan. Tienen costo por envío.

[POR VALIDAR] Revisión jurídica: si la Ley 2300 limita cuántas veces se puede contactar a una persona por semana en mensajes comerciales. Con este diseño, un lead que no responde recibe hasta 5 mensajes en 7 días.

## 4. Diseño técnico (publicado para prueba)

**Decisión de Laura.** Al final de cada respuesta, Laura agrega una marca oculta `[seguimiento: si]` o `[seguimiento: no]`. El nodo "Dividir respuesta" la quita antes de enviar el mensaje, así que el cliente no la ve. Si la marca falta, se toma como `si`.

**Tabla `seguimientos_laura`** en el Postgres de los agentes (una fila por conversación):

| Columna | Uso |
|---|---|
| `conversacion_id` | Clave. Conversación de Chatwoot |
| `telefono` | Para la memoria de Laura y el lead del CRM |
| `ultimo_cliente_at` | Último mensaje del cliente (ventana de 24 h) |
| `base_at` | Última respuesta de Laura (desde ahí se cuentan los tiempos) |
| `intento` | Último intento enviado o saltado (0 a 5) |
| `estado` | `activo`, `terminado` o `cortado` |
| `motivo` | Por qué terminó o se cortó |

**Cambios en el flujo de Laura (Atención WhatsApp):**
1. Cuando llega un mensaje del cliente: se guarda `ultimo_cliente_at` y el ciclo pasa a `cortado`.
2. Después de enviar la respuesta de Laura: si la marca es `si`, el ciclo empieza de nuevo (`activo`, intento 0, `base_at` = ahora). Si es `no`, queda `terminado`.

**Flujo nuevo "PROJ-0002 | Seguimientos de Laura | DEV"**, que corre cada 10 minutos:
1. Si ahora está fuera del horario permitido, no hace nada.
2. Toma los ciclos `activo` que tienen algún intento vencido y elige el intento más reciente vencido. Los anteriores quedan saltados.
3. Lee la conversación en Chatwoot. Si tiene la etiqueta `humano`, o el cliente escribió después de la última respuesta de Laura, corta el ciclo.
4. Intentos 1 a 3: revisa la ventana de 24 h. Si alcanza, Laura escribe un mensaje corto de retoma a partir de los últimos mensajes de la conversación, lo envía por Chatwoot y lo agrega a su memoria. Cada intento cambia de enfoque y no repite las palabras ni el inicio de los mensajes anteriores: el 1 recuerda lo pendiente, el 2 usa otro ángulo (para qué le sirve el dato o una pregunta más sencilla) y el 3 es muy breve, sin afán y quedando atenta (ajuste del 2026-12-10, tras ver que el intento 2 repetía el 1). Desde el 2026-12-21 la retoma no recibe el nombre del perfil de WhatsApp (solo usa el nombre que la persona escribió), retoma solo lo pendiente, no pide datos fuera del triage, no ofrece horarios que no se ofrecieron, no describe coberturas ni habla de rentabilidad, y escribe en femenino. Motivo: en la revisión de conversaciones las retomas usaban apodos del perfil y describían el producto. Si no alcanza, lo salta y deja programada la plantilla de 3 días.
5. Intentos 4 y 5: envía la plantilla por Chatwoot. Si la plantilla aún no está configurada, lo salta.
6. Después del intento 5: termina el ciclo y agrega la nota al lead del CRM, si existe.

Los festivos de Colombia se calculan en el código: fechas fijas, los que se corren al lunes (Ley Emiliani) y los que dependen de la Semana Santa.

## 5. Plantillas propuestas para Meta

Categoría sugerida: Marketing (Meta suele rechazar una retoma comercial como "Utilidad"). Idioma: español (Colombia). `{{1}}` es el nombre del lead.

**`anfora_retoma_3d`** (intento 4):

> Hola {{1}}, soy Laura de Ánfora Arquitectura Financiera. Hace unos días quedamos en una conversación pendiente. ¿Te gustaría que la retomemos?

Botones de respuesta rápida: "Sí, retomemos" y "Ahora no".

El texto es general a propósito: la retoma puede quedar pendiente en cualquier punto (el triage, la elección del horario, el correo o una duda), y una plantilla de Meta tiene texto fijo. Cuando el cliente responde, Laura sigue donde iban porque tiene la conversación en su memoria.

**`anfora_despedida_7d`** (intento 5):

> Hola {{1}}, soy Laura de Ánfora Arquitectura Financiera. No queremos insistirte más. Si más adelante quieres retomar, escríbenos por aquí y con gusto te ayudamos. ¡Que estés muy bien!

## 6. Pendientes

- [POR VALIDAR] Revisión jurídica de la periodicidad (sección 3).
- La dirección crea y aprueba las dos plantillas en Meta. Después se configuran sus nombres en el flujo de seguimientos. Se ponen en los campos `plantilla_3d` y `plantilla_7d` del nodo "Configuración". Mientras estén vacíos, los intentos 4 y 5 se saltan.
- Probar con una conversación de prueba (los dos flujos se publicaron el 2026-12-09).
- [POR VALIDAR] Envío de plantillas por la API de Chatwoot (`template_params`): falta probarlo cuando haya una plantilla aprobada.
