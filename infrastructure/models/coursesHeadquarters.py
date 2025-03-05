from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.courses import Cursos
from infrastructure.models.headquarters import Sedes


class CursosSedes(Modelo):
    curso = models.ForeignKey(Cursos, on_delete=models.CASCADE)
    sede = models.ForeignKey(Sedes, on_delete=models.CASCADE)

    class Meta:
        db_table = 'cursos_sedes'
        verbose_name = _('Curso por sede')
        verbose_name_plural = _('Cursos por sedes')
        get_latest_by = 'id'