# anfora-ai

Sistema central de conocimiento, arquitectura e inteligencia artificial de Anfora.

## Estructura

| Carpeta | Contenido |
|---|---|
| `CLAUDE.md` | Reglas para la IA que trabaja en este repositorio |
| `00-governance/` | Decisiones (`DEC-XXXX`) y estándares de gobierno |
| `01-company/` | Contexto maestro, organización, estrategia y glosario |
| `02-business/` | Servicios, procesos, operaciones y comercial |
| `03-countries/` | Una carpeta por país o sede |
| `04-technology/` | Arquitectura, infraestructura, integraciones, fichas de workflows (`WF-XXXX`) y una carpeta por herramienta |
| `05-finance/` | Finanzas |
| `06-marketing/` | Marca, captación y contenido |
| `07-people/` | Personas y organización interna |
| `08-training/` | Formación |
| `09-ai/` | Agentes, prompts, skills, MCP y evaluaciones |
| `10-projects/` | Proyectos (`PROJ-XXXX`), uno por carpeta |
| `90-sources/` | Registro de fuentes (`SRC-XXXX`): `validated/`, `pending-review/`, `historical/` |
| `99-archive/` | Lo que ya no está vigente |

## Reglas clave

- Cada documento empieza con frontmatter YAML con `estado`, `fuente` y `ultima_actualizacion`.
- Estados: CONFIRMADO, POR VALIDAR, PLANIFICADO, HISTÓRICO, RECOMENDACIÓN.
- Nada se borra: se reclasifica como HISTÓRICO.
- Los identificadores (`DEC-`, `SRC-`, `PROJ-`, `WF-`) son secuenciales y nunca se reutilizan.
- Sin secretos ni datos personales en el repositorio.

Detalle en [`00-governance/standards/KNOWLEDGE_GOVERNANCE.md`](00-governance/standards/KNOWLEDGE_GOVERNANCE.md).
