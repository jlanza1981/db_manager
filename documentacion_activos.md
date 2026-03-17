# Documentación de Activos del Proyecto

## 1. Sitio Web / Aplicaciones (Frontend / Backend / CRM)

| Activo | Tipo | Ubicación | Responsable | Accesos (usuarios + roles) | Versión / Estado | Observaciones |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `lc` | Web / CRM | DigitalOcean | Johanna Lanza | jlanza2015 (todos los roles) | v 1.1 | Proyecto principal Django con frontend y backend. |
| `api` | Backend | DigitalOcean | Johanna Lanza | jlanza2015 (todos los roles) | v 1.1 | API basada en Django Ninja. |
| `db_manager` | Librería Django | PyPI | Johanna Lanza | jlanza2015 (todos los roles) | v 1.1 | Librería para modelos y repositorios. |

## 2. API

| Activo | Función | Ubicación | Responsable | Endpoints / Funcionalidad | Accesos / Tokens | Observaciones |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `api` | Provee endpoints para la lógica de negocio. | `api` project | Johanna Lanza | **PENDIENTE (revisar `api/api/urls.py`)** | JWT / API Keys | Depende de `db_manager`. |

## 3. Base de Datos

| Base de datos | Tipo | Ubicación | Responsable | Usuarios / Roles | Estructura | Backup / Procedimientos | Observaciones |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `lc` | PostgreSQL | DigitalOcean | Johanna Lanza | **PENDIENTE** | Gestionada por `db_manager` | **PENDIENTE** | Base de datos central para `lc` y `api`. |

## 4. Contenido Digital / Multimedia

| Activo | Tipo | Ubicación | Responsable | Accesos | Backup / Procedimiento | Observaciones |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Media files | Imágenes, Documentos | Digital Ocean | Daniel Segovia | todos | **PENDIENTE** | Configurado en el proyecto `lc`. |

## 5. Dominio y DNS

| Dominio | Registrador | Titularidad | Acceso a cuenta | Configuración DNS | Observaciones |
| :--- | :--- | :--- | :--- | :--- | :--- |
| https://www.lcmundo.com/ | GoDaddy | **PENDIENTE** | **PENDIENTE** | **PENDIENTE** | Los dominios se pueden inferir de `ALLOWED_HOSTS` en los `settings.py`. |

## 6. Repositorios de Código Fuente

| Repositorio | Tipo | Plataforma | Propietario | Accesos | Branch principal / Releases | Observaciones |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `itlcmundo` | Backend: Python, Django (Arquitectura Hexagonal)<br>Frontend: Angular, Ionic | GitHub | LC Mundo | **PENDIENTE** | `main` / `develop` | Monorepo conteniendo `api`, `db_manager`, `lc` y `crm`. |
