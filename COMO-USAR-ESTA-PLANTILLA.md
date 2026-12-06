# Cómo terminar de configurar el repositorio

La estructura de la plantilla ya está aplicada a Anfora. Faltan los datos que solo puede aportar el equipo.

## Pendiente

1. Completar en `CLAUDE.md` los puntos marcados `[POR VALIDAR]`: alcance empresarial, países o sedes, repositorio documental operativo y herramientas.
2. Ajustar los dominios especializados en `KNOWLEDGE_GOVERNANCE.md` (sección 5.1) y nombrar al administrador del repositorio.
3. ~~Renombrar `03-countries/pais-ejemplo/`~~ Hecho: ahora es `03-countries/colombia/`. Falta su contenido (regulación y particularidades locales).
4. Añadir en `04-technology/` una carpeta por herramienta (CRM, automatización, mensajería…).
5. Aprobar `DEC-0001` (adopción de esta estructura) y pasarla a `CONFIRMADO`.
6. Borrar este archivo cuando ya no haga falta.

## Por dónde empezar a llenar

1. `01-company/master-context/CONTEXTO_MAESTRO_EMPRESA.md`.
2. `02-business/services/`: qué vende Anfora.
3. `90-sources/SOURCES_INDEX.md`: registrar los documentos que se usen como base.
4. El primer proyecto en `10-projects/`, con su `ANALISIS-DEPENDENCIAS.md`.

Las carpetas vacías llevan `.gitkeep` para que git las conserve; se puede borrar cuando la carpeta tenga contenido.
