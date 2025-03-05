from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.dating import Citas


class CitasCursoInstitucion(Modelo):
    cita = models.ForeignKey(Citas, on_delete=models.CASCADE)
    sede = models.IntegerField(null=False, blank=False, verbose_name=_('Sede'))
    curso_sede = models.IntegerField(null=True, blank=True, default=0, verbose_name=_('Cursos Sedes'))
    programa_sede = models.IntegerField(null=True, blank=True, default=0, verbose_name=_('Programas Sedes'))

    class Meta:
        db_table = 'citas_cursos_institucion'
        verbose_name = _('Cita Curso o Institucion')
        verbose_name_plural = _('Citas Cursos o Instituciones')