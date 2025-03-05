from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.crmReportsByGroup import AgruparXTabla
from infrastructure.models.crmTypeOfReports import TablaReportes


class TablaReportesAgruparXTabla(Modelo):
    agrupar = models.ForeignKey(AgruparXTabla, null=False, on_delete=models.PROTECT)
    tipo_reporte = models.ForeignKey(TablaReportes, null=False, on_delete=models.PROTECT)

    class Meta:
        db_table = 'tabla_reportes_agrupar_xtabla'
        verbose_name = _('Asociar reporte agrupar tipo de reporte')
        verbose_name_plural = _('Asociar reportes agrupar tipos de reportes')


