from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo

class Filtros(Modelo):
    nombre = models.CharField(max_length=50, default='', blank=True, null=True)
    tipo = models.CharField(max_length=50, default='', blank=True, null=True)
    multiple = models.BooleanField(default=False)
    autocompletar = models.BooleanField(default=False)

    class Meta:
        db_table = 'filtros'
        verbose_name = _('Filtro')
        verbose_name_plural = _('Filtros')