from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.calendarOfInstitution import InstitucionCalendario


class InstitucionCalendarioDetalle(Modelo):
    calendario = models.ForeignKey(
        InstitucionCalendario, on_delete=models.CASCADE)
    fecha_inicio = models.DateTimeField(
        auto_now_add=False, editable=True, verbose_name=_('Fecha de Inicio'))
    tipo = models.CharField(
        max_length=1, default="", verbose_name=_('Tipo de Fecha'))

    class Meta:
        db_table = 'calendario_detalle'
        verbose_name = _('Detalle Calendario')
        verbose_name_plural = _('Horarios Calendarios')
        get_latest_by = 'id'