from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo

class PlanillaInputs(Modelo):
    nombre = models.CharField(max_length=50, null=False, blank=False)
    tipo_dato = models.CharField(max_length=50, null=False, blank=False)

    class Meta:
        db_table = 'planilla_inputs'
        verbose_name = _('Input')
        verbose_name_plural = _('Inputs')