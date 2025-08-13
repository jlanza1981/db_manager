from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.crmOpportunities import Oportunidades
from infrastructure.models.users import Usuarios
from infrastructure.models.crmTypeFollows import TipoSeguimientos
from infrastructure.models.crmOpportunityStatusHistoryCycle import OpportunityStatusHistoryCycle


class OpportunityStatusHistory(Modelo):
    status_line = models.ForeignKey(OpportunityStatusHistoryCycle, blank=True, null=True, on_delete=models.PROTECT,  related_name='historial')
    opportunity = models.ForeignKey(Oportunidades, blank=True, null=True, related_name='historial_estatus', on_delete=models.PROTECT)
    student = models.ForeignKey(Usuarios, related_name='historial_estatus_estudiante', on_delete=models.PROTECT, default=None)
    previous_status = models.ForeignKey(TipoSeguimientos, blank=True, null=True, default=None, related_name='estatus_anterior', on_delete=models.SET_NULL)
    new_status = models.ForeignKey(TipoSeguimientos, related_name='estatus_nuevo', on_delete=models.PROTECT)
    changed_by = models.ForeignKey(Usuarios, on_delete=models.PROTECT, related_name='cambiado_por')

    class Meta:
        db_table = 'oportunidad_estatus_historial'
        verbose_name = _('Estatu Historial de la Oportunidad')
        verbose_name_plural = _('Estatus Historial de las Oportunidades')
