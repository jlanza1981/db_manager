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
    ('LC', _('LC ADMINISTRADOR')),
    ('F', _('AFILIADO')),
    ('CR', _('CRM')),
    ('web', _('WEBSITE')),
)