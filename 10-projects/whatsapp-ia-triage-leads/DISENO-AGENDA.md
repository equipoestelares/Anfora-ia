---
id: PROJ-0002
titulo: Diseño del agendamiento automático de asesorías con Laura
estado: RECOMENDACIÓN
fase: EN DESARROLLO
dominio: tecnologia-seguridad
ambito: Cómo Laura elige al consultor, valida su disponibilidad, agenda y reagenda la asesoría virtual en Google Calendar, registra el lead en EspoCRM y escala por Telegram lo que no puede resolver
fuente: "Indicaciones de la dirección en sesión de trabajo, 2026-12-09; diseño de Claude Code"
ultima_actualizacion: 2026-12-16
---

# Diseño del agendamiento automático de asesorías

> **RECOMENDACIÓN.** Las indicaciones de la sección 1 son de la dirección (2026-12-09). El diseño técnico de las secciones 3 a 7 es una propuesta y no está aprobado. No se construye nada en n8n ni en EspoCRM hasta que la dirección lo apruebe y se registre la decisión (`DEC-`).

## 1. Indicaciones de la dirección (2026-12-09)

| # | Indicación |
|---|---|
| A1 | Los consultores (lo mismo que asesores) **no usan Chatwoot**. Chatwoot es solo para la conversación con la IA. |
| A2 | **Laura agenda la asesoría directamente** con un consultor. El consultor recibe todo en el CRM y en su Google Calendar. |
| A3 | Los consultores tienen su usuario en **EspoCRM**. El CRM es la fuente de verdad de quiénes son. |
| A4 | **No hay Google Workspace:** cada consultor usa su cuenta personal de Google. |
| A5 | **El gerente decide desde el CRM** quién recibe los leads de Laura: uno, varios, todos o solo él. |
| A6 | **Cada consultor tiene su propio horario de disponibilidad**, configurado en el CRM. |
| A7 | Laura valida el horario del consultor que le toca **y no cambia de consultor**: cruza ese horario con su Google Calendar y, si el espacio está ocupado, ofrece otro. |
| A8 | El evento en Google Calendar dura **1 hora**. Al lead se le dice que la asesoría dura entre 45 minutos y una hora (como dice [KB-0003](../../09-ai/knowledge-base/asesoria/como-funciona-la-asesoria.md)). |
| A9 | **Piloto solo virtual.** Las reuniones presenciales quedan para después. |
| A10 | Laura **pide el correo del lead** para invitarlo al evento, que lleva **enlace de Google Meet**. |
| A11 | Lo que Laura no puede resolver se avisa al **gerente por Telegram** (canal gratuito). El aviso dice el nombre del lead, el problema y que necesita ser atendido; si el lead ya tiene consultor asignado, dice cuál, y si no, no lo menciona. |
| A12 | **Laura puede reagendar desde el piloto.** Cuando reagenda, **avisa al consultor**. El canal del aviso está por definir (posiblemente WhatsApp). |
| A13 | **El consultor también recibe un aviso cuando Laura le agenda una cita nueva** (y cuando se cancela), por el mismo canal. Google no avisa al dueño del calendario cuando otra cuenta crea un evento en él. |
| A14 | La cuenta central es una **cuenta gratuita de Google** de Ánfora (sin Workspace). La cita se crea **en el calendario del consultor**, no en el de la cuenta central: el consultor queda como organizador y entra al Meet sin invitación. |
| A15 | **Asignación con dispensador de turnos, siempre entre consultores disponibles** (2026-12-09): cada lead que califica toma un turno único, aunque lleguen muchos a la vez, y el turno recorre solo a los consultores habilitados en el CRM que tengan calendario compartido y espacio en el plazo. |
| A16 | **El lead se crea en EspoCRM en cuanto se le asigna consultor**, en estado **Prospecto** (P12), aunque todavía no haya cita (2026-12-09). Así el turno se gasta al asignar, el consultor recibe el lead aunque no agende y, si el lead vuelve, sigue con el mismo consultor. |
| A17 | **Si el lead pide hablar con un asesor, Laura primero pregunta el motivo**, si no lo sabe (2026-12-11). Si es por precios, por lo que ofrece Ánfora o por dudas parecidas, le explica que en la asesoría su asesor le responderá todas sus inquietudes. [RECOMENDACIÓN] Si no tiene cita, Laura le ofrece agendarla. [POR VALIDAR] Qué hace Laura si el motivo es otro o si insiste en hablar con alguien. |
| A18 | **Reagendar y cancelar los hace siempre Laura**, con el calendario del mismo consultor que ya conoce. **Nunca se pasa a una persona por esto** (2026-12-11). Reemplaza el "por ahora usa pasar_a_asesor" del prompt v5. |
| A19 | **Cuando el lead cancela, se le avisa al consultor que canceló y el motivo** (2026-12-11). El canal del aviso sigue por definir (P9). |
| A20 | **Si el consultor necesita hablar con el lead, lo contacta desde su propio teléfono** (2026-12-11), coherente con A1: los consultores no usan Chatwoot. |
| A21 | **Los horarios se buscan hasta 20 días adelante, priorizando siempre la fecha más cercana** (2026-12-11). Reemplaza la propuesta de 7 días de P2. |
| A22 | **Laura ofrece siempre 2 opciones** (2026-12-11). Si el consultor tiene disponibilidad en la mañana y en la tarde, ofrece la más cercana de la mañana y la más cercana de la tarde (por ejemplo: "¿te sirve a las 8 de la mañana o a las 5 de la tarde?"). Si solo atiende en una franja, ofrece las dos fechas u horas más cercanas (por ejemplo: "¿el lunes o el martes a las 5?"). La mañana va hasta las 12 del mediodía y la tarde desde esa hora (dirección, 2026-12-11). Las opciones salen siempre de la disponibilidad real del consultor: primero se valida su horario en el CRM y su Google Calendar, y solo después se eligen las 2. |
| A23 | **Si el consultor no tiene ningún espacio en los 20 días, se avisa al gerente por el chat de Telegram ya configurado** (2026-12-11), con el nombre del lead, el consultor y el motivo. Si es para reagendar, Laura le dice al lead que **estamos validando la agenda de los consultores para ofrecerle una nueva cita**, y el aviso dice que ese lead desea reagendar, que su consultor no tiene agenda disponible y que por favor validen el caso (dirección, 2026-12-11). [RECOMENDACIÓN] La cita actual no se cancela mientras tanto. |
| A24 | **Por ahora, al chat de Telegram de la gerente solo van dos avisos: el consultor no tiene agenda para reagendar (A23) y el lead que insiste en hablar con una persona o pide algo que la asesoría no resuelve (A28).** Los avisos de cita nueva, reagendada o cancelada **no se envían**: a quién y por dónde notificarlos queda pendiente de la conversación con la gerente (P16) (corrección de la dirección, 2026-12-11; antes decía que esos avisos también iban a la gerente). No se crean tareas en el CRM sin aprobación previa. **Avisarle directamente al consultor no está decidido**: queda pendiente de la aprobación de la gerente (P16). Esto deja en espera el "avisa al consultor" de A12, A13 y A19 mientras la gerente no lo apruebe. |
| A25 | **Cita a menos de 30 minutos** (2026-12-11): Laura pregunta si quiere cancelar o mover y por qué. Si quiere moverla, valida la agenda del consultor para el horario que pide el lead (por ejemplo, 30 minutos más tarde); si no se puede, ofrece el horario libre más cercano. Al acordar cancelar o mover, se notifica (destinatario por validar, sección 9.9, V1). |
| A26 | **Un lead en "Tercer intento" puede reagendar**: se reagenda y se mantiene en "Tercer intento" (2026-12-11). |
| A27 | **Al cancelar, la reunión queda en estado cancelada** (2026-12-11). **[POR VALIDAR]** En qué estado queda el lead: está por definir y la dirección no lo conoce aún. Mientras no se defina, el flujo no le cambia el estado al lead. Valor del CRM para la reunión por confirmar (sección 9.9, V3). |
| A28 | **Si el lead pide un asesor por un motivo que la asesoría no resuelve, o insiste, se notifica a la gerente por Telegram con toda la información** (2026-12-11). |
| A29 | **Anticipación mínima al reagendar: 30 minutos** (2026-12-11). Al reagendar, Laura puede ofrecer espacios que empiecen desde 30 minutos después del momento en que el lead lo pide. Al agendar por primera vez se mantiene en 2 horas (P3). |
| A30 | **Los avisos a la gerente por Telegram llevan toda la información del caso** (2026-12-11). Reemplaza la propuesta de P8. |
| A31 | **Laura no asume por dónde llegó la persona** (2026-12-15): puede venir de un anuncio, de las redes o porque le compartieron el número. Solo habla del anuncio si Chatwoot trae los datos del anuncio de Meta en el primer mensaje (sección 3.6). |
| A32 | **Laura no usa el nombre del perfil de WhatsApp** (2026-12-15). Pide el **nombre completo** en el triage para agendar a ese nombre, salvo que el CRM ya tenga nombre y apellido. |
| A33 | **Laura explica para qué está la persona ahí** (2026-12-15): puede hablar con un asesor del equipo, totalmente gratis, que le explica y le ayuda. No da por hecho que sabe qué es una asesoría. |
| A34 | **Pedir un asesor no es motivo para escalar de una vez** (2026-12-15). El equipo de Ánfora no suele escribir por WhatsApp. Laura pregunta por qué y sigue atendiendo; solo si de verdad necesita a una persona y ella no puede ayudar, avisa a la gerente y le dice que alguien se comunicará. **No se pone la etiqueta `humano`**: Laura sigue respondiendo. Si alguien del equipo va a escribirle por WhatsApp, pone la etiqueta a mano. Resuelve el [POR VALIDAR] de A17. |
| A35 | **Si la persona gana menos de 5 millones, o es menor de edad, Laura no pide el resto de datos** (2026-12-15): ya no cumple, así que registra lo que sabe y cierra. |
| A36 | **Aviso de asesores que no pueden recibir citas** (2026-12-16): si un asesor tiene la ficha activa pero le falta el correo en el CRM, no compartió su calendario con permiso de cambios, está inactivo o su ficha no tiene horarios, se avisa por el Telegram de alertas de error, como máximo una vez al día por asesor. Mientras no se corrija, no recibe leads. |

## 2. Qué cambia frente a lo que está construido

| Hoy (prompt v4.2) | Con este diseño |
|---|---|
| Laura dice "un asesor te escribirá para coordinar" y no da fechas | Laura ofrece horarios, agenda y confirma con fecha, hora y enlace de Meet |
| `pasar_a_asesor` asigna la conversación al equipo Asesores de Chatwoot y pone la etiqueta `humano` | Los casos que Laura no resuelve se avisan al gerente por Telegram. La etiqueta `humano` se mantiene para que Laura deje de responder |
| `registrar_triage` deja una nota privada en Chatwoot | El lead se crea en EspoCRM, asignado al consultor (la nota en Chatwoot queda como respaldo) |
| KB-0003: "un asesor del equipo te escribe para coordinar el día y la hora" | Hay que actualizarla: Laura agenda en la misma conversación |
| No hay forma de mover una cita | Laura reagenda con el mismo consultor y le avisa (sección 3.4) |

## 3. Flujo propuesto

```mermaid
flowchart TD
    A[Lead escribe por WhatsApp] --> B[Laura hace el triage]
    B -->|NO_CUMPLE| C[Despedida amable]
    B -->|CUMPLE| D[Laura pide el correo]
    D --> E[buscar_horarios]
    E -->|consulta| F[(EspoCRM<br/>consultores habilitados<br/>y su horario)]
    E -->|consulta| G[(Google Calendar<br/>ocupado / libre)]
    E --> T[Turno + lead en EspoCRM<br/>asignado al consultor]
    T --> H[Laura ofrece 2 horarios]
    H --> I[El lead elige]
    I --> J[agendar_asesoria]
    J --> K[Evento de 1 h con Meet<br/>en el calendario del consultor<br/>+ invitación al lead]
    J --> L[Lead actualizado<br/>+ reunión en EspoCRM]
    J --> S[Aviso al consultor<br/>de la cita nueva]
    J --> M[Laura confirma fecha, hora y enlace]
    P[El lead pide mover la cita] --> Q[reagendar_asesoria<br/>mismo consultor]
    Q --> R[Mueve el evento, actualiza el CRM<br/>y avisa al consultor]
    E -->|sin consultor o sin espacio| N[escalar_a_gerente]
    B -->|caso que no puede resolver| N
    N --> O[Aviso por Telegram al gerente]
```

### 3.1 Herramienta `buscar_horarios`

1. **¿El lead ya tiene consultor?** Busca el lead en EspoCRM por su teléfono. Si existe y tiene consultor asignado, usa ese consultor (A7) y salta al paso 5.
2. **Consultores disponibles:** lee en EspoCRM las fichas de **Agendamiento automático** con "Activo" = sí, cuyo consultor (usuario asignado) esté activo y tenga el calendario compartido, en un orden fijo.
3. **Turno:** toma un número del dispensador de turnos (sección 4.2) y, con él, el consultor que le toca. Si ese consultor no tiene ningún espacio en el plazo (P2), pasa al siguiente de la lista; si ninguno tiene espacio, se escala al gerente (P4).
4. **Crea el lead en EspoCRM**, asignado a ese consultor, con todo el triage, en estado **Prospecto** y con la fuente y el código del anuncio (sección 3.6) (A16, P12). Desde aquí no cambia de consultor (A7).
5. Lee en la ficha de Agendamiento automático del consultor sus horarios de cada día de la semana (hasta dos por día).
6. Consulta en Google Calendar los bloques ocupados del consultor en ese plazo (solo ocupado o libre, sin detalles de sus eventos).
7. Calcula los espacios de 1 hora dentro de su horario que no choquen con lo ocupado.
8. Devuelve a Laura 2 opciones (A22) y el consultor asignado.

Si el lead no puede en ninguna de las opciones, Laura pide otra franja (por ejemplo "en la tarde" o "el jueves") y se vuelve a consultar **el mismo consultor**.

### 3.2 Herramienta `agendar_asesoria`

1. **Vuelve a verificar** que el espacio siga libre en Google Calendar (evita dos citas a la misma hora).
2. Crea el evento en el calendario del consultor:
   - duración 1 hora, zona horaria de Bogotá;
   - enlace de Google Meet;
   - invitado: el correo del lead;
   - descripción: resumen del triage para el consultor.
3. Actualiza en EspoCRM:
   - el **lead** que se creó al asignar (sección 3.1): le agrega el correo y pasa a estado **Agendado** (P12);
   - crea una **reunión** (entidad Meeting) vinculada al lead y asignada al consultor, con fecha y hora, estado [POR VALIDAR] (P12), enlace de Meet e ID del evento de Google Calendar (sección 3.3). El lead queda con "Intentos de agenda" = Primer intento (P13).
4. **Avisa al consultor** de la cita nueva: nombre del lead, fecha y hora, interés y enlace de Meet. El detalle completo queda en el lead del CRM. Canal en la sección 7 (P9).
5. Deja una nota privada en Chatwoot con lo mismo, como respaldo.
6. Devuelve a Laura la fecha, la hora y el enlace para que confirme al lead.

Si falla un paso (por ejemplo, se crea el evento pero no el lead), el flujo avisa al gerente por Telegram con lo que quedó hecho y lo que falta.

### 3.3 Dónde quedan las citas: en EspoCRM

**EspoCRM es la fuente de verdad de leads, consultores y citas.** No se crea ninguna tabla aparte. Cada cita es una **reunión** (entidad Meeting) del CRM:

| Dato | Campo de la reunión |
|---|---|
| Lead | Relación con el lead |
| Consultor | Usuario asignado |
| Fecha y hora | Inicio y fin (1 hora) |
| Estado | [POR VALIDAR] Estados de la reunión en el CRM de Ánfora (P12) |
| Enlace de Meet | `cEnlaceMeet` |
| ID del evento en Google Calendar | `cIdEventoGoogle`, para poder moverlo o cancelarlo |
| Intentos | Se lleva en el campo **"Intentos de agenda"** del lead, que ya existe en el CRM (Primer, Segundo y Tercer intento) (P13) |

Para reagendar, Laura busca en EspoCRM el lead por su teléfono y su reunión vigente (estado en P12). Así la encuentra aunque su memoria se haya reiniciado con `#reinicio`, y el consultor y el gerente ven lo mismo en el CRM.

**Formato del teléfono (dirección, 2026-12-09):** EspoCRM guarda el teléfono con el indicativo `+57`, el mismo formato en que llega desde Chatwoot (por ejemplo `+57300…`). La búsqueda usa el teléfono tal como llega, sin convertirlo.

[POR VALIDAR] Que el usuario de API pueda leer y escribir reuniones y buscar leads por teléfono.

### 3.4 Herramienta `reagendar_asesoria`

Cuando el lead pide mover su asesoría:

1. Busca en EspoCRM la reunión vigente del lead por su teléfono (sección 3.3). Si no hay, Laura le pregunta si quiere agendar una nueva.
2. Busca horarios **del mismo consultor** (A7), como en `buscar_horarios`, y Laura ofrece 2 opciones (A22).
3. El lead elige. El flujo vuelve a verificar que el espacio siga libre.
4. **Mueve el mismo evento** en el Google Calendar del consultor (se conserva el enlace de Meet) y Google le envía la actualización al lead.
5. Actualiza la reunión en EspoCRM: nueva fecha; el lead pasa al siguiente valor de "Intentos de agenda" (P13).
6. **Avisa al consultor** del cambio: nombre del lead, hora anterior, hora nueva y enlace de Meet. Canal en la sección 7 (P9).
7. Deja una nota privada en Chatwoot y Laura confirma al lead la nueva fecha.

Si el consultor no tiene espacio en el plazo, o el lead ya movió la cita el máximo de veces (P10), se escala al gerente por Telegram.

> **Anticipación (dirección, 2026-12-11):** Laura puede mover la cita hasta **30 minutos antes**, sin pasar a una persona; es mejor moverla que quedar mal. Se avisa al consultor cada vez que se reprograma o se cancela (A12, A19).
>
> **Sin espacio (dirección, 2026-12-11):** si el consultor no tiene ningún espacio libre en su horario en los 20 días (A21), se avisa al gerente por Telegram (A23). Es el único caso de reagendar que llega a una persona.

**Cancelar:** `[CONFIRMADO]` Lo hace Laura y se avisa al consultor que el lead canceló y el motivo (A18, A19). `[RECOMENDACIÓN]` Antes de cancelar, Laura le pregunta el motivo y le ofrece reagendar. Si insiste, cancela el evento, marca la reunión como "No realizada" en EspoCRM con el motivo (estado por confirmar en P12) y avisa al consultor.

### 3.5 Herramienta `escalar_a_gerente` (reemplaza a `pasar_a_asesor`)

1. Deja una nota privada en Chatwoot con el motivo.
2. Envía el aviso por Telegram al gerente (sección 5). El aviso dice que Laura sigue atendiendo y que, si alguien del equipo va a escribirle por WhatsApp, ponga la etiqueta `humano` para que Laura deje de responder.
3. Le indica a Laura que le diga a la persona que alguien del equipo se comunicará con ella.

**Ya no pone la etiqueta `humano`** (A34, 2026-12-15): antes la ponía y Laura dejaba de responder.

### 3.6 Fuente y anuncio de origen del lead (RECOMENDACIÓN, P14)

La dirección pidió saber de qué red y de qué anuncio llega cada lead (2026-12-09). En el lead de EspoCRM:

| Campo | Ejemplo | Estado |
|---|---|---|
| **Fuente de prospección** (ya existe) | Meta Ads, Google Ads, TikTok Ads | Valores que crea la dirección (P14) |
| **Código de anuncio** (nuevo, texto) | `MT-0007` | Lo crea la dirección (P14) |

Cómo se captura, según la red:

- **Meta:** los anuncios que abren WhatsApp también permiten un mensaje prellenado, así que usan el mismo método del código. [POR VALIDAR] Si además conviene leer los datos del anuncio que WhatsApp entrega en el primer mensaje, como respaldo cuando el lead borra el código.
- **Todas las redes (Meta, Google, TikTok):** cada anuncio usa un enlace de WhatsApp con un **mensaje prellenado que lleva su código**, por ejemplo "Hola, quiero información [GA-0012]". n8n lee el código del primer mensaje, deduce la red por el prefijo y lo guarda; Laura no lo menciona.
- **Códigos:** prefijo por red (`MT`, `GA`, `TT`) y un número por anuncio. La lista de códigos y a qué anuncio corresponde la lleva el equipo de pauta. [POR VALIDAR] Dónde se lleva esa lista.
- **Sin código ni datos de anuncio:** el lead queda sin fuente y el consultor la completa si la conoce.

El código no se pierde con `#reinicio`, porque se guarda en el CRM al crear el lead (sección 3.1).

**Lo construido para Meta (2026-12-15):**
- `[CONFIRMADO]` Cuando alguien entra desde un anuncio de Meta que abre WhatsApp, Chatwoot recibe en el **primer mensaje** los datos del anuncio (ID, título). El flujo principal los guarda:
  - si la persona ya es lead: agrega el ID del anuncio al campo **Código de anuncio** (`cCodigoAnuncio`, varios valores, sin repetir), pone la fuente en Meta Ads y deja una nota en el lead;
  - si todavía no es lead: los guarda en los atributos de la conversación en Chatwoot, y `buscar_horarios` los pasa al lead cuando lo crea.
- `[CONFIRMADO]` A Laura le llega un dato de **Origen**: "llegó por un anuncio de Meta" (con el título) o "no sabemos por dónde llegó". Solo en el primer caso puede hablar del anuncio (A31).
- `[POR VALIDAR]` Falta probarlo con un anuncio real; se hará cuando haya campaña activa. El caso de la persona que todavía no es lead no se ha probado.
- `[PLANIFICADO]` Los códigos en mensaje prellenado (Google, TikTok) no están construidos: Laura ya no pasa ningún código a `buscar_horarios`.

## 4. Configuración en EspoCRM (sin tocar n8n)

### 4.1 Qué se configura por consultor

| Dato | Cómo | Quién lo cambia |
|---|---|---|
| Activo en agendamiento automático (sí / no) | Campo de la ficha de **Agendamiento automático** (sección 4.4) | Solo la gerente |
| Horas en que acepta asesorías, por día de la semana | Campos Lunes a Domingo de la ficha de **Agendamiento automático** (sección 4.4). Las vacaciones y días libres no van aquí: el consultor los marca como ocupados en su Google Calendar | El consultor (la suya) y la gerente (todas) |
| Calendario de trabajo | El consultor comparte con la cuenta central **su calendario principal** (el de su correo, que debe ser el mismo de su usuario en EspoCRM), con el permiso "Hacer cambios (ver eventos privados como libre/ocupado)". Laura solo mira y agenda en ese calendario; **el consultor es responsable de llevar allí todas sus ocupaciones** (dirección, 2026-12-09). Tiene que ser el principal: probado el 2026-12-09, en el principal el consultor queda como organizador y **anfitrión del Meet**; en un calendario secundario el anfitrión queda siendo la cuenta central y el consultor ni siquiera puede entrar sin invitación | Consultor |
| Activo | Estado del usuario en EspoCRM | Gerente |

**Entra un consultor:** se crea su usuario; la gerente le crea su ficha de Agendamiento automático y marca "Activo"; el consultor marca sus horas una sola vez y comparte su calendario (sección 6).
**Sale un consultor:** se desactiva su usuario o la gerente desmarca "Activo" en su ficha.

### 4.2 Regla de asignación: dispensador de turnos (dirección, 2026-12-09, A15)

**Problema que resuelve:** cada lead corre en su propia ejecución de n8n. Si varios califican al mismo tiempo, todos leerían el CRM en el mismo segundo y quedarían con el mismo consultor.

**Cómo funciona:**
1. En el Postgres del agente hay **un solo contador** (tabla `turnos_agendamiento`, una fila; creada el 2026-12-09). No guarda datos de leads ni de consultores: es como el rollo de fichas de un dispensador.
2. Cada lead que califica lo aumenta en 1 con una sola instrucción atómica (`UPDATE … RETURNING`), así que cada ejecución recibe un número distinto aunque lleguen muchas a la vez.
3. La lista de **consultores disponibles** sale del CRM en el momento (activos, con "Activo" y calendario compartido), siempre en el mismo orden.
4. El número recorre esa lista: le toca el consultor en la posición *número mod cantidad de disponibles*. Si ese no tiene espacio en el plazo, pasa al siguiente.

**Ejemplo:** 10 leads a la vez con 3 consultores disponibles quedan 4, 3 y 3, y el siguiente grupo sigue desde donde quedó.

**Lo que decide el gerente desde el CRM:** quién entra en la rotación (uno, varios, todos o solo él), marcando o desmarcando "Activo". Un consultor que entra se suma a la lista desde el siguiente turno.

**Dos leads que eligen la misma hora del mismo consultor:** `agendar_asesoria` revisa de nuevo el calendario antes de crear la cita; el primero en confirmar se queda con la hora y al segundo Laura le ofrece otras.

**Para más adelante:** repartos desiguales (por ejemplo, que un consultor reciba el doble) con un campo "Peso" en el usuario.

### 4.3 Campos del lead

Los campos personalizados del lead en EspoCRM siguen pendientes ([ficha del CRM](../../04-technology/crm/README.md)). Con este diseño son indispensables (sección 3.2, paso 3), junto con los campos personalizados de la reunión (sección 3.3).

### 4.4 Entidad "Agendamiento automático" (dirección, 2026-12-09)

**Por qué una entidad:** en EspoCRM solo el administrador edita a otros usuarios, y los calendarios de horario laboral también son solo del administrador. La dirección pidió que cada consultor configure su horario una sola vez, que la gerente pueda cambiar todos y que la gerente no sea administradora. Se llama "Agendamiento automático" y no "Horario Laura" para que sirva también a otros agentes o canales.

Una ficha por consultor:

| Campo | Tipo | Uso |
|---|---|---|
| Nombre | Texto (viene con la entidad) | Nombre del consultor |
| Asignado a | Usuario (viene con la entidad) | El consultor dueño de la ficha |
| Activo | Booleano, desmarcado por defecto | Entra o no en la rotación de turnos (sección 4.2) |
| Lunes inicio 1, Lunes fin 1, Lunes inicio 2, Lunes fin 2 … igual hasta Domingo (28 campos) | Lista de opciones (Enum) con horas cada 30 minutos y una opción vacía | Hasta dos horarios por día, que decide cada consultor: uno si trabaja de corrido, dos si parte el día, ninguno si no atiende (dirección, 2026-12-09). Laura ofrece citas de 1 hora que caben completas dentro de un horario. [POR VALIDAR] Rango de horas de las opciones |

Permisos:

| Rol | Sobre la entidad | Sobre "Activo" |
|---|---|---|
| Consultor | Leer y editar la propia; no crear ni borrar | Solo leer |
| Gerente | Crear, leer y editar todas | Leer y editar |
| Usuario de API (n8n) | Leer todas | Leer |

### 4.5 Campos del CRM que escribe Laura (leídos de la configuración el 2026-12-09)

| Dato | Campo interno | Valores / regla |
|---|---|---|
| Estado del lead | `status` | `Prospecto` al asignar, `Agendado` al agendar; `Seg pasivo` lo pone el CRM (P12, P13) |
| Intentos de agenda | `cIntentosDeAgenda` | `Primer intento`, `Segundo intento`, `Tercer intento` |
| Fuente | `source` ("Fuente de prospecto") | `Meta Ads`, `Google Ads`, `Tiktok Ads` |
| Código de anuncio | `cCodigoAnuncio` | Varios valores: los ID de los anuncios de Meta por los que llegó, sin repetir (2026-12-15) |
| Nombre | `firstName`, `lastName` | |
| Teléfono | `phoneNumber` | Obligatorio, con +57 |
| Correo | `emailAddress` | |
| Edad | `cEdad` | Obligatorio, 0 a 100 |
| Ingresos | `cIngresos` | Obligatorio, mínimo 4.000.000. Se guarda el **límite inferior del rango** que da el lead; el rango completo va en la descripción (dirección, 2026-12-09). Como Laura solo agenda desde 5 millones, el mínimo del CRM no bloquea |
| Interés | `cProductoDeInteres` | `Protección`, `Pensión`, `Educación`, `Ahorro - Inversión` (varios) |
| Ciudad | `addressCity` | |
| Consultor | `assignedUser` | |
| Equipos del lead y de la reunión | `teams` | **Siempre** con el equipo del consultor (dirección, 2026-12-09). Se toma el equipo por defecto del usuario del consultor; si no tiene, todos sus equipos. Al lead se le suman a los que ya tenga, sin quitar ninguno. El rol del usuario de API tiene el permiso de asignación en **"equipo"** y el usuario de API está en el equipo **Estelares** (dirección, 2026-12-15): así puede asignar leads y reuniones a los consultores de ese equipo. Con "no" el CRM rechazaba crear el lead (error 403). Un consultor que no esté en un equipo del usuario de API no se le puede asignar |
| Resumen del triage | `description` | |
| Estado de la reunión | `status` de Meeting | `Planned`, `Held`, `Not Held` (Planeada, Realizada, No realizada) |
| Enlace de Meet | `cEnlaceMeet` de Meeting (URL) | Creado el 2026-12-09 |
| ID del evento de Google | `cIdEventoGoogle` de Meeting (texto) | Creado el 2026-12-09. Laura lo usa para reagendar o cancelar |

**Permisos del usuario de API del CRM** (rol "asistente virtual", ajustado con aprobación de la dirección el 2026-12-09): Leads crear, leer todos y editar todos, sin borrar; Reuniones crear, leer todas y editar todas, sin borrar (para reagendar y cancelar: encontrar la reunión del lead, con el ID del evento de Google, y actualizarla); Usuarios leer todos. La disponibilidad se valida siempre en Google Calendar, no en las reuniones del CRM.

## 5. Aviso al gerente por Telegram

Usa un bot de Telegram (gratuito) con la credencial `Telegram Laura Anfora` en n8n, la misma de las alertas de error. El `chat_id` del gerente va en el nodo de configuración, no en el repositorio.

**Con consultor asignado:**

```text
⚠️ Lead que necesita atención
Lead: Ana Gómez
Consultor asignado: Carlos Pérez
Qué pasa: dice que el consultor no se conectó a la reunión de esta mañana y está molesta.
Necesita que alguien lo atienda.
Ver conversación: <enlace a Chatwoot>
```

**Sin consultor asignado:** el mismo mensaje sin la línea "Consultor asignado".

El texto de "Qué pasa" lo escribe Laura en una o dos frases. El enlace lleva a la conversación en Chatwoot, para que el gerente pueda responder desde ahí.

### Casos que se escalan (ejemplos)

| Caso | Ejemplo |
|---|---|
| Pide hablar con una persona | "Prefiero que me llame alguien" |
| Ya es cliente y tiene un trámite | Pólizas, cobros, reclamaciones |
| No se puede reagendar | El consultor no tiene espacio en el plazo, o el lead ya movió la cita el máximo de veces |
| Insiste en datos que Laura no puede dar | Aseguradora, precios ([`DEC-0009`](../../00-governance/decisions/DEC-0009-laura-remite-producto-al-asesor.md)) |
| Queja | "El consultor no se conectó a la reunión" |
| No viene por la asesoría | Busca trabajo, vende algo, proveedor |
| Menor de edad | "Tengo 16 años" |
| No hay agenda | Ningún consultor habilitado, o el que le toca no tiene espacio en el plazo |
| Situación delicada | Enfermedad grave, pérdida reciente |
| Mensajes ofensivos o spam | Después de un primer intento respetuoso |
| Falla técnica | Error de Laura, de Google o del CRM |

## 6. Conexión con Google Calendar (cuentas personales)

1. Ánfora crea **una cuenta de Google central** para la agenda. Se conecta una sola vez en n8n como credencial (OAuth), según [`DEC-0002`](../../00-governance/decisions/DEC-0002-secretos-como-credenciales-de-n8n.md).
2. Cada consultor, al entrar, **comparte su calendario** con esa cuenta con el permiso **"Hacer cambios en los eventos"**. Con eso, n8n puede ver cuándo está ocupado y crear la cita en su calendario.
3. Cuando sale, deja de compartirlo (o el gerente lo desmarca en el CRM).

[POR VALIDAR] Probar con una cuenta personal que:
- el enlace de Meet se genera cuando el evento lo crea la cuenta central en el calendario compartido;
- la invitación le llega al lead;
- el consultor aparece como organizador **y como anfitrión del Meet**, para que pueda admitir al lead si entra con otra cuenta.

**Por qué en el calendario del consultor y no en el de la cuenta central:** si el evento fuera de la cuenta central, ella sería la anfitriona del Meet y nadie estaría conectado con esa cuenta para admitir participantes; además, la cita no bloquearía la agenda del consultor hasta que la aceptara.

**Límite de las cuentas gratuitas de Google Meet:** las reuniones de dos personas pueden durar hasta 24 horas; las de tres o más se cortan a los 60 minutos. La asesoría es de dos personas (consultor y lead); si se suma una tercera, se corta al llegar a la hora.

Por ser un repositorio público, aquí no se escribe el correo de la cuenta central.

### 6.1 Resultado de la prueba de Meet (2026-12-09)

| Prueba | Resultado |
|---|---|
| Evento creado por la cuenta central en el **calendario secundario** del consultor | Se crea con Meet, pero el anfitrión es la cuenta central: el consultor no puede entrar sin que lo admitan. Descartado |
| Igual, invitando también al consultor | Entra, pero como invitado: no puede admitir a otros, sacar participantes ni terminar la llamada. Descartado por la dirección |
| Evento creado por la cuenta central en el **calendario principal** del consultor | El consultor es organizador y **anfitrión del Meet**. Es el diseño elegido |

Para la construcción: fijar la zona horaria `America/Bogota` en los flujos. En la prueba el evento quedó en la zona de n8n (Nueva York), que hoy coincide con Bogotá pero se desfasa una hora con el horario de verano de EE. UU.

## 7. Pendiente de definir

| # | Pendiente | Propuesta mientras tanto |
|---|---|---|
| P1 | ~~Regla de asignación entre varios consultores~~ | Dispensador de turnos entre consultores disponibles (A15, sección 4.2) |
| P2 | ~~Hasta cuántos días adelante se buscan horarios~~ | 20 días, priorizando la fecha más cercana (A21) |
| P3 | Anticipación mínima para agendar | No ofrecer espacios en las próximas 2 horas |
| P4 | Qué pasa si el consultor que le toca no tiene espacio en el plazo | Pasa al siguiente consultor disponible, antes de ofrecer horarios. Si ninguno tiene espacio, se escala al gerente por Telegram |
| P5 | Recordatorios al lead (por ejemplo, el día anterior) | Fuera del piloto. Ojo con los horarios legales de mensajes que inicia la empresa ([`DEC-0008`](../../00-governance/decisions/DEC-0008-laura-responde-a-cualquier-hora.md)) |
| P6 | ~~Reagendar por WhatsApp~~ | Incluido desde el piloto (A12, sección 3.4) |
| P7 | Aviso de tratamiento de datos (P10), ahora que se pide el correo | Sigue pendiente; es más necesario con este diseño |
| P8 | ~~Qué datos del lead viajan a Telegram~~ | `HISTÓRICO` Solo nombre, consultor y motivo; nada de ingresos ni edad. **Dirección (2026-12-11):** los avisos a la gerente llevan toda la información del caso (A30) |
| P9 | Canal para avisar al consultor de una cita nueva, reagendada o cancelada (A12, A13) | [POR VALIDAR] Opciones: WhatsApp (mensaje que inicia la empresa: fuera de la ventana de 24 h exige una plantilla aprobada por Meta y tiene costo), Telegram (gratis, si los consultores lo usan), correo, o notificación de EspoCRM. Además, el cambio ya se ve en su Google Calendar. **Dirección (2026-12-09):** si el lead ya tiene consultor asignado y necesita hablar con él, **no** se pasa la conversación al equipo Asesores de Chatwoot: se **notifica a su consultor** que el lead quiere hablar con él. Se construye al final del piloto. **Dirección (2026-12-11):** antes de avisar, Laura pregunta el motivo y resuelve con la asesoría lo que se puede resolver ahí (A17); reagendar y cancelar no generan paso a una persona (A18); la cancelación se avisa con su motivo (A19); el consultor contacta al lead desde su teléfono (A20). **Por ahora (dirección, 2026-12-11):** los avisos van al chat de Telegram de la gerente y ella decide (A24). El aviso directo al consultor queda pendiente de la gerente (P16) |
| P15 | Qué hacer con las quejas | Se define más adelante (dirección, 2026-12-11). Mientras tanto sigue lo que dice el prompt vigente |
| P16 | Decisiones para consultar con la gerente (2026-12-11) | **No están tomadas; se construyen solo con aprobación de la gerente.** (1) Si se avisa directamente al consultor de sus citas nuevas, reagendadas o canceladas (incluidos los cambios a última hora de A25), y por qué canal: Telegram, que obligaría a todos los consultores a tenerlo y no es común en Colombia, o WhatsApp con plantillas aprobadas por Meta para los consultores. Mientras tanto, los avisos van al chat de la gerente (A24). (2) **Reagendar sin agenda del consultor:** cuando un lead que ya tiene consultor y cita quiere reagendar y su consultor no tiene agenda en los 20 días (A21), en lugar de avisar a la gerente (A23) se buscaría otro consultor con agenda disponible, se agendaría con él y se le quitaría el lead al anterior. Es un supuesto sugerido; mientras la gerente no lo confirme, rige A23. No toca la asignación de leads nuevos, que ya está definida en A15 |
| P10 | Cuántas veces se puede mover una cita y con cuánta anticipación | `HISTÓRICO` 2 veces; no mover con menos de 2 horas de anticipación (se escala al gerente). **Dirección (2026-12-11):** Laura mueve la cita hasta 30 minutos antes, sin pasar a una persona. El tope de veces lo reemplaza P13 |
| P11 | Si cancelar también lo hace Laura | Sí, después de ofrecer reagendar (sección 3.4) |
| P12 | Estados del CRM que usa Laura | CONFIRMADO por la dirección (2026-12-09): lead al asignarlo = **Prospecto**; lead con asesoría agendada = **Agendado**. [POR VALIDAR] Estados de la reunión (vigente, realizada, cancelada), si las citas usan la entidad Reunión |
| P13 | Uso del campo "Intentos de agenda" del lead (Primer, Segundo, Tercer intento) | CONFIRMADO por la dirección (2026-12-09): cuenta igual una **reprogramación** que una **inasistencia** (no canceló y no se conectó). La primera cita es el primer intento y cada reprogramación o inasistencia sube uno. Al llegar al tercer intento, el lead pasa automáticamente a **Seguimiento pasivo** y **por ahora no se genera ninguna notificación** (dirección, 2026-12-09; reemplaza el tope de P10). Ese cambio **ya lo hace el CRM**; el flujo no toca el estado. Si un lead en Seguimiento pasivo vuelve a escribir, **es recuperable**: Laura le responde dudas y le ofrece agendar de nuevo con el mismo consultor (dirección, 2026-12-09). Al agendar de nuevo, el lead pasa a **Agendado** y "Intentos de agenda" vuelve a **Primer intento** (dirección, 2026-12-09). [POR VALIDAR] Cómo se detecta la inasistencia (la marca el consultor en el CRM) |
| P14 | Valores de "Fuente de prospección" y campos de anuncio (sección 3.6) | La dirección los crea en el CRM (2026-12-09): valores Meta Ads, Google Ads y TikTok Ads, y el campo "Código de anuncio". El código identifica el anuncio; no se guarda un detalle aparte (dirección, 2026-12-09). Falta confirmar los nombres internos de los campos para la API |

## 8. Orden de construcción sugerido

1. **Decisión de la dirección** (`DEC-0010`) que apruebe este diseño.
2. **EspoCRM:** campos del lead, entidad **Agendamiento automático** con sus permisos (sección 4.4). Rol del usuario de API con lectura de usuarios y equipos, y creación y edición de leads y reuniones. Validar la versión.
3. **Google:** cuenta central, credencial en n8n y prueba con un consultor (sección 6).
4. **Telegram:** ~~bot, credencial y `chat_id` del gerente~~ (hecho el 2026-12-09: credencial `Telegram Laura Anfora`; alertas de error publicadas).
5. **n8n:** contador de turnos y subflujos `buscar_horarios`, `agendar_asesoria`, `reagendar_asesoria` y `escalar_a_gerente`. Canal de aviso al consultor (P9).
6. **Prompt de Laura y KB-0003:** nueva versión que agenda, reagenda y pide el correo.
7. **Pruebas** con un número de prueba y un consultor de prueba antes de abrirlo a los leads.

## 9. Diseño técnico: reagendar, cancelar y 2 opciones (RECOMENDACIÓN, 2026-12-11)

Aplica las decisiones A17 a A24 sobre lo que ya está construido en n8n. No toca lo pendiente de la gerente (P16). Nada de esto se construye ni se publica sin autorización de la dirección para cada cambio.

### 9.1 Punto de partida (revisado en n8n el 2026-12-11)

| Pieza | Hoy |
|---|---|
| `buscar_horarios` | Busca desde ahora + 2 h hasta 8 días. Devuelve hasta 3 opciones en días distintos. Franjas: mañana (antes de 12), tarde (12 a 18) y noche (desde 18). Si el lead no tiene consultor, toma turno y crea el lead en Prospecto |
| `agendar_asesoria` | Valida que el espacio esté dentro del horario del consultor y libre en su Google Calendar, crea el evento con Meet en el calendario del consultor, pasa el lead a Agendado ("Primer intento") y crea la reunión en EspoCRM con `cIdEventoGoogle` |
| Reagendar y cancelar | No existen: el prompt v5 los pasa con `pasar_a_asesor` |
| Telegram | Solo las alertas de error, con la credencial `Telegram Laura Anfora` y el chat de la gerente |

### 9.2 Cambios en `buscar_horarios`

1. **Plazo de 20 días (A21):** la búsqueda va desde ahora + 2 h (P3) hasta el final del día 20. Con `modo: reagendar`, desde ahora + 30 minutos (A29).
2. **Franjas (A22):** mañana antes de las 12 y tarde desde las 12, sin franja de noche. Si Laura pide "noche", se trata como tarde desde las 6 p. m.
3. **Elegir 2 opciones (A22).** Primero se calculan todos los espacios libres reales del consultor (su horario en el CRM menos lo ocupado en Google), ordenados del más cercano al más lejano. Luego:
   - si el horario del consultor tiene tramos en la mañana y en la tarde, y hay espacios libres en las dos: el más cercano de la mañana y el más cercano de la tarde;
   - si solo atiende en una franja, o solo hay espacios en una: el más cercano y el siguiente en otro día; si no hay otro día, el siguiente que empiece al menos 2 horas después;
   - si Laura pidió una franja o una fecha: los dos más cercanos dentro de eso, en días distintos cuando se pueda.
4. **Nuevo dato de entrada `modo`** (`agendar` o `reagendar`). Con `reagendar`:
   - usa solo el consultor asignado al lead, nunca toma turno y no crea ni asigna leads;
   - el espacio de la cita actual no cuenta como ocupado, para poder moverla dentro del mismo día;
   - si no hay ningún espacio en los 20 días, avisa a la gerente por Telegram (9.6) y responde `ok: false` con `motivo: "sin_agenda"`.

### 9.3 Nueva herramienta `reagendar_asesoria` (A12, A18)

**Entrada:** teléfono e `inicio` del nuevo horario. No pide el correo: la invitación ya existe.

1. Busca el lead por teléfono y su reunión vigente en EspoCRM: estado "Planned", fecha desde ahora, la más cercana.
2. Valida:
   - que exista la reunión;
   - que el nuevo horario empiece al menos 30 minutos después de ahora (A29). Si faltan menos de 30 minutos para la cita actual, Laura sigue A25;
   - que el nuevo horario esté dentro del horario del consultor y libre en su Google Calendar, sin contar la cita actual.
3. **Mueve el mismo evento** en el calendario del consultor (`cIdEventoGoogle`), con aviso a los invitados. Se conserva el enlace de Meet.
4. Actualiza la reunión en EspoCRM con la nueva fecha y anota el cambio en la descripción.
5. Actualiza el lead:
   - "Intentos de agenda" pasa al siguiente valor (P13);
   - en la descripción queda "Asesoría reagendada por Laura: antes … ahora …".
6. No avisa de la cita reagendada: queda pendiente de la gerente (A24, P16).
7. Responde a Laura con el día, la hora, el consultor y el enlace de Meet.

### 9.4 Nueva herramienta `cancelar_asesoria` (A18, A19)

**Entrada:** teléfono y `motivo`. El motivo es obligatorio: Laura lo pregunta antes.

1. Busca el lead y su reunión vigente, como en 9.3.
2. Cancela el evento en el calendario del consultor, con aviso a los invitados.
3. Actualiza la reunión en EspoCRM: estado de cancelada (P12) y el motivo en la descripción.
4. Anota en la descripción del lead: "Asesoría cancelada por el lead: [motivo]". No le cambia el estado mientras no se defina cuál (A27).
5. No avisa de la cita cancelada: queda pendiente de la gerente (A24, P16). El motivo queda en la reunión y en el lead.
6. Responde a Laura `ok`.

### 9.5 Cambio en `agendar_asesoria`

No avisa de la cita nueva: queda pendiente de la gerente (A24, P16). Recibe `conversacion_id` por si más adelante se define un aviso.

### 9.6 Avisos por Telegram al chat de la gerente (A23, A24, A28)

**Solo dos avisos:** falta de agenda del consultor al reagendar (A23) y lead que insiste en hablar con una persona (A28, herramienta `escalar_a_gerente`). Los de cita nueva, reagendada o cancelada están pendientes de la gerente (P16) y no se envían; sus ejemplos de abajo quedan como **RECOMENDACIÓN** por si se aprueban.

**Configuración:** se usa la misma credencial de las alertas de error. El `chat_id` va en el nodo de configuración de cada flujo, no en este repositorio.

**Datos del aviso:** toda la información del caso (A30): nombre y teléfono del lead, consultor, fechas, motivo, datos del triage y enlace a la conversación en Chatwoot. Si Telegram falla, la herramienta sigue y la falla queda en las alertas de error.

```text
📅 Cita nueva
Lead: Ana Gómez
Consultor: Carlos Pérez
Fecha: jueves 17 de diciembre, 8:00 a. m.
```

```text
🔁 Cita reagendada
Lead: Ana Gómez
Consultor: Carlos Pérez
Antes: jueves 17 de diciembre, 8:00 a. m.
Ahora: viernes 18 de diciembre, 5:00 p. m.
```

```text
❌ Cita cancelada
Lead: Ana Gómez
Consultor: Carlos Pérez
Cita: jueves 17 de diciembre, 8:00 a. m.
Motivo: le salió un viaje de trabajo
```

```text
⚠️ Lead que desea reagendar sin agenda disponible
Lead: Ana Gómez
Consultor: Carlos Pérez
Cita actual: jueves 17 de diciembre, 8:00 a. m.
El consultor no tiene agenda disponible en los próximos 20 días. Por favor validar el caso.
```

### 9.7 Cambios en el prompt de Laura (v6)

| Tema | Regla nueva |
|---|---|
| Pide un asesor (A17) | Si no sabe el motivo, lo pregunta. Si es por precios, por lo que se ofrece o por dudas parecidas, le explica que en la asesoría su asesor le responde todas sus inquietudes y, si no tiene cita, le ofrece agendarla. Si el motivo es otro o insiste, sigue usando `pasar_a_asesor` mientras la dirección no defina otra cosa |
| Ofrecer horarios (A22) | Ofrece las 2 opciones tal como llegan. Si son de mañana y de tarde, pregunta así: "¿te queda mejor en la mañana, a las 8:00, o en la tarde, a las 5:00?" |
| Ninguna le sirve | Pregunta si prefiere mañana o tarde, o qué día, y vuelve a buscar |
| Reagendar (A18) | Usa `buscar_horarios` con `modo: reagendar`, ofrece las 2 opciones y, cuando elija, usa `reagendar_asesoria`. Confirma la nueva fecha y le recuerda que el enlace de Meet es el mismo |
| Sin agenda (A23) | Si `buscar_horarios` responde `sin_agenda`, le dice que estamos validando la agenda de los consultores para ofrecerle una nueva cita. La cita actual sigue en pie |
| Cancelar (A18, A19) | Le pregunta el motivo y le ofrece reagendar. Si insiste, usa `cancelar_asesoria` con el motivo y se despide con amabilidad, dejando la puerta abierta |
| Se quita | "Por ahora usa pasar_a_asesor con el motivo Quiere reagendar o Quiere cancelar" |

En el flujo de Laura se agregan dos herramientas (`reagendar_asesoria` y `cancelar_asesoria`) y el campo `modo` en `buscar_horarios`.

### 9.8 Pruebas antes de abrirlo a los leads

Solo con un lead de prueba y la conversación de prueba. No se usan leads ni citas reales.

| # | Caso | Resultado esperado |
|---|---|---|
| 1 | Consultor con mañana y tarde | 2 opciones: la más cercana de la mañana y la más cercana de la tarde |
| 2 | Consultor solo de tarde | 2 opciones de tarde en días distintos |
| 3 | Agendar | Cita creada y aviso "Cita nueva" en Telegram |
| 4 | Reagendar | Se mueve el mismo evento, el Meet no cambia, sube "Intentos de agenda" y llega el aviso "Cita reagendada" |
| 5 | Reagendar con menos de 30 min | Laura no la mueve (ver 9.9) |
| 6 | Reagendar sin agenda en 20 días (calendario de prueba bloqueado) | Laura dice que estamos validando la agenda y llega el aviso a la gerente |
| 7 | Cancelar | Pregunta el motivo, ofrece reagendar; al insistir cancela y llega el aviso con el motivo |
| 8 | Pide un asesor por precios | Laura explica que en la asesoría se lo resuelven y ofrece agendar |

### 9.9 Respuestas de la dirección (2026-12-11) y lo que sigue por validar

| # | Pregunta | Respuesta o estado |
|---|---|---|
| V1 | Faltan menos de 30 minutos para la cita | **Dirección (A25):** Laura primero pregunta si quiere cancelar o mover y por qué. Si quiere moverla, valida la agenda del consultor para ese horario; si no se puede, le ofrece el horario libre más cercano. Si se llega a un acuerdo, se notifica. **[POR VALIDAR]** A quién y por dónde: pendiente de la gerente (P16); mientras tanto no se envía aviso (A24) |
| V2 | Lead en "Tercer intento" que quiere reagendar | **Dirección:** se reagenda y se mantiene en "Tercer intento" (no sube más) |
| V3 | Estados al cancelar | **Dirección (A27):** la reunión queda cancelada. **[POR VALIDAR]** El estado del lead está por definir; mientras tanto no se cambia. Confirmar que el estado cancelada exista para las reuniones en EspoCRM y su nombre interno (por defecto trae Planned, Held y Not Held) |
| V4 | Anticipación mínima del nuevo horario | **Dirección (A29):** al reagendar, 30 minutos; al agendar por primera vez, 2 horas |
| V5 | Pide un asesor por un motivo que la asesoría no resuelve, o insiste | **Dirección (A28, A30):** se notifica a la gerente por Telegram con toda la información del caso. Es la herramienta `escalar_a_gerente` de la sección 3.5 |
