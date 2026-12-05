---
id: PROJ-0001
titulo: ProspectaCRM — CRM de prospección y agenda de consultorías
estado: POR VALIDAR
fase: EN DESARROLLO
dominio: tecnologia-seguridad
ambito: Gestionar prospectos, llamadas, citas y seguimientos del proceso comercial
fuente: "SRC-0009 (captura del panel); SRC-0007 (prioridad CRM); SRC-0002"
fecha_inicio: desconocida
ultima_actualizacion: 2026-12-05
---

# PROJ-0001: ProspectaCRM

## 0. Resumen
Aplicación para gestionar la prospección: importar bases de contactos, organizar las llamadas del día, registrar si contestaron, agendar consultorías y no perder seguimientos. Responde a la prioridad estratégica "ser pioneros en CRM" ([prioridades](../../01-company/strategy/prioridades-estrategicas.md)).

La fase `EN DESARROLLO` se deduce de la captura (`SRC-0009`): un panel funcional sin datos y con botón "Deploy", que sugiere una aplicación Streamlit. [POR VALIDAR] Dónde está el código, quién lo desarrolla y si ya se usa.

## 1. Qué necesita saber este proyecto
- Etapas del proceso comercial y sus estados (prospecto → llamado → contestó → cita → propuesta → seguimiento → cierre o descarte).
- Perfil de cliente y criterios de calificación.
- Reglas de contacto: horarios, frecuencia y canales.
- Reglas de tratamiento de datos personales de los prospectos.

## 2. Qué conocimiento ya existe en el repositorio
- [`02-business/processes/proceso-comercial.md`](../../02-business/processes/proceso-comercial.md): etapas y reglas de contacto (Ley 2300 de 2023).
- [`02-business/commercial/perfil-de-cliente.md`](../../02-business/commercial/perfil-de-cliente.md): umbrales de ingreso, edad y segmento de médicos especialistas.
- [`02-business/services/portafolio-metlife.md`](../../02-business/services/portafolio-metlife.md): productos.

## 3. Qué está CONFIRMADO
Nada todavía. Todo depende de fuentes `POR VALIDAR`.

## 4. Qué está POR VALIDAR
Funciones visibles en la captura (`SRC-0009`):

| Módulo | Qué hace (según la captura) |
|---|---|
| Dashboard | Indicadores y embudo |
| Llamar hoy | Lista de llamadas del día |
| Modo Match | [POR VALIDAR] Propósito desconocido; posiblemente emparejar prospectos con el perfil o con un consultor |
| Contactos | Base de prospectos |
| Agenda | Citas de consultoría |
| Descartados | Prospectos descartados |
| Importar base | Carga masiva de contactos |
| Configuración | Ajustes |

Indicadores del panel:
- **Contactos:** totales, activos, nuevos, alertas activas.
- **Llamadas:** hoy (contestaron / no contestaron), semana.
- **Citas:** hoy, semana.
- **Descartados.**
- **Distribución por género:** hombres, mujeres, otro, sin definir.
- **Tasas:** contacto hoy, contacto semana, cita/contactado hoy.
- **Alertas y seguimientos vencidos.**
- **Embudo por estado.**
- **Próximas citas:** fecha, hora, nombre completo, empresa, teléfono, correo, tema, enlace, estado de la cita.

## 5. Qué conocimiento falta
- Código fuente, tecnología, alojamiento y quién lo mantiene.
- Modelo de datos y estados del embudo usados en la aplicación.
- Origen de las bases que se importan y si cuentan con autorización de tratamiento de datos.
- Si la aplicación aplica las reglas de horario y frecuencia de la Ley 2300.

## 6. Qué decisiones humanas requiere
- Si ProspectaCRM es la herramienta oficial de CRM de Ánfora.
- Política de tratamiento de datos de prospectos (autorización, retención y supresión).
- Quién tiene acceso a los datos.

## 7. Qué sistemas e integraciones necesita
[POR VALIDAR] Posibles: agenda (Google Calendar u otra), WhatsApp Business, enlace de videollamada (la tabla de citas tiene un campo "link") y LISA de MetLife (no integrable sin autorización de MetLife).

## 8. Qué entorno necesita
[POR VALIDAR] Entorno DEV/TEST para desarrollo. En PROD contendrá datos personales reales: requiere controles de acceso y alojamiento seguro.

## 9. Riesgos
- **Datos personales** (nombre, teléfono, correo, empresa) de terceros: riesgo legal (Ley 1581 de 2012) y de seguridad. Entra en **revisión cruzada**.
- **Contacto excesivo:** un CRM orientado a "llamar hoy" debe impedir contactar fuera de horario o con más frecuencia de la permitida.
- **Campo de género:** dato personal; justificar su uso o eliminarlo.

## Escalamiento a DEC-XXXX
Sí, cuando se apruebe como herramienta oficial: registrar una DEC con alcance, política de datos y responsable. Es de alto impacto (privacidad).

## Ideas de IA para este proyecto `[RECOMENDACIÓN]`
- Priorizar la lista "Llamar hoy" según el perfil de cliente y el historial.
- Sugerir el ángulo de invitación (pensión, educación, protección) según los datos del prospecto.
- Redactar el resumen de la consultoría y la propuesta estandarizada (prioridad estratégica 3).
