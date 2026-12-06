---
titulo: Plantilla de documento de la base de conocimiento
estado: RECOMENDACIÓN
ambito: 09-ai/knowledge-base/ — base de todo documento KB-XXXX
dominio: tecnologia-seguridad
fuente: "Diseño del RAG, 10-projects/whatsapp-ia-triage-leads/DISENO-RAG.md"
ultima_actualizacion: 2026-12-06
---

# Plantilla de documento KB

Copiar el bloque de abajo en un archivo nuevo dentro de la carpeta del tema, con un nombre en `kebab-case`, por ejemplo `preguntas-frecuentes/como-funciona-la-asesoria.md`.

````markdown
---
id: KB-XXXX
titulo: <título claro del asunto>
estado: POR VALIDAR            # Laura solo usa CONFIRMADO
audiencia: leads               # leads | clientes
etiquetas: [asesoria, proceso] # palabras clave del tema
vigencia: permanente           # permanente | hasta AAAA-MM-DD
responsable: <rol que mantiene este contenido>
fuente: <de dónde sale la información: SRC-XXXX, DEC-XXXX o validación de la dirección>
ultima_revision: AAAA-MM-DD
---

# <Título del asunto>

## <Pregunta o tema 1, como lo preguntaría un lead>
<Respuesta corta, 2 a 5 frases, que se entienda sin leer el resto del documento.
En el tono de Laura: claro, cercano, sin jerga y sin cifras no aprobadas.>

## <Pregunta o tema 2>
<Respuesta.>

## Qué no decir sobre este tema (opcional)
<Lo que Laura debe evitar aquí y qué responder en su lugar.>
````

## Buenas prácticas

- **Una idea por sección.** Si una respuesta pasa de unas 5 frases, conviene dividirla en dos secciones.
- **Escribir la pregunta como la haría un lead** ("¿La asesoría tiene costo?"), no como un título interno ("Política de costos").
- **No depender de otras secciones:** evitar "como dijimos arriba".
- **Fechas y cifras** solo si están aprobadas y con su vigencia.
