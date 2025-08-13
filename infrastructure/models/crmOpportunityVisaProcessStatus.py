from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.helpers.pathAndRename import path_and_rename
from infrastructure.models.baseModel import Modelo
from infrastructure.models.crmOpportunityStatusHistory import OpportunityStatusHistory


class OpportunityVisaProcessStatus(Modelo):
    def rename_archivo(self, filename):
        return path_and_rename("immigration_support", filename)

    oportunidad_estatus_historial = models.ForeignKey(OpportunityStatusHistory, related_name='visa_process', on_delete=models.PROTECT)
    requires_visa_process = models.BooleanField(default=False, verbose_name=_('¿Requiere Proceso de Visa?'))
    immigration_support = models.FileField(upload_to=rename_archivo, verbose_name=_('Adjuntar documento'), null=True, blank=True)

    class Meta:
        db_table = 'oportunidad_estatus_historial_proceso_visa'
        verbose_name = _('Proceso de visa Estatu Historial')
        verbose_name_plural = _('Proceso de visa Estatus Historial')