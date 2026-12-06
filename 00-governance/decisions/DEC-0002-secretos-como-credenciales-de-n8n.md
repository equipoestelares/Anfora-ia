---
id: DEC-0002
titulo: Tokens, claves y secretos solo como credenciales de n8n
estado: CONFIRMADO
fecha: 2026-12-05
ambito: Todos los workflows de n8n y la documentación del repositorio
dominio: tecnologia-seguridad
alto_impacto: false
revision_cruzada: no-aplica
fuente: "Indicación de la dirección en sesión de trabajo, 2026-12-05"
---

# DEC-0002: Tokens, claves y secretos solo como credenciales de n8n

## Contexto
Al revisar flujos de referencia de atención por WhatsApp se encontró el token de la API de Chatwoot escrito dentro de un nodo "Edit Fields (Set)". Ese token queda visible para cualquiera que abra el flujo y viaja en cada JSON que se exporta. El análisis está en [`ANALISIS-FLUJOS-REFERENCIA.md`](../../10-projects/whatsapp-ia-triage-leads/ANALISIS-FLUJOS-REFERENCIA.md).

## Decisión
Todo token, API key, contraseña o secreto que use un workflow se crea como **credencial de n8n**. Nunca se escribe dentro de un nodo, de una expresión, de un nodo de configuración, de un sticky note ni de este repositorio.

## Consecuencias
- Los nodos HTTP usan autenticación por credencial. Para Chatwoot se usa una credencial que envía el header `api_access_token`.
- Un nodo de configuración puede llevar datos **no secretos** (por ejemplo una URL base o un ID de cuenta), nunca secretos.
- Los JSON exportados de n8n no llevan secretos. Aun así, no se suben a este repositorio sin revisarlos y sin quitar los datos fijados (*pinData*), porque pueden contener datos personales.
- Si un secreto llegó a estar dentro de un flujo, se rota (se genera uno nuevo) y se pasa a credencial.

## Fuente / trazabilidad
Indicada por la dirección el 2026-12-05.
