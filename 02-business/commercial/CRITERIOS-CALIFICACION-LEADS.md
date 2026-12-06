---
titulo: Criterios de calificación de leads (triage inicial)
estado: POR VALIDAR
ambito: Calificación de los leads que llegan por pauta antes de agendar una asesoría
dominio: comercial
fuente: "Indicación de la dirección, 2026-12-05: usar los mismos criterios del flujo de referencia revisado en 10-projects/whatsapp-ia-triage-leads/ANALISIS-FLUJOS-REFERENCIA.md"
ultima_actualizacion: 2026-12-05
---

# Criterios de calificación de leads

> **POR VALIDAR.** La dirección indicó usar los criterios del flujo de referencia, con un ingreso mínimo de 5 millones. Siguen POR VALIDAR porque el dominio comercial todavía no tiene responsable definido (`KNOWLEDGE_GOVERNANCE.md`, sección 5.1).

## 1. Datos que se piden

1. Nombre
2. Edad
3. Ingresos mensuales: menos de 5 millones, o 5 millones o más (COP)
4. Interés: qué lo motivó a pedir la asesoría
5. Ciudad o municipio de residencia

## 2. Reglas de calificación

**Ingreso mínimo: 5 millones de pesos mensuales** (indicado por la dirección el 2026-12-05).

| Ingresos mensuales | Resultado |
|---|---|
| Menos de 5 millones | **NO CUMPLE** |
| 5 millones o más | **CUMPLE** |

- Si **no cumple**, se cierra la conversación con amabilidad y se le explica que por ahora el servicio no se ajusta a su situación.
- Si **cumple**, se pasa a un asesor para la asesoría gratuita. El agendamiento automático es la fase 2.

**El interés no descarta** (dirección, 2026-12-05). Un lead que solo quiere invertir y tiene 5 millones o más **cumple**. El interés se registra para orientar al asesor. La regla del flujo de referencia que descartaba a quien quería "invertir dinero" queda como **HISTÓRICO**.

## 3. Historial del umbral

El flujo de referencia tenía dos umbrales que se contradecían: "3 a 7 millones, según el interés" y "preferiblemente más de 5 millones". La dirección resolvió la contradicción el 2026-12-05: **mínimo 5 millones**. Ambos umbrales anteriores quedan como **HISTÓRICO**.

## 4. Modalidad de la cita según la ubicación

| Ubicación | Modalidad |
|---|---|
| Área metropolitana de Medellín (Medellín, Envigado, Sabaneta, Itagüí, Bello) | Presencial, con prioridad a Medellín, o virtual |
| Municipios cercanos (por ejemplo Copacabana, Caldas, Barbosa, Santa Elena, La Ceja) | Preguntar si prefiere ir a Medellín o una reunión virtual |
| Otra ciudad | Virtual |

[POR VALIDAR] Que estas sedes y municipios apliquen a Anfora.

## 5. Pendiente de revisar con la dirección

- **Diferencia con el perfil de cliente** ([`perfil-de-cliente.md`](perfil-de-cliente.md), traído desde `main` el 2026-12-06). Ese documento define umbrales por producto (Protección UniversalFlex: más de 10 millones; Accidentes Personales: más de 5 millones) y un rango de edad de 30 a 50 años, con un segmento de 35 a 45. Laura hoy aplica solo el mínimo de 5 millones, sin filtro de edad. No es una contradicción directa, pero no se elige una regla por cuenta propia (`CLAUDE.md`, "Conflictos de información"). [POR VALIDAR] Si el triage debe considerar la edad y el producto.

- **Revisión cruzada de cumplimiento:** el flujo de referencia pedía no mencionar nunca la palabra "seguro". Antes de reutilizar ese enfoque hay que revisarlo (ver el [análisis](../../10-projects/whatsapp-ia-triage-leads/ANALISIS-FLUJOS-REFERENCIA.md), sección 6).
- **Aviso de tratamiento de datos:** se piden la edad y los ingresos. Hace falta el texto de autorización (pregunta P10 del PROJ-0002).
