# CLAUDE.md — Anfora AI

## Propósito del repositorio

Este repositorio contiene la arquitectura, el conocimiento estructurado, el gobierno, la documentación técnica, las instrucciones, los prompts, los agentes y los estándares del sistema de inteligencia artificial de Anfora.

Es la fuente versionada de conocimiento y configuración para construir una empresa AI-First.

---

## Principios de trabajo

1. No inventar información empresarial.
2. No asumir procesos, reglas, responsables, precios, condiciones, estados, integraciones o decisiones que no estén documentados.
3. Cuando falte información, marcarla explícitamente como pendiente de validación.
4. Diferenciar siempre entre:
   * CONFIRMADO
   * POR VALIDAR
   * PLANIFICADO
   * HISTÓRICO
   * RECOMENDACIÓN
5. No convertir una recomendación en una regla empresarial sin aprobación explícita.
6. Mantener consistencia entre documentos.
7. Priorizar claridad, trazabilidad y mantenibilidad.
8. Evitar duplicar conocimiento cuando pueda existir una única fuente de verdad.
9. Documentar las decisiones importantes.
10. Antes de modificar información existente, revisar su impacto sobre otros documentos.

---

## Alcance empresarial

Ánfora es la marca de una agencia de consultores en protección que comercializan seguros de vida de **MetLife Colombia**. Ánfora no es la aseguradora: MetLife asume el riesgo y emite las pólizas. Resumen en `01-company/master-context/CONTEXTO_MAESTRO_EMPRESA.md`.

[POR VALIDAR] Forma jurídica de Ánfora y de su relación con MetLife.

Nunca presentar condiciones de producto como propias de Ánfora: rigen los clausulados de MetLife.

Nunca asumir que una regla, proceso, condición o responsabilidad de una entidad o país aplica automáticamente a otro.

---

## Países o sedes

Actualmente existen operaciones en:

* Colombia, con base declarada en Medellín (Antioquia). [POR VALIDAR] Cobertura en otras ciudades.

Los mercados futuros se tratan como PLANIFICADOS mientras no exista confirmación de operación activa.

---

## Manejo del conocimiento

Toda información se clasifica según uno de estos estados:

### CONFIRMADO
Información actualmente validada y vigente.

### POR VALIDAR
Información existente cuya vigencia, precisión o interpretación requiere confirmación.

### PLANIFICADO
Decisión, proceso o capacidad futura que todavía no está operativa.

### HISTÓRICO
Información que existió anteriormente pero ya no debe utilizarse como estado vigente.

### RECOMENDACIÓN
Propuesta de arquitectura, proceso o mejora que todavía no ha sido aprobada.

El detalle operativo está en `00-governance/standards/KNOWLEDGE_GOVERNANCE.md`.

---

## Conflictos de información

Si dos documentos presentan información diferente:

1. No elegir arbitrariamente cuál es correcta.
2. Registrar la contradicción.
3. Identificar las fuentes involucradas.
4. Solicitar validación.
5. No actualizar la fuente oficial hasta tener confirmación.

---

## Información sensible

No almacenar en este repositorio:

* contraseñas;
* API keys;
* access tokens y refresh tokens;
* claves SSH privadas;
* credenciales de bases de datos, de automatizaciones o de correo;
* datos personales sensibles de clientes, empleados o proveedores;
* documentos de identidad;
* expedientes individuales;
* información privada que no sea necesaria para documentar procesos o arquitectura.

Los secretos se mantienen en sistemas diseñados para gestión segura de credenciales.

---

## Repositorio documental operativo

[POR VALIDAR: sistema pendiente de definir, por ejemplo Google Drive o SharePoint] funciona como repositorio documental operativo. Los expedientes y archivos reales permanecen allí y no se copian a este repositorio.

Este repositorio puede contener documentación sobre su estructura, convenciones, procesos, tipos documentales, automatizaciones, metadatos y reglas de acceso, pero no los expedientes reales.

---

## GitHub

GitHub funciona como fuente versionada para conocimiento empresarial estructurado, arquitectura de IA, documentación técnica, prompts, instrucciones, estándares, agentes, automatizaciones documentadas, modelos, gobierno y código relacionado cuando corresponda.

---

## Ramas de git

1. Nunca se trabaja ni se hace commit directamente en `main`.
2. Una rama por frente de trabajo (por ejemplo `equipo-comercial`), no una por cambio.
3. `main` recibe una rama solo cuando la dirección lo aprueba explícitamente.
4. Commit y push solo cuando se piden. Antes de subir, revisar que no haya secretos ni datos personales.
5. Nombres claros que digan el frente de trabajo.
6. No borrar ramas sin que la dirección lo pida.

---

## Cambios

Antes de realizar cambios relevantes:

1. Revisar el documento afectado.
2. Identificar dependencias.
3. Modificar únicamente lo necesario.
4. Registrar cambios relevantes cuando corresponda.
5. Mantener lenguaje claro y estructurado.
6. Evitar introducir datos no confirmados.

---

## Automatización e IA

No automatizar un proceso únicamente porque sea técnicamente posible.

Antes de proponer automatización:

1. Comprender el proceso actual.
2. Identificar responsable.
3. Identificar reglas de negocio.
4. Determinar entradas y salidas.
5. Identificar excepciones.
6. Evaluar riesgos.
7. Determinar qué debe permanecer bajo control humano.

---

## Sistemas productivos

Que Claude disponga técnicamente de permisos (MCP, API, CLI, SDK, base de datos u otra integración) NO constituye autorización para modificar un sistema productivo.

### Permitido sin autorización adicional

Consultar, inspeccionar, analizar, documentar, comparar configuraciones, detectar problemas, identificar riesgos, formular recomendaciones y preparar propuestas de cambio, siempre que sean efectivamente de solo lectura.

### Requiere autorización humana explícita para la acción concreta

Crear, modificar o eliminar recursos; cambiar conexiones, parámetros o expresiones; activar o desactivar workflows; publicar cambios; ejecutar workflows manualmente; pruebas con efectos reales; modificar webhooks, credenciales, variables o secretos; alterar datos productivos; cualquier otra operación con efectos externos.

### Alcance de la autorización

Una autorización corresponde a una acción o conjunto de cambios concretos, no es permanente y no se extiende a otros sistemas o recursos. Ante la duda, tratar la acción como escritura y pedir autorización.

### DEV / TEST

Los entornos explícitamente clasificados como DEV o TEST podrán tener reglas diferentes, que se definirán aparte. No asumir que un recurso es DEV o TEST porque su nombre lo sugiera.

---

## Herramientas actuales conocidas

Indicadas por la dirección (detalle en `04-technology/`):

* **CRM: EspoCRM** autohospedado en la VPS de Hostinger. [POR VALIDAR] Versión, API y relación con ProspectaCRM (`PROJ-0001`).
* **Chatwoot**: instalado en la VPS; bandeja de WhatsApp con la API oficial de Meta (`DEC-0003`).
* **n8n**: instalado en la VPS; automatización y orquestación.
* **Postgres con pgvector**: instalado en la VPS para los agentes de IA (`DEC-0005`).
* **WhatsApp con IA (Laura)**: en desarrollo, ver `PROJ-0002`.
* [PLANIFICADO] Canales de marca: Instagram, Facebook y TikTok `@somos.anfora`, WhatsApp Business, correo y web en `somosanfora.co`. Ver `06-marketing/brand/ecosistema-digital.md`.
* [POR VALIDAR] LISA (*Life Insurance Sales Application*), herramienta comercial de MetLife para consultores.
* [POR VALIDAR] Agenda y almacenamiento de documentos: pendientes de documentar.

No asumir configuraciones, credenciales, relaciones o flujos no documentados.

---

## Reglas para Claude Code

* Revisar primero la estructura existente.
* Evitar crear carpetas o archivos redundantes.
* No reorganizar grandes secciones sin justificarlo.
* No borrar información sin autorización.
* No hacer commits ni pushes salvo que se pida.
* Mostrar los cambios propuestos cuando sean relevantes.
* Priorizar Markdown para conocimiento estructurado.
* Usar nombres de archivo claros; evitar `final`, `final2`, `nuevo`, `prueba`, `version-definitiva`.
* Documentar vacíos de conocimiento en lugar de completarlos con imaginación.

---

## Objetivo final

Construir un sistema empresarial escalable en el que la inteligencia artificial apoye de forma segura y gobernada los procesos de la empresa (áreas pendientes de confirmar; por ejemplo dirección, operaciones, tecnología, comercial, servicio al cliente, finanzas, marketing y formación), creciendo sin perder trazabilidad, seguridad ni control.
