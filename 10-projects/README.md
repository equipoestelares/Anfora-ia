---
titulo: Proyectos — Anfora AI
estado: POR VALIDAR
ambito: 10-projects/
dominio: tecnologia-seguridad
fuente: "Plantilla inicial"
ultima_actualizacion: 2026-12-05
---

# Proyectos

Espacio donde nacen y evolucionan los desarrollos concretos: agentes de IA, automatizaciones, integraciones y componentes reutilizables.

**No es un proyecto:** conocimiento de negocio (va en `01`–`03`), una decisión de gobierno (va en `00-governance/decisions/`) ni un workflow ya estable sin desarrollo activo (su ficha va en `04-technology/workflows/`).

## Convención

* `PROJ-XXXX`, secuencial, nunca se reutiliza.
* Cada proyecto en `10-projects/<slug-en-kebab-case>/`.
* Primer archivo obligatorio: `ANALISIS-DEPENDENCIAS.md`, desde [`PROJECT_TEMPLATE.md`](PROJECT_TEMPLATE.md). El resto de archivos se crean cuando hacen falta.

## Ciclo

```
Idea
 → comprobar que no exista ya
 → asignar PROJ-XXXX y crear la carpeta
 → ANALISIS-DEPENDENCIAS.md (obligatorio antes de diseñar)
 → diseño
 → desarrollo (en DEV/TEST, nunca directamente en PROD)
 → validación
 → activación, con autorización humana explícita
 → documentar el resultado (y llevar lo maduro a 04-technology/ o 09-ai/)
```

## Fases

| Fase | Significado |
|---|---|
| `EN ANÁLISIS` | Completando el análisis de dependencias |
| `EN DISEÑO` | Diseñando la solución |
| `EN DESARROLLO` | En construcción |
| `EN VALIDACIÓN` | En pruebas antes de activar |
| `OPERATIVO` | Activo |
| `PAUSADO` | Sin actividad, no descartado |
| `HISTÓRICO` | Descartado o reemplazado; la carpeta se conserva |

`estado` (vigencia de lo que se afirma) y `fase` (punto del ciclo) son campos independientes.

## No duplicar

Un proyecto referencia el conocimiento por ruta; no lo copia. Si descubre conocimiento de negocio nuevo, lo documenta en su carpeta temática, no dentro del proyecto.

## Cuándo escalar a DEC-XXXX

Cuando la decisión afecta a otros proyectos o a reglas generales, cae en un dominio de revisión cruzada o cambia un estándar vigente.

## Proyectos registrados

| ID | Proyecto | Fase | Estado | Carpeta |
|---|---|---|---|---|
| `PROJ-0001` | ProspectaCRM: CRM de prospección y agenda | EN DESARROLLO | POR VALIDAR | [`prospecta-crm/`](prospecta-crm/ANALISIS-DEPENDENCIAS.md) |
| `PROJ-0002` | WhatsApp con IA para triage de leads de pauta | EN DESARROLLO | PLANIFICADO | [`whatsapp-ia-triage-leads/`](whatsapp-ia-triage-leads/README.md) |

### Ideas candidatas (sin ID asignado)

- Presentaciones y resúmenes de propuesta estandarizados, generados con IA a partir de la consultoría (prioridad estratégica 3).
- Asistente de contenido con la voz de Ánfora para el calendario semanal.
