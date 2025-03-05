from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.crmReportingFilters import Filtros
from infrastructure.models.crmReportsByGroup import AgruparXTabla

ESTADOS = (
    ('reporte', _('Reporte')),
    ('grafico', _('Grafico')),
    ('todos', _('Todos'))
)

class TablaReportes(Modelo):
    nombre = models.CharField(max_length=50, default='', blank=True, null=True)
    tabla = models.CharField(max_length=50, default='', blank=True, null=True)
    codigo_reporte = models.CharField(max_length=100, default='', blank=True, null=True)
    formato_reporte = models.CharField(max_length=50, choices=ESTADOS, default='', blank=True, null=True)
    agrupar = models.ManyToManyField(AgruparXTabla, through='TablaReportesAgruparXTabla', verbose_name=_('Agrupar'))
    filtros = models.ManyToManyField(Filtros, through='FiltrosAsociados', verbose_name=_('Filtros'))


    class Meta:
        db_table = 'tablas_reportes'
        verbose_name = _('Tabla de Reporte')
        verbose_name_plural = _('Tablas de Reportes')

