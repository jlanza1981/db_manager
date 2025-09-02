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

