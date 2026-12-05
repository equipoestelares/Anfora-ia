---
titulo: Gobierno del Conocimiento — Anfora AI
estado: POR VALIDAR
version: "0.1"
ambito: Todo el contenido del repositorio
dominio: gobierno-del-conocimiento
fuente: "Plantilla inicial; pendiente de aprobación del administrador del repositorio"
ultima_actualizacion: 2026-12-05
---

# Gobierno del Conocimiento — Anfora AI

**Relación con `CLAUDE.md`:** este documento desarrolla los principios de `CLAUDE.md`. Si hay conflicto, prevalece `CLAUDE.md` y la diferencia se registra como contradicción (sección 6).

---

## 1. Propósito

Asegurar que el repositorio funcione como fuente versionada y confiable de conocimiento empresarial:

* cualquiera (persona o IA) puede distinguir qué información es confiable y cuál no;
* el conocimiento tiene origen identificable;
* la incorporación de información sigue reglas explícitas;
* el repositorio crece sin perder consistencia, seguridad ni control.

Este documento no define procesos de negocio ni políticas: define cómo se gobierna el conocimiento.

---

## 2. Fuente documental vs. conocimiento estructurado

* **Fuente documental:** material de origen (actas, exportaciones de sistemas, correos, documentos externos). Se registra en `90-sources/`. No es, por sí sola, conocimiento vigente.
* **Conocimiento estructurado:** síntesis redactada, clasificada y versionada. Vive en las carpetas temáticas y declara su estado y su fuente.

**Regla:** ninguna fuente se trata como conocimiento sin una síntesis explícita que declare su estado.

---

## 3. Estados del conocimiento

| Estado | Significado |
|---|---|
| **CONFIRMADO** | Validado y vigente. |
| **POR VALIDAR** | Existe, pero su vigencia o precisión requiere confirmación. |
| **PLANIFICADO** | Futuro; todavía no operativo. |
| **HISTÓRICO** | Existió; ya no se usa como estado vigente. |
| **RECOMENDACIÓN** | Propuesta todavía no aprobada. |

### 3.1 Cómo declarar el estado
En el campo `estado` del frontmatter. Si un documento mezcla estados, el frontmatter refleja el más restrictivo y cada afirmación distinta lleva su etiqueta en línea (por ejemplo `[PLANIFICADO]`).

### 3.2 Transiciones
* `PLANIFICADO` → `CONFIRMADO`: cuando entra en operación real.
* `POR VALIDAR` → `CONFIRMADO` o `HISTÓRICO`: según la validación.
* `RECOMENDACIÓN` → `CONFIRMADO` o `PLANIFICADO`: solo con aprobación explícita (sección 5).
* `CONFIRMADO` → `HISTÓRICO`: cuando deja de ser vigente. No se elimina, se reclasifica.

Ninguna transición es automática.

### 3.3 Frontmatter obligatorio

```yaml
---
titulo: <título>
estado: CONFIRMADO | POR VALIDAR | PLANIFICADO | HISTÓRICO | RECOMENDACIÓN
ambito: <país, área, sistema…>
dominio: <opcional — ver sección 5.1>
fuente: <SRC-XXXX, DEC-XXXX, sistema de origen, o "por determinar">
ultima_actualizacion: AAAA-MM-DD
version: <opcional>
---
```

Si no hay fuente clara, se escribe `"por determinar"`; no se omite el campo.

---

## 4. Criterios para marcar algo como CONFIRMADO

1. Tiene una fuente identificable.
2. Es coherente con el resto del repositorio (o la contradicción ya se resolvió).
3. No depende de suposiciones de quien redacta.
4. Cuenta con la autoridad de confirmación de la sección 5.
5. Su vigencia es reciente o está indicada. Una fecha reciente por sí sola no basta.

Si falla alguno, el estado es `POR VALIDAR`.

---

## 5. Autoridad para confirmar y aprobar

### 5.1 Confirmación
El **administrador del repositorio** puede marcar información como `CONFIRMADO`. Si pertenece a un dominio especializado, necesita además la validación del responsable de ese dominio.

Dominios de ejemplo ([POR VALIDAR] pendientes de ajustar a Anfora):

* jurídico;
* financiero / contable;
* comercial;
* operaciones;
* tecnología y seguridad;
* marca y comunicación.

No se inventan responsables por dominio. Mientras no estén definidos, la información de esos dominios queda `POR VALIDAR`.

### 5.2 Aprobación de recomendaciones
Una `RECOMENDACIÓN` nunca se convierte en regla por decisión de la IA. La aprueba el administrador y, si es de un dominio especializado, también su responsable.

---

## 6. Contradicciones

1. Registrar la contradicción en el documento afectado, citando ambas fuentes.
2. Mantener la información como `POR VALIDAR`.
3. Identificar las fuentes (ruta, fecha, origen).
4. Escalar al responsable humano del dominio.
5. No actualizar la fuente oficial hasta tener confirmación.

La fecha más reciente no decide por sí sola. Tampoco se asume que una regla de un país o entidad aplica a otro.

---

## 7. Trazabilidad

El campo `fuente` apunta a `90-sources/` (`SRC-XXXX`), a una decisión (`DEC-XXXX`), a un sistema de origen ("extraído de <sistema> el <fecha>") o a una validación humana (quién y cuándo, sin datos personales innecesarios). Sin fuente se puede redactar, pero no marcar `CONFIRMADO`.

---

## 8. Reglas para actualizar

1. Revisar el documento completo, no solo el fragmento.
2. Identificar qué otros documentos dependen de él.
3. Modificar solo lo necesario.
4. Si el cambio es relevante, registrar fecha, motivo y `DEC-XXXX` si aplica, y actualizar `ultima_actualizacion`.
5. No convertir recomendaciones en reglas sin aprobación.

---

## 9. Información sensible

El repositorio no contiene contraseñas, claves, tokens, credenciales, datos personales sensibles, documentos de identidad ni expedientes individuales.

* Si un documento menciona un sistema con credenciales, describe *dónde* viven, nunca su valor.
* Los expedientes permanecen en el repositorio documental operativo; aquí solo se documenta su estructura.
* Si se detecta información sensible ya presente, se reporta como incidencia y se decide su retirada con el administrador.

---

## 10. Contexto maestro

`01-company/master-context/` concentra la visión vigente de la empresa. Se actualiza solo con información `CONFIRMADO` de carácter estructural, con decisiones que cambian lo que afirma, o cuando algo pasa a `HISTÓRICO`. No recibe información sin validar ni detalles operativos que tienen su propia carpeta.

---

## 11. Qué no entra al repositorio

* Información inventada para completar un documento.
* Procesos, reglas, precios o responsables no documentados presentados como vigentes.
* Reglas de un país o entidad aplicadas a otro sin confirmación.
* Expedientes y archivos operativos.
* Opiniones presentadas como hechos.
* Contenido duplicado que ya tiene fuente única de verdad.

---

## 12. Revisión cruzada para decisiones de alto impacto

Requieren validación adicional las decisiones sobre: asuntos jurídicos, finanzas, seguridad, privacidad y datos personales, cambios críticos de infraestructura, compromisos contractuales y cambios que afecten directamente a clientes.

La IA puede analizar y señalar riesgos, pero no las aprueba.

---

## 13. Responsabilidades: humano vs. IA

**Humano:** confirmar información, aprobar recomendaciones, resolver contradicciones, ejecutar la revisión cruzada, autorizar borrados y decidir sobre información sensible.

**IA:** redactar y clasificar con los estados y el frontmatter, señalar vacíos, detectar contradicciones sin resolverlas, mantener trazabilidad, proponer mejoras como `RECOMENDACIÓN`, y no ejecutar cambios irreversibles (borrado, commit, push) sin autorización.

---

## 14. Revisión de este documento

Se revisa cuando cambian la arquitectura del repositorio, los roles, las reglas de gobierno o las capacidades de IA, o cuando una `DEC-XXXX` lo requiere. Git registra el historial.

---

## 15. Pendiente de validación humana

* Quién es el administrador del repositorio y su alcance.
* Responsables por dominio especializado.
* Quién ejecuta cada revisión cruzada.
