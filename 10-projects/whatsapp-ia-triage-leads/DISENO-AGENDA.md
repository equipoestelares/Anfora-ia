---
id: PROJ-0002
titulo: Diseño del agendamiento automático de asesorías con Laura
estado: RECOMENDACIÓN
fase: EN DESARROLLO
dominio: tecnologia-seguridad
ambito: Cómo Laura elige al consultor, valida su disponibilidad, agenda y reagenda la asesoría virtual en Google Calendar, registra el lead en EspoCRM y escala por Telegram lo que no puede resolver
fuente: "Indicaciones de la dirección en sesión de trabajo, 2026-12-09; diseño de Claude Code"
ultima_actualizacion: 2026-12-09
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
    T --> H[Laura ofrece 2 o 3 horarios]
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
8. Devuelve a Laura 2 o 3 opciones y el consultor asignado.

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
2. Busca horarios **del mismo consultor** (A7), como en `buscar_horarios`, y Laura ofrece 2 o 3 opciones.
3. El lead elige. El flujo vuelve a verificar que el espacio siga libre.
4. **Mueve el mismo evento** en el Google Calendar del consultor (se conserva el enlace de Meet) y Google le envía la actualización al lead.
5. Actualiza la reunión en EspoCRM: nueva fecha; el lead pasa al siguiente valor de "Intentos de agenda" (P13).
6. **Avisa al consultor** del cambio: nombre del lead, hora anterior, hora nueva y enlace de Meet. Canal en la sección 7 (P9).
7. Deja una nota privada en Chatwoot y Laura confirma al lead la nueva fecha.

Si el consultor no tiene espacio en el plazo, o el lead ya movió la cita el máximo de veces (P10), se escala al gerente por Telegram.

**Cancelar** (RECOMENDACIÓN): si el lead quiere cancelar, Laura primero le ofrece reagendar. Si insiste, cancela el evento, marca la reunión como "No realizada" en EspoCRM con el motivo, y avisa al consultor por el mismo canal.

### 3.5 Herramienta `escalar_a_gerente` (reemplaza a `pasar_a_asesor`)

1. Pone la etiqueta `humano` en la conversación, para que Laura deje de responder.
2. Deja una nota privada en Chatwoot con el motivo.
3. Envía el aviso por Telegram al gerente (sección 5).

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
| Código de anuncio | `cCodigoDeAnuncio` | Texto |
| Nombre | `firstName`, `lastName` | |
| Teléfono | `phoneNumber` | Obligatorio, con +57 |
| Correo | `emailAddress` | |
| Edad | `cEdad` | Obligatorio, 0 a 100 |
| Ingresos | `cIngresos` | Obligatorio, mínimo 4.000.000. Se guarda el **límite inferior del rango** que da el lead; el rango completo va en la descripción (dirección, 2026-12-09). Como Laura solo agenda desde 5 millones, el mínimo del CRM no bloquea |
| Interés | `cProductoDeInteres` | `Protección`, `Pensión`, `Educación`, `Ahorro - Inversión` (varios) |
| Ciudad | `addressCity` | |
| Consultor | `assignedUser` | |
| Equipos del lead y de la reunión | `teams` | **Siempre** con el equipo del consultor (dirección, 2026-12-09). Se toma el equipo por defecto del usuario del consultor; si no tiene, todos sus equipos. Al lead se le suman a los que ya tenga, sin quitar ninguno. [POR VALIDAR] El rol del usuario de API tiene "Permiso de asignación: no"; funciona porque el usuario de API y el consultor de prueba comparten el equipo "Estelares pruebas". Con consultores de otros equipos, el CRM podría rechazar el guardado |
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
| P2 | Hasta cuántos días adelante se buscan horarios | 7 días |
| P3 | Anticipación mínima para agendar | No ofrecer espacios en las próximas 2 horas |
| P4 | Qué pasa si el consultor que le toca no tiene espacio en el plazo | Pasa al siguiente consultor disponible, antes de ofrecer horarios. Si ninguno tiene espacio, se escala al gerente por Telegram |
| P5 | Recordatorios al lead (por ejemplo, el día anterior) | Fuera del piloto. Ojo con los horarios legales de mensajes que inicia la empresa ([`DEC-0008`](../../00-governance/decisions/DEC-0008-laura-responde-a-cualquier-hora.md)) |
| P6 | ~~Reagendar por WhatsApp~~ | Incluido desde el piloto (A12, sección 3.4) |
| P7 | Aviso de tratamiento de datos (P10), ahora que se pide el correo | Sigue pendiente; es más necesario con este diseño |
| P8 | Qué datos del lead viajan a Telegram | Solo nombre, consultor y motivo; nada de ingresos ni edad |
| P9 | Canal para avisar al consultor de una cita nueva, reagendada o cancelada (A12, A13) | [POR VALIDAR] Opciones: WhatsApp (mensaje que inicia la empresa: fuera de la ventana de 24 h exige una plantilla aprobada por Meta y tiene costo), Telegram (gratis, si los consultores lo usan), correo, o notificación de EspoCRM. Además, el cambio ya se ve en su Google Calendar. **Dirección (2026-12-09):** si el lead ya tiene consultor asignado y necesita hablar con él, **no** se pasa la conversación al equipo Asesores de Chatwoot: se **notifica a su consultor** que el lead quiere hablar con él. Se construye al final del piloto |
| P10 | Cuántas veces se puede mover una cita y con cuánta anticipación | 2 veces; no mover con menos de 2 horas de anticipación (se escala al gerente) |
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
