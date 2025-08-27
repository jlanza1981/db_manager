from django.utils.translation import gettext_lazy as _
#genero
GENDER_CHOICES = (
    ('', _('Seleccione')),
    ('m', _('Hombre')),
    ('f', _('Mujer')),
)
#estado civil
MARITAL_STATUS_CHOICES = (
    ('', _('Seleccione')),
    ('CASADO', _('CASADO')),
    ('CONCUBINATO', _('CONCUBINATO')),
    ('DIVORCIADO', _('DIVORCIADO')),
    ('SEPARADO', _('SEPARADO')),
    ('SOLTERO', _('SOLTERO')),
    ('VIUDO', _('VIUDO'))
)
SYSTEM_TYPES_CHOICES = (
    ('LC', _('CMS WEBSITE')),
    ('F', _('AFILIADOS')),
    ('CR', _('CRM')),
    ('WEB', _('WEBSITE')),
)

TYPE_CATEGORY_CHOICES = (
    ('', _('Seleccione')),
    ('A', _('Alojamientos')),
    ('C', _('Conferencias')),
    ('E', _('Educación')),
    ('D', _('Educación a Distancia')),
    ('O', _('Opinión')),
    ('R', _('Recreación')),
    ('S', _('Salud'))
)
MODALITY_TYPE_CHOICES = (
    ('I', _('Horas por Semana')),
    ('S', _('Por Semestre')),
    ('U', _('Año Escolar')),
    ('C', _('Campamento')),
    ('L', _('Clases en Línea')),
    ('O', _('Otros')),
)

ACCOMMODATION_STATUS_CHOICES = (
    ('P', _('Pendiente')),
    ('A', _('Aprobado')),
    ('R', _('Rechazado')),
    ('I', _('Inactivo')),
    ('C', _('Confirmado'))
)
ACADEMIC_LEVELS_CHOICES = (
    (_('SECUNDARIA'), _('Bachillerato / Preparatoria')),
    (_('UNIVERSITARIO'), _('Pregrado / Licenciatura')),
    (_('POSTGRADO'), _('Postgrado / Maestría'))
)
ENGLISH_LEVELS_CHOICES = (
    (_('C1-C2'), _('Avanzado')),
    (_('B1'), _('Intermedio')),
    (_('B2'), _('Intermedio / Avanzado')),
    (_('A1'), _('Principiante')),
    (_('A2'), _('Principiante / Intermedio')),
)