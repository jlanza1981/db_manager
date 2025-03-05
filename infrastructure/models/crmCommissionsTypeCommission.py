from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.crmCommission import Comisiones
from infrastructure.models.crmTypeCommission import TipoComision


class ComisionesTipoComision(Modelo):
    tipo_comision = models.ForeignKey(TipoComision, on_delete=models.CASCADE)
    comision = models.ForeignKey(Comisiones, on_delete=models.CASCADE)
    ganancia = models.DecimalField(max_digits=5, decimal_places=2)

    class Meta:
        db_table = 'comisiones_tipo_comision'
        verbose_name = _('Comision Tipo Comision')
        verbose_name_plural = _('Comisiones Tipo de Comisiones')