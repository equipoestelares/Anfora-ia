---
titulo: Registro de Decisiones — Anfora AI
estado: POR VALIDAR
ambito: 00-governance/decisions/
dominio: gobierno-del-conocimiento
fuente: "KNOWLEDGE_GOVERNANCE.md, secciones 5 y 12"
ultima_actualizacion: 2026-12-05
---

# Registro de Decisiones

Registros cortos que capturan una decisión empresarial o de arquitectura, el contexto que la motivó y su resultado, para entender **por qué** el repositorio afirma algo sin reconstruir la conversación.

## Nomenclatura

`DEC-XXXX-titulo-en-kebab-case.md` — cuatro dígitos, secuencial, nunca se reutiliza. Ejemplo: `DEC-0001-estructura-inicial-del-repositorio.md`.

## Plantilla

```markdown
---
id: DEC-XXXX
titulo: <título de la decisión>
estado: RECOMENDACIÓN | CONFIRMADO | PLANIFICADO | HISTÓRICO
fecha: AAAA-MM-DD
ambito: <qué parte del repositorio o de la empresa afecta>
dominio: <opcional>
alto_impacto: true | false
revision_cruzada: pendiente | realizada | no-aplica
fuente: <de dónde surge>
---

# DEC-XXXX: [Título]

## Contexto
[Qué situación motivó la decisión. Qué se sabía y qué no.]

## Decisión
[Qué se decidió, en lenguaje claro.]

## Alternativas consideradas
[Opcional.]

## Consecuencias
[Qué cambia y qué documentos quedan afectados.]

## Fuente / trazabilidad
[Quién aprobó y cuándo.]
```

## Autoridad

* El administrador del repositorio aprueba decisiones generales (`RECOMENDACIÓN` → `CONFIRMADO`/`PLANIFICADO`).
* Las de dominios especializados necesitan además a su responsable.
* Las de alto impacto (jurídico, finanzas, seguridad, privacidad, infraestructura crítica, contratos, efecto directo en clientes) necesitan `revision_cruzada: realizada`. La IA no la marca por sí misma.

## Ciclo de vida

1. **Propuesta:** nace como `RECOMENDACIÓN`.
2. **Aprobación:** pasa a `CONFIRMADO` o `PLANIFICADO`, registrando quién y cuándo.
3. **Vigencia:** otros documentos la citan como `DEC-XXXX`.
4. **Reemplazo:** pasa a `HISTÓRICO` indicando qué decisión la reemplaza. No se borra.

## Qué no es esta carpeta

No es una lista de tareas, no sustituye la aprobación humana real y no guarda información sensible.
