from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo


class Probabilidad(Modelo):
    nombre = models.CharField(max_length=50, default='', blank=True, null=True)

    class Meta:
        db_table = 'probabilidad'
        verbose_name = _('Probabilidad de Asignacion')
        verbose_name_plural = _('Probabilidades de Asignacion')