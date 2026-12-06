---
id: DEC-0003
titulo: WhatsApp se conecta a Chatwoot con la API oficial de Meta
estado: CONFIRMADO
fecha: 2026-12-05
ambito: Canal de WhatsApp del PROJ-0002 y futuros proyectos que usen WhatsApp
dominio: tecnologia-seguridad
alto_impacto: false
revision_cruzada: no-aplica
fuente: "Indicación de la dirección en sesión de trabajo, 2026-12-05"
---

# DEC-0003: WhatsApp se conecta a Chatwoot con la API oficial de Meta

## Contexto
El PROJ-0002 necesita un número de WhatsApp conectado a Chatwoot (decisión D2 del [análisis de dependencias](../../10-projects/whatsapp-ia-triage-leads/ANALISIS-DEPENDENCIAS.md)). Las opciones eran la API oficial de Meta (WhatsApp Cloud API) o un proveedor no oficial. Un proveedor no oficial es más rápido de montar, pero el número corre riesgo de bloqueo.

## Decisión
Usar la **API oficial de WhatsApp (Cloud API de Meta)** conectada directamente como buzón de Chatwoot.

## Alternativas consideradas
Proveedor no oficial (por ejemplo, conexiones basadas en WhatsApp Web). Se descartó por el riesgo de bloqueo del número.

## Consecuencias
- Hace falta una cuenta de Meta Business y un número que no esté registrado en la app de WhatsApp. [POR VALIDAR] Estado de verificación de la cuenta de Meta Business de Anfora.
- Fuera de la ventana de 24 horas desde el último mensaje del cliente, solo se pueden enviar plantillas aprobadas por Meta.
- La conversación tiene costo por mensaje según las tarifas de Meta. [POR VALIDAR] Quién asume ese costo.
- Si el canal entrega los datos del anuncio de origen, se pueden usar para saber de qué campaña viene el lead. [POR VALIDAR] Hay que verificar qué datos expone Chatwoot.

## Fuente / trazabilidad
Indicada por la dirección el 2026-12-05.
