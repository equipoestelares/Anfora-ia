---
titulo: Plantilla de Proyecto — Análisis de Dependencias de Conocimiento
estado: POR VALIDAR
ambito: 10-projects/ — primer archivo obligatorio de todo proyecto
dominio: tecnologia-seguridad
fuente: "Plantilla inicial"
ultima_actualizacion: 2026-12-05
---

# Plantilla de Proyecto — Análisis de Dependencias

Base de `10-projects/<slug>/ANALISIS-DEPENDENCIAS.md`. Se usa de forma proporcional: un proyecto pequeño responde cada sección en una o dos frases. El objetivo es pensar cada dimensión antes de diseñar, no generar burocracia.

---

```markdown
---
id: PROJ-XXXX
titulo: <nombre del proyecto>
estado: RECOMENDACIÓN | POR VALIDAR | PLANIFICADO | CONFIRMADO | HISTÓRICO
fase: EN ANÁLISIS | EN DISEÑO | EN DESARROLLO | EN VALIDACIÓN | OPERATIVO | PAUSADO | HISTÓRICO
dominio: <dominio>
ambito: <qué resuelve, en una frase>
fuente: "Análisis de dependencias de conocimiento"
fecha_inicio: AAAA-MM-DD
ultima_actualizacion: AAAA-MM-DD
---

# PROJ-XXXX: [Nombre]

## 0. Resumen
[Qué es y qué problema resuelve, en 2-3 líneas.]

## 1. Qué necesita saber este proyecto
[Conocimiento de negocio y técnico necesario.]

## 2. Qué conocimiento ya existe en el repositorio
[Rutas concretas. Se referencian, no se copian.]

## 3. Qué está CONFIRMADO
[Lo que puede darse por cierto para el diseño.]

## 4. Qué está POR VALIDAR
[Lo que existe pero no es definitivo, y qué hace falta para confirmarlo.]

## 5. Qué conocimiento falta
[Vacíos reales. No se completan con imaginación.]

## 6. Qué decisiones humanas requiere
[Qué necesita aprobación antes de avanzar.]

## 7. Qué sistemas e integraciones necesita
[Y si cada uno ya existe en el entorno que corresponde.]

## 8. Qué entorno necesita
[Ninguno todavía / DEV-TEST / PROD.]

## 9. Riesgos
[Técnicos, de datos sensibles, operativos o de alcance. Señalar los que caen en revisión cruzada.]

## Escalamiento a DEC-XXXX
[¿Alguna decisión debe registrarse como DEC-XXXX? Sí/No, y cuál.]
```
