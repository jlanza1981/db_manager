from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.scheduleOfInstitution import InstitucionHorario


class InstitucionHorarioDetalle(Modelo):
    horario = models.ForeignKey(InstitucionHorario, on_delete=models.CASCADE)
    dia = models.IntegerField(
        blank=False, null=False, default=0, verbose_name=_('Dia de la semana'))

    class Meta:
        db_table = 'horario_detalle'
        verbose_name = _('Detalle Horario')
        verbose_name_plural = _('Detalles Horarios')
        get_latest_by = 'id'