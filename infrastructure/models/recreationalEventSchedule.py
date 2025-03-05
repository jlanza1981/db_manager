from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo

class HorasEvento(Modelo):
    hora_inicio = models.TimeField(
        blank=False, verbose_name=_('hora de inicio del evento'))
    hora_fin = models.TimeField(
        blank=False, verbose_name=_('hora de fin del evento'))

    class Meta:
        db_table = 'horas_evento'
        verbose_name = _('hora del evento')
        verbose_name_plural = _('horas del evento')