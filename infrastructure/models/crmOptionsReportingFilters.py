from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.crmReportingFilters import Filtros


class OpcionFiltros(Modelo):
    filtro = models.ForeignKey(Filtros, null=True, on_delete=models.CASCADE)
    nombre = models.CharField(max_length=50, default='', blank=True, null=True)
    tipo = models.CharField(max_length=50, default='', blank=True, null=True)
    multiple = models.BooleanField(default=False)
    autocompletar = models.BooleanField(default=False)

    class Meta:
        db_table = 'filtros_opciones'
        verbose_name = _('Opcion de Filtro')
        verbose_name_plural = _('Opciones de Filtros')