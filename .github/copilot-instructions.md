# GitHub Copilot Context

This is the default Copilot prompt for this project.

## Project Description

Este proyecto es una **librería Django** destinada exclusivamente para alojar modelos y repositorios. Su propósito principal es:

- **Centralizar la definición de modelos** de base de datos
- **Gestionar migraciones** a la base de datos LC (base de datos central)
- **Proveer repositorios** siguiendo arquitectura hexagonal
- **NO contiene vistas, formularios, ni lógica de presentación**

Este proyecto actúa como una capa de persistencia compartida que puede ser utilizada por otros proyectos Django.

## Guidelines

### Arquitectura y Estructura
- Seguir **arquitectura hexagonal** en todo el proyecto
- Organizar el código en capas: `domain/`, `application/`, `infrastructure/`
- Los modelos Django están en `infrastructure/` (adaptadores de persistencia)
- Los repositorios implementan interfaces del dominio

### Convenciones de Django y DRF
- Usar las convenciones estándar de **Django** y **Django REST Framework**
- Nombres de modelos en **inglés, singular** (ej: `Payment`, `Invoice`, `User`)
- Usar `related_name` descriptivos y en plural en ForeignKey/ManyToMany
- Preferir `verbose_name` y `verbose_name_plural` para nombres legibles

### Código Limpio y Nomenclatura
- Mantener **nomenclatura específica de Django** para uniformidad:
  - **Variables y funciones**: `snake_case` (ej: `payment_type`, `get_active_invoices()`)
  - **Clases**: `PascalCase` (ej: `PaymentMethod`, `InvoiceRepository`)
  - **Métodos internos**: prefijo con guion bajo `_method_name()`
  - **Constantes**: `UPPER_SNAKE_CASE` (ej: `MAX_AMOUNT`, `DEFAULT_STATUS`)
- Seguir principios SOLID
- Métodos y funciones pequeñas y con responsabilidad única
- Documentar clases y métodos complejos con docstrings

### Migraciones y Base de Datos
- **Solo en este proyecto se ejecutan migraciones** a la base de datos LC
- Usar migraciones de Django estándar (`makemigrations`, `migrate`)
- Nombrar migraciones descriptivamente cuando sea necesario
- Validar integridad referencial antes de aplicar migraciones

### Buenas Prácticas
- No crear vistas, templates, ni URLs en este proyecto
- Mantener los modelos desacoplados de lógica de negocio
- Usar modelos abstractos para compartir campos comunes
- Implementar `__str__()` en todos los modelos para representación legible
- Usar `Meta` class para definir ordering, indexes, y constraints
