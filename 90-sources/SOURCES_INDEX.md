---
titulo: Índice de Fuentes — Anfora AI
estado: POR VALIDAR
ambito: 90-sources/
dominio: gobierno-del-conocimiento
fuente: "00-governance/standards/SOURCE_MANAGEMENT.md"
ultima_actualizacion: 2026-12-05
---

# Índice de Fuentes

Índice de metadatos, no de contenido. El archivo real se queda en su ubicación original. Reglas en [`SOURCE_MANAGEMENT.md`](../00-governance/standards/SOURCE_MANAGEMENT.md).

## Cómo agregar una fuente

1. Comprobar que no esté ya registrada.
2. Asignar el siguiente `SRC-XXXX`.
3. Agregar la fila. Si un dato no se conoce, escribir `por determinar`.
4. Si lo amerita, crear el archivo individual desde [`SOURCE_TEMPLATE.md`](SOURCE_TEMPLATE.md) en la subcarpeta de su estado.
5. Estado inicial: `POR VALIDAR`.

## Registro de fuentes

| ID | Nombre | Tipo | Dominio | País/Ámbito | Estado | Ubicación original | Ubicación en repositorio | Fecha de la fuente | Última validación | Responsable de validación | Observaciones |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `SRC-0001` | Ánfora — Identidad de marca, documento fundacional 2025 | documento | marca-y-comunicacion | Colombia (Medellín) | POR VALIDAR | Carpeta del equipo `METLIFE/ANFORA/anfora_branding_completo (1).html.pdf` | no aplica | 2025 (año declarado en el documento) | pendiente | por definir | PDF de 6 páginas exportado desde HTML. Base de todo `06-marketing/brand/`. |
| `SRC-0002` | Descripción del negocio, del proceso comercial y del perfil de cliente dada por el equipo | conversacion | comercial | Colombia | POR VALIDAR | Conversación con Claude Code del 2026-12-05 | no aplica | 2026-12-05 | pendiente | por definir | Fuente de `02-business/` y del contexto maestro. |
| `SRC-0003` | MetLife Colombia — páginas de producto: Protección UniversalFlex, UniversalFlex USD, Protección Ecosistema de Bienestar y Accidentes Personales | publicacion-externa | comercial | Colombia | POR VALIDAR | `https://www.metlife.com.co/seguros-personales/` (y subpáginas de cada producto) | no aplica | consultadas 2026-12-05 | pendiente | por definir | Contenido comercial público. Las condiciones que rigen son los clausulados publicados en cada página. |
| `SRC-0004` | MetLife Colombia — Conócenos, Nuestra historia y Misión, visión y valores | publicacion-externa | general | Colombia / global | POR VALIDAR | `https://www.metlife.com.co/nosotros/conocenos/` | no aplica | consultadas 2026-12-05 | pendiente | por definir | Algunas cifras de la página son antiguas (utilidades de 2017). |
| `SRC-0005` | Ley 2300 de 2023 — intimidad de los consumidores (horarios y periodicidad de contacto) | publicacion-externa | juridico | Colombia | POR VALIDAR | `https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=213990` | no aplica | 2023 | pendiente | por definir | Su aplicación a la prospección de Ánfora es una interpretación pendiente de validación jurídica. |
| `SRC-0006` | Prensa económica sobre MetLife Colombia (La República, Valora Analitik, Portafolio) | publicacion-externa | general | Colombia | POR VALIDAR | `https://www.larepublica.co/metlife` y artículos enlazados en los documentos | no aplica | varias, sin fecha confirmada | pendiente | por definir | Solo como contexto histórico; no sostiene datos vigentes. |
| `SRC-0007` | "PASO A PASO" — notas internas de prioridades y sesiones | documento | marca-y-comunicacion | Colombia | POR VALIDAR | Carpeta del equipo `METLIFE/ANFORA/PASO A PASO.docx` | no aplica | desconocida | pendiente | por definir | **Sensible: contiene la credencial de una cuenta de correo.** Solo se registra su existencia y el contenido no sensible; la credencial no se copia. |
| `SRC-0008` | "PERFIL SOCIODEMOGRÁFICO" — segmento objetivo | documento | comercial | Colombia | POR VALIDAR | Carpeta del equipo `METLIFE/ANFORA/PERFIL SOCIODEMOGRÁFICO.docx` | no aplica | desconocida | pendiente | por definir | Tres líneas: cargo, edad y género. |
| `SRC-0009` | "DASHBOARD" — captura de la aplicación ProspectaCRM | documento | tecnologia-seguridad | Colombia | POR VALIDAR | Carpeta del equipo `METLIFE/ANFORA/DASHBOARD.docx` | no aplica | desconocida | pendiente | por definir | Solo contiene una imagen del panel, sin datos de contactos. Base de `PROJ-0001`. |
| `SRC-0010` | Curso "Prospecta Mientras Duermes" — Sesión 1 (Ecosistema digital) y Sesión 2 (Contenido e identidad) | publicacion-externa | marca-y-comunicacion | general | POR VALIDAR | Carpeta del equipo `METLIFE/ANFORA/SESIONES/` | no aplica | desconocida | pendiente | por definir | Material de un curso de terceros ("material exclusivo del estudiante"). Solo se resume y se adapta; no se reproduce. |
| `SRC-0011` | Piezas gráficas: logotipo (con y sin fondo), portadas y 9 portadas de historias destacadas | multimedia | marca-y-comunicacion | Colombia | POR VALIDAR | Carpeta del equipo `METLIFE/ANFORA/imagenes/` | no aplica | desconocida | pendiente | por definir | Logo PNG de 4067×4037 px. Las destacadas revelan las 6 líneas de especialidad. |
