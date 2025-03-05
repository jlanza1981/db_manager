from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo


class AgruparXTabla(Modelo):
    nombre = models.CharField(max_length=50, default='', blank=True, null=True)
    tipo = models.CharField(max_length=50, default='', blank=True, null=True)

    class Meta:
        db_table = 'tabla_definicion_agrupar'
        verbose_name = _('Agrupar reporte en la Tabla')
        verbose_name_plural = _('Agrupar reportes en la Tabla')