from django.db import models
from django.utils.translation import gettext_lazy as _
from core.models import SoftDeletionModel

TIPOS = (
    ('W', _('Web Site')),
    ('E', _('Expomundo')),
    ('N', _('Noticia LC')),
)

class Newsletter(SoftDeletionModel):
    nombre = models.CharField(max_length=60, verbose_name=_('Nombre'))
    apellido = models.CharField(max_length=60, verbose_name=_('Apellido'))
    correo = models.CharField(max_length=60, verbose_name=_('Correo Electrónico'))
    tipo = models.CharField(max_length=1, choices=TIPOS)
    paises = models.ManyToManyField('geography.Countries')

    class Meta:
        db_table = 'suscripcion'
        managed = False
        verbose_name = _('Suscripcion')
        verbose_name_plural = _('Suscripciones')
