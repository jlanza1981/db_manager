LC Mundo — Biblioteca de Acceso a Datos (DDD)

Resumen
- Este repositorio aloja una librería de acceso a la base de datos de la empresa LC Mundo, basada en la metodología Domain-Driven Design (DDD).
- Se usa Django 5.1.x como framework base, Django REST Framework como soporte de APIs, y PostgreSQL como base de datos.

Objetivo
- Proveer un conjunto consistente de entidades, repositorios y servicios de aplicación para interactuar con los datos de LC Mundo.
- Estandarizar el acceso a datos entre servicios y aplicaciones, respetando límites de contexto (bounded contexts).

Lineamientos DDD
- Subdominios y bounded contexts mapeados a apps Django (ej.: core, geography, institutions, etc.).
- Entidades y value objects dentro de cada app (ej.: archivos entities.py donde aplique).
- Repositorios como contratos explícitos por contexto; las implementaciones pueden vivir en la capa de infraestructura.
- Servicios de aplicación orquestan casos de uso; no exponen lógica de dominio.

Tecnologías y dependencias clave
- Django 5.1.x, django-guardian (permisos por objeto), django-cors-headers, django-extensions.
- Django REST Framework y authtoken.
- PostgreSQL (psycopg2) y python-decouple para configuración.

Configuración (resumen de settings)
- Variables por entorno vía python-decouple: DEBUG, ALLOWED_HOSTS, DATABASE_NAME, DATABASE_USER, DATABASE_PASSWORD, DATABASE_HOST, DATABASE_PORT.
- AUTH_USER_MODEL = core.User, guardian habilitado como backend de autenticación.
- apps de dominio registradas en INSTALLED_APPS (LC_APP).

Convenciones sugeridas
- Mantener separación de capas: dominio (entidades/VO), aplicación (servicios/DTOs), infraestructura (ORM/repositorios/serializadores).
- Contratos primero: definir interfaces de repositorio y servicios antes de implementaciones.
- Evitar lógica de negocio en vistas/serializadores; centralizar en servicios de aplicación y dominio.
- Tests por capa: unidad (dominio), integración (repositorios/ORM), contrato (servicios de aplicación).

Próximos pasos recomendados
- Documentar bounded contexts y relaciones entre apps (diagrama ligero).
- Definir contratos de repositorios por contexto y alinear nombres/ubicaciones.
- Añadir un .env.example con variables mínimas para desarrollo.
- Establecer una guía de tests y convenciones de carpetas por capa.

Notas
- Este README captura el contexto inicial solicitado: “librería de acceso a la base de datos de LC Mundo basada en DDD”.
- Ajustar y ampliar a medida que se concreten contratos y casos de uso.

Flujo de adopción de migraciones (librería DDD)
- Objetivo: centralizar en esta librería las migraciones de las apps de dominio; los demás sistemas las aplican pero no generan migraciones propias para estas apps.

Preparación
- Respaldo de base de datos antes de cualquier cambio.
- Asegurar que los demás sistemas usan las mismas versiones de Django y dependencias que la librería.
- Verificar que las apps de dominio referencian a las apps de esta librería en INSTALLED_APPS.

En la librería (este repo)
- Normalización: todas las apps cuentan con paquete migrations/ inicializado.
- Generar migraciones iniciales/actualizaciones:
  - Comando general: python manage.py makemigrations
  - O por app: python manage.py makemigrations geography core institutions courses profiles ...
- Versionar las migraciones generadas en este repositorio.

En los sistemas consumidores
- Primera adopción con tablas ya existentes: aplicar migraciones con fake-initial para alinear el estado sin recrear tablas.
  - Migrar todo: python manage.py migrate --fake-initial
  - O por app, siguiendo el orden sugerido más abajo: python manage.py migrate geography --fake-initial, etc.
- Si existen divergencias de esquema (campos que no coinciden):
  - Crear una migración de ajuste en la librería o regularizar el esquema en BD antes de aplicar.
  - Evitar generar migraciones locales en los consumidores para estas apps.

Orden sugerido de migraciones por dependencias
- Base y catálogos: geography, core, catalog, media
- Institucional y académica: institutions, courses
- Usuario y perfilamiento: profiles, profiling
- Relación con clientes y marketing: crm, marketing
- Financiero y pagos: finance, payments, quotations, payment_orders
- Servicios y vivienda: services, housing
- Operativa y registro: appointments, inscriptions, favorites
- Contenidos y eventos: blog, news, events, menu, website
- Empleo y carrera: jobs, careers
- Expos y reportes: company_world_exhibitions, reports
- Otros: commissions

Buenas prácticas
- Una sola fuente de verdad para migraciones: esta librería.
- En consumidores, no crear migraciones nuevas para estas apps.
- Usar --fake-initial solo en la primera adopción; luego aplicar migrate normal.
- Mantener pinned la versión de la librería en los consumidores y actualizarla de forma controlada.
