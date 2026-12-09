---
id: PROJ-0002
titulo: Guía de configuración previa a la construcción
estado: RECOMENDACIÓN
fase: EN DISEÑO
dominio: tecnologia-seguridad
ambito: Pasos que hace el equipo en Chatwoot, EspoCRM, la VPS y n8n antes de construir los workflows del PROJ-0002
fuente: "Guía de Claude Code, 2026-12-05, según ESPECIFICACION-FLUJO-ATENCION.md v0.2"
ultima_actualizacion: 2026-12-05
---

# Guía de configuración previa a la construcción

> **Regla de oro ([`DEC-0002`](../../00-governance/decisions/DEC-0002-secretos-como-credenciales-de-n8n.md)):** tokens, API keys y contraseñas **no se envían por chat ni se escriben en este repositorio**. Se pegan directamente en las credenciales de n8n o en el archivo `.env` del servidor. A Claude solo se le entregan los datos **no secretos** de la tabla de la sección 5.
>
> Los pasos de EspoCRM, Chatwoot y la VPS cambian sistemas productivos. Los hace el equipo, con su propia autorización.

## 1. Chatwoot

### 1.1 Datos que hay que consultar (no secretos)

| Dato | Dónde se ve |
|---|---|
| URL base | La dirección con la que abres Chatwoot en el navegador, sin nada después del dominio |
| `cuenta_id` | En la URL al entrar: `/app/accounts/<cuenta_id>/...` |
| `bandeja_id` | **Configuración → Bandejas de entrada** → abrir la bandeja de WhatsApp → en la URL: `/settings/inboxes/<bandeja_id>` |
| `equipo_asesores_id` | **Configuración → Equipos** → abrir el equipo de asesores → en la URL: `/settings/teams/<equipo_id>/...` (paso 1.2) |
| Versión de Chatwoot | Consola de super administrador (`/super_admin`) o la etiqueta de la imagen Docker en la VPS |

### 1.2 Lo que hay que crear o ajustar

1. **Equipo de asesores.** En **Configuración → Equipos**, crear "Asesores" (si no existe) y agregar a quienes recibirán los leads. Agregar el equipo a la bandeja de WhatsApp.
2. **Etiqueta `humano`.** En **Configuración → Etiquetas**, crear `humano`. Cuando la conversación la tiene, la IA no responde.
3. **Usuario técnico para n8n.**
   - Crear un usuario agente, por ejemplo "Asistente IA", con acceso a la bandeja de WhatsApp.
   - Entrar con ese usuario a **Perfil → Configuración del perfil → Token de acceso** y copiar el token.
   - Ese token se pega **solo** en la credencial de n8n `Chatwoot API Anfora` (sección 4).
   - Usar un usuario propio y no el de una persona sirve para dos cosas: que los mensajes de la IA se distingan, y que el token se pueda revocar sin afectar a nadie.
4. **Webhook de la cuenta hacia n8n.** Se hace **después** de publicar W1, porque necesita la URL del webhook de n8n. Por decisión de la dirección (2026-12-06) se usa el webhook de la cuenta y no el Agent Bot, porque se dispara con cada mensaje, sin importar el estado de la conversación:
   - En **Configuración → Integraciones → Webhooks → Agregar**, poner la URL de producción de W1 y marcar el evento **Mensaje creado** (*Message created*).
   - Si antes se conectó un Agent Bot a la bandeja, desconectarlo, para que no queden conversaciones en espera del bot.

> **Atención:** desde que se conecta el webhook, Laura responde **todos** los mensajes de la bandeja, salvo en las conversaciones con la etiqueta `humano`. Antes de conectarlo, hay que poner la etiqueta `humano` a las conversaciones que ya atiende el equipo, y probar con números internos (decisión D6).

## 2. EspoCRM

### 2.1 Datos que hay que consultar (no secretos)

| Dato | Dónde se ve |
|---|---|
| Versión | **Administración**: la versión aparece en la página principal del panel |
| Nombres de API de los campos personalizados | **Administración → Entity Manager → Lead → Campos**, después de crearlos (paso 2.2). EspoCRM suele anteponer una `c` al nombre en la API, por ejemplo `cEdad` |
| Valores de `source` y `status` | **Administración → Entity Manager → Lead → Campos → Origen / Estado** |

### 2.2 Lo que hay que crear

1. **Rol con permisos mínimos.** En **Administración → Roles**, crear "API n8n leads":
   - Lead: crear **sí**, leer **todos**, editar **todos**, eliminar **no**.
   - Las demás entidades: **sin acceso**.
2. **Usuario API.** En **Administración → Usuarios API**, crear "n8n Anfora" con autenticación **API Key** y el rol anterior. Al guardar aparece la API Key, que se pega **solo** en la credencial de n8n `CRM Anfora` (sección 4).
3. **Campos personalizados del Lead.** En **Administración → Entity Manager → Lead → Campos → Agregar campo**:

| Campo | Tipo | Opciones |
|---|---|---|
| Edad | Entero | — |
| Rango de ingresos | Enum | `Menos de 5 millones`, `5 millones o más` |
| Interés | Texto | — |
| Resultado del triage | Enum | `CUMPLE`, `NO_CUMPLE` |
| Modalidad | Enum | `Presencial`, `Virtual` |
| Conversación Chatwoot | URL | — |

   La ciudad usa el campo estándar de dirección del lead (ciudad), así que no hace falta crear uno nuevo.
4. **Origen del lead.** En el campo estándar `source` (Origen), agregar la opción `WhatsApp pauta`.
5. **Estado del lead** (RECOMENDACIÓN, para confirmar): CUMPLE → `New` (para que el asesor lo tome), NO_CUMPLE → `Recycled`.

## 3. Postgres con pgvector en la VPS

[`DEC-0005`](../../00-governance/decisions/DEC-0005-postgres-pgvector-para-el-agente.md). Este Postgres es **solo para los agentes de n8n**. No se mezcla con el de Chatwoot ni con el de EspoCRM.

### 3.1 Antes de instalar

- **n8n corre en la misma VPS** ([`DEC-0006`](../../00-governance/decisions/DEC-0006-servicios-en-la-misma-vps.md)): se conecta por la red interna de Docker y el puerto de Postgres **no** se expone a internet.
- Para saber la red Docker de n8n: `docker ps --format '{{.Names}}' | grep -i n8n` y luego `docker inspect <contenedor-n8n> --format '{{json .NetworkSettings.Networks}}'`. El nombre que aparezca es el que va en `red_n8n` del compose.
- Revisar la memoria libre de la VPS (`free -h`). Postgres para este uso necesita poco, pero la VPS ya tiene Chatwoot y EspoCRM.

### 3.2 Instalación con Easypanel (método elegido, 2026-12-05)

La VPS se administra con **Easypanel**.

1. En el proyecto de Easypanel donde está n8n: **+ Service → Postgres**.
2. Llenar los campos:
   - Nombre del servicio: `postgres-agentes`
   - Base de datos: `agentes`
   - Usuario: `n8n_agentes`
   - Contraseña: la que genera Easypanel
3. **Imagen:** cambiarla por `pgvector/pgvector:0.8.7-pg18`. Si el formulario no deja cambiarla al crear el servicio, se cambia después en su configuración y se vuelve a desplegar.
4. **No** configurar un puerto externo: el servicio no debe quedar expuesto a internet.
5. Desplegar. En la pestaña de credenciales del servicio aparecen el **host interno** y la contraseña.
6. En la consola del servicio, activar pgvector:
   `psql -U n8n_agentes -d agentes -c "CREATE EXTENSION IF NOT EXISTS vector;"`
7. Activar los respaldos del servicio en Easypanel, hacia un destino fuera de la VPS.

### 3.3 Alternativa: servicio Docker manual (ejemplo sin secretos)

Archivo `docker-compose.yml` en una carpeta propia del servidor, por ejemplo `/opt/postgres-agentes/`:

```yaml
services:
  postgres-agentes:
    image: pgvector/pgvector:0.8.7-pg18
    container_name: postgres-agentes
    restart: unless-stopped
    environment:
      POSTGRES_DB: agentes
      POSTGRES_USER: n8n_agentes
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
    volumes:
      - ./data:/var/lib/postgresql/data
    networks:
      - red_n8n
    # Sin "ports": no se expone a internet. Solo si n8n está en otro servidor
    # se publica el puerto, limitado por firewall a la IP de ese servidor.

networks:
  red_n8n:
    external: true   # La red Docker donde corre n8n. [POR VALIDAR] su nombre real
```

- La contraseña va en un archivo `.env` junto al compose (`POSTGRES_PASSWORD=...`), con permisos `600`. Ese archivo nunca se sube a git.
- Arrancar con `docker compose up -d`.

### 3.4 Activar pgvector (si se usó la alternativa manual)

Una sola vez, dentro de la base `agentes`:

```sql
CREATE EXTENSION IF NOT EXISTS vector;
```

Las tablas del agente (memoria, buffer de mensajes y vectores) **no** se crean ahora. La tabla de memoria la crea n8n automáticamente; las otras se crean al construir, con la orden de la dirección.

### 3.5 Respaldos

Copia diaria con `pg_dump`, por ejemplo con un cron que guarde el archivo fuera del contenedor, y retención de 7 a 14 días. [POR VALIDAR] Destino de las copias: disco de la VPS, almacenamiento externo o respaldo de Hostinger.

## 4. Credenciales en n8n

En n8n: **Credenciales → Crear**. Los nombres exactos importan porque los workflows los usarán.

| Nombre | Tipo de credencial | Qué se pega |
|---|---|---|
| `OpenAI Anfora` | OpenAI | API Key de OpenAI ([`DEC-0004`](../../00-governance/decisions/DEC-0004-modelo-ia-openai.md)) |
| `Chatwoot API Anfora` | Header Auth | Nombre: `api_access_token`. Valor: el token del usuario técnico (paso 1.2.3) |
| `CRM Anfora` | Header Auth | Nombre: `X-Api-Key`. Valor: la API Key del usuario API de EspoCRM (paso 2.2.2) |
| `Postgres Anfora` | Postgres | Host (el nombre del contenedor `postgres-agentes` si n8n está en la misma red), base `agentes`, usuario `n8n_agentes`, la contraseña y el puerto `5432` |
| `Telegram Laura Anfora` | Telegram | El token del bot de alertas (sección 4.1) |

Después de crear cada credencial, usar el botón de prueba de conexión cuando exista.

### 4.1 Bot de Telegram para las alertas de error

1. En Telegram, abrir **@BotFather** → `/newbot` → darle un nombre (por ejemplo "Alertas Anfora") y un usuario terminado en `bot`. BotFather entrega un **token**.
2. Pegar el token **solo** en la credencial de n8n `Telegram Laura Anfora` (tipo Telegram).
3. Crear un grupo de Telegram para las alertas (por ejemplo "Alertas Anfora"), agregar el bot y escribir cualquier mensaje en el grupo.
4. Obtener el **`chat_id`** del grupo: abrir en el navegador `https://api.telegram.org/bot<TOKEN>/getUpdates`, cambiando `<TOKEN>` por el token, y buscar `"chat":{"id":-100...`. Ese número, negativo en los grupos, es el `chat_id`. No es secreto y se le puede pasar a Claude; el token **no**.

## 5. Qué entregarle a Claude

Solo datos **no secretos**, por chat. Las URLs y los IDs se usan en el nodo de configuración de n8n y **no** se escriben en este repositorio, porque es público.

| Dato | Ejemplo de formato |
|---|---|
| ¿n8n corre en la misma VPS? | Sí / No |
| Nombre de la red Docker de n8n (si es la misma VPS) | `n8n_default` |
| URL base de Chatwoot | `https://...` |
| `cuenta_id`, `bandeja_id`, `equipo_asesores_id` | Números |
| Versión de Chatwoot y de EspoCRM | `4.x`, `9.x` |
| Nombres de API de los campos personalizados de EspoCRM | `cEdad`, `cRangoIngresos`, ... |
| Confirmación de que ya existen las 4 credenciales de la sección 4 | Sí / No |
| `chat_id` del grupo de alertas de Telegram (sección 4.1) | `-100...` |
| ~~Nombre del asistente y nombre comercial~~ | Resuelto: Laura, de Anfora Arquitectura Financiera |

Con eso se completa la especificación y, con la orden de la dirección, se construye en DEV.
