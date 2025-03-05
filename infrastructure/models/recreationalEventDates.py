from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.recreationalEventSchedule import HorasEvento

class FechasEvento(Modelo):
    fecha = models.DateField(blank=False, verbose_name=_('Fecha del evento'))
    fecha_fin = models.DateField(
        blank=True, null=True, verbose_name=_('Fecha final del evento'))
    horas = models.ManyToManyField(
        HorasEvento, verbose_name=_('Horas del evento'))


    class Meta:
        db_table = 'fechas_evento'
        verbose_name = _('fecha del evento')
        verbose_name_plural = _('fechas del evento')