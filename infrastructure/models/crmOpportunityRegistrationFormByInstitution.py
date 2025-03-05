from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.crmOpportunities import Oportunidades
from infrastructure.models.crmRegistrationFormByInstitution import PlanillaInstitucion
from infrastructure.models.crmRegistrationFormInputs import PlanillaInputs


class PlanillaInstitucionOportunidad(Modelo):
    planilla = models.ForeignKey(PlanillaInstitucion, on_delete=models.CASCADE)
    oportunidad = models.ForeignKey(Oportunidades, on_delete=models.PROTECT)
    value = models.ManyToManyField(PlanillaInputs,through='Values', through_fields=('planilla', 'input'))
    archivo_pdf = models.FileField(max_length=200, default='', verbose_name=_('PDF'))
    created_at = models.DateField(auto_now_add=True, editable=False, verbose_name=_('Fecha de Creación'))
    updated_at = models.DateTimeField(auto_now=True, editable=False, verbose_name=_('Fecha de Actualización'))

    class Meta:
        db_table = 'planilla_institucion_oportunidad'
        verbose_name = _('Planilla de Inscripcion por Oportunidad')
        verbose_name_plural = _('Planillas de inscripcion por Oportunidad')