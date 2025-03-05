from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.softDeletionModel import SoftDeletionModel
from infrastructure.models.headquarters import Sedes


class InstitucionHorario(SoftDeletionModel):
    nombre = models.CharField(
        max_length=100, verbose_name=_('Nombre del Horario'))
    sede = models.ManyToManyField(Sedes)

    class Meta:
        db_table = 'Institucion_horario'
        verbose_name = _('Horario Institucion')
        verbose_name_plural = _('Horarios Instituciones')
        get_latest_by = 'id'