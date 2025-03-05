from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo


class TipoServicio(Modelo):

    nombre = models.CharField(
        max_length=100,
        null=False,
        blank=False,
        unique=True,
        verbose_name=_('Nombre de Sección'))


    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'tipo_servicio'
        verbose_name = _('Tipo de Servicio')
        verbose_name_plural = _('Tipos de Servicios')
