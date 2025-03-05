from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.offices import Oficinas
from infrastructure.models.users import Usuarios


class HistorialReasignacion(Modelo):
    asesor = models.ForeignKey(Usuarios, null=True, related_name='historial_asesor', on_delete=models.PROTECT)
    estudiante = models.ForeignKey(Usuarios, null=True, related_name='historial_estudiante', on_delete=models.PROTECT)
    fecha_reasignacion = models.DateTimeField(auto_now_add=True)
    oficina = models.ForeignKey(Oficinas, null=True, on_delete=models.SET_NULL)
    class Meta:
        db_table = 'historial_reasignacion'
        verbose_name = _('Historial Reasignacion')
        verbose_name_plural = _('Historial Reasignaciones')