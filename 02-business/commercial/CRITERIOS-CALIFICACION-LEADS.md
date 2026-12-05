---
titulo: Criterios de calificación de leads (triage inicial)
estado: POR VALIDAR
ambito: Calificación de los leads que llegan por pauta antes de agendar una asesoría
dominio: comercial
fuente: "Indicación de la dirección, 2026-12-05: usar los mismos criterios del flujo de referencia revisado en 10-projects/whatsapp-ia-triage-leads/ANALISIS-FLUJOS-REFERENCIA.md"
ultima_actualizacion: 2026-12-05
---

# Criterios de calificación de leads

> **POR VALIDAR.** La dirección indicó usar los mismos criterios del flujo de referencia. Siguen POR VALIDAR porque el dominio comercial todavía no tiene responsable definido (`KNOWLEDGE_GOVERNANCE.md`, sección 5.1) y porque hay una contradicción abierta en el umbral de ingresos (sección 3).

## 1. Datos que se piden

1. Nombre
2. Edad
3. Rango de ingresos mensuales: menos de 3 millones, entre 3 y 7 millones, o más de 7 millones (COP)
4. Interés: qué lo motivó a pedir la asesoría
5. Ciudad o municipio de residencia

## 2. Reglas de calificación

| Rango de ingresos | Regla | Resultado |
|---|---|---|
| Menos de 3 millones | — | **NO CUMPLE** |
| Entre 3 y 7 millones | Si su interés principal es "invertir dinero" o algo similar | **NO CUMPLE** |
| Entre 3 y 7 millones | Cualquier otro interés | **CUMPLE** |
| Más de 7 millones | — | **CUMPLE** |

- Si **no cumple**, se cierra la conversación con amabilidad y se le explica que por ahora el servicio no se ajusta a su situación.
- Si **cumple**, se pasa al agendamiento de la asesoría gratuita.

## 3. Contradicción abierta

El flujo de referencia trae dos umbrales distintos:

- Las reglas de la sección 2 (3 a 7 millones, según el interés).
- En otra parte del mismo prompt: "preferiblemente ingresos superiores a 5 millones".

No se elige uno de forma arbitraria (`CLAUDE.md`, "Conflictos de información"). [POR VALIDAR] La dirección debe indicar cuál umbral vale.

## 4. Modalidad de la cita según la ubicación

| Ubicación | Modalidad |
|---|---|
| Área metropolitana de Medellín (Medellín, Envigado, Sabaneta, Itagüí, Bello) | Presencial, con prioridad a Medellín, o virtual |
| Municipios cercanos (por ejemplo Copacabana, Caldas, Barbosa, Santa Elena, La Ceja) | Preguntar si prefiere ir a Medellín o una reunión virtual |
| Otra ciudad | Virtual |

[POR VALIDAR] Que estas sedes y municipios apliquen a Anfora.

## 5. Pendiente de revisar con la dirección

- **Revisión cruzada de cumplimiento:** el flujo de referencia pedía no mencionar nunca la palabra "seguro". Antes de reutilizar ese enfoque hay que revisarlo (ver el [análisis](../../10-projects/whatsapp-ia-triage-leads/ANALISIS-FLUJOS-REFERENCIA.md), sección 6).
- **Aviso de tratamiento de datos:** se piden la edad y los ingresos. Hace falta el texto de autorización (pregunta P10 del PROJ-0001).
