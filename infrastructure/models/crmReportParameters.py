from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.crmTypeOfReports import TablaReportes


class CamposTabla(Modelo):
    tabla = models.ForeignKey(TablaReportes, null=False, on_delete=models.CASCADE)
    nombre = models.CharField(max_length=50, default='', blank=True, null=True)

    class Meta:
        db_table = 'tablas_reportes_campos'
        verbose_name = _('Campo de la Tabla')
        verbose_name_plural = _('Campos de la Tabla')