from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo

class Multimedia(Modelo):
    archivo = models.CharField(null=False, blank=False, max_length=50)
    nombre_archivo = models.CharField(null=False, blank=False, max_length=200)
    sm = models.CharField(null=False, blank=False, max_length=50)
    md = models.CharField(null=False, blank=False, max_length=50)
    lg = models.CharField(null=False, blank=False, max_length=50)
    tipo_archivo = models.CharField(null=False, blank=False, max_length=1)
    titulo = models.CharField(null=False, blank=False, max_length=500)
    texto_alternativo = models.CharField(
        null=False, blank=False, max_length=500)
    path = models.CharField(
        null=False,
        blank=False,
        max_length=100,
        verbose_name=_('Nombre directorio'))


    def __str__(self):
        return self.nombre_archivo


    class Meta:
        db_table = 'multimedia'
        verbose_name = _('Multimedia')
        verbose_name_plural = _('Multimedias')