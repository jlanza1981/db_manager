from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.crmOpportunityRegistrationFormByInstitution import PlanillaInstitucionOportunidad
from infrastructure.models.crmRegistrationFormInputs import PlanillaInputs


class Values(Modelo):
    planilla = models.ForeignKey(PlanillaInstitucionOportunidad, related_name='values', on_delete=models.CASCADE)
    input = models.ForeignKey(PlanillaInputs, related_name='values', on_delete=models.CASCADE)
    value = models.CharField(max_length=250, blank=True, null=True)

    class Meta:
        db_table = 'planilla_institucion_oportunidad_value'
        verbose_name = _('Value Planilla de Inscripcion por Oportunidad')
        verbose_name_plural = _('Value Planillas de inscripcion por Oportunidad')