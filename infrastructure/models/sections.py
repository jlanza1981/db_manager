from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo

class Secciones(Modelo):

    nombre = models.CharField(
        max_length=100,
        null=False,
        blank=False,
        verbose_name=_('Nombre de Sección'))


    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'secciones'
        verbose_name = _('Sección')
        verbose_name_plural = _('Secciones')