from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.intensityCoursesHeadquarters import CursosSedesIntensidad
from infrastructure.models.materialSupport import MaterialApoyo


class Cursos_material(Modelo):
    material = models.ForeignKey(MaterialApoyo, on_delete=models.CASCADE)
    curso_sede_intensidad = models.ForeignKey(
        CursosSedesIntensidad, null=True, blank=True, on_delete=models.PROTECT)

    class Meta:
        db_table = 'cursos_material'
        verbose_name = _('Cursos Material')
        verbose_name_plural = _('Cursos Materiales')
        get_latest_by = 'id'