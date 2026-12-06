---
id: DEC-0004
titulo: El agente de IA del PROJ-0002 usa modelos de OpenAI
estado: CONFIRMADO
fecha: 2026-12-05
ambito: Agente de atención inicial por WhatsApp (PROJ-0002)
dominio: tecnologia-seguridad
alto_impacto: true
revision_cruzada: pendiente
fuente: "Indicación de la dirección en sesión de trabajo, 2026-12-05"
---

# DEC-0004: El agente de IA del PROJ-0002 usa modelos de OpenAI

## Contexto
El agente necesita un proveedor de modelos de lenguaje (decisión D3 del [análisis de dependencias](../../10-projects/whatsapp-ia-triage-leads/ANALISIS-DEPENDENCIAS.md)). Las opciones eran OpenAI, Anthropic o ambos con respaldo. Los flujos de referencia revisados ya usaban OpenAI.

## Decisión
El agente usa **OpenAI** como proveedor de modelos. La credencial se crea en n8n según [`DEC-0002`](DEC-0002-secretos-como-credenciales-de-n8n.md).

## Alternativas consideradas
- Anthropic (Claude).
- Anthropic con OpenAI como respaldo.

## Consecuencias
- [POR VALIDAR] Modelo concreto. Se elige al diseñar el flujo y se registra en la especificación.
- Los mensajes de los leads, con datos personales como edad e ingresos, se envían a OpenAI. Por eso la decisión es de **alto impacto**: la revisión cruzada de privacidad está pendiente y queda pendiente revisar las condiciones de tratamiento de datos del proveedor.
- Transcribir audios y describir imágenes también se haría con OpenAI.

## Fuente / trazabilidad
Indicada por la dirección el 2026-12-05. Revisión cruzada de privacidad: pendiente.
