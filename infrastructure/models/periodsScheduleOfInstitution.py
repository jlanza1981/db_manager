from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.detailScheduleOfInstitution import InstitucionHorarioDetalle


class InstitucionHorarioPeriodos(Modelo):
    horario = models.ForeignKey(
        InstitucionHorarioDetalle, on_delete=models.CASCADE)
    titulo = models.CharField(
        max_length=100, default="", verbose_name=_('Titulo del horario'))
    hora_inicio = models.CharField(
        max_length=10, verbose_name=_('Hora de Inicio'))
    hora_fin = models.CharField(max_length=10, verbose_name=_('Hora Fin'))

    class Meta:
        db_table = 'horario_periodos'
        verbose_name = _('Periodo Horario')
        verbose_name_plural = _('Periodos Horarios')
        get_latest_by = 'id'