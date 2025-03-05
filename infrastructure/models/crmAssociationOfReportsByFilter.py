from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.crmReportingFilters import Filtros
from infrastructure.models.crmTypeOfReports import TablaReportes


class FiltrosAsociados(Modelo):
    filtro = models.ForeignKey(Filtros, null=False, on_delete=models.PROTECT)
    tipo_reporte = models.ForeignKey(TablaReportes, null=False, on_delete=models.PROTECT)

    class Meta:
        db_table = 'tabla_reportes_filtros'
        verbose_name = _('Filtro asociado al tipo de reporte')
        verbose_name_plural = _('Filtros asociados al tipo de reporte')


