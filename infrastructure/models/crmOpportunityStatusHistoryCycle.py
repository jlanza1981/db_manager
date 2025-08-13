from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.crmOpportunities import Oportunidades
from infrastructure.models.users import Usuarios

class OpportunityStatusHistoryCycle(Modelo):
    opportunity = models.ForeignKey(Oportunidades, on_delete=models.PROTECT, related_name='ciclos')
    student = models.ForeignKey(Usuarios, on_delete=models.PROTECT, related_name='ciclos_oportunidad')
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = 'oportunidad_estatus_historial_ciclo'
        verbose_name = _('Ciclo de Estatu Historial de la Oportunidad')
        verbose_name_plural = _('Ciclos de Estatus Historial de Oportunidades')
