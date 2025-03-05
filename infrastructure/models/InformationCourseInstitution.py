from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.information import Informacion


class InformacionCursoInstitucion(Modelo):
    informacion = models.ForeignKey(Informacion, on_delete=models.PROTECT)
    sede = models.IntegerField(null=False, blank=False, verbose_name=_('Sede'))
    curso_sede = models.IntegerField(null=True, blank=True, default=0, verbose_name=_('Cursos'))

    class Meta:
        db_table = 'informacion_cursos_institucion'
        verbose_name = _('Información Cursos')
        verbose_name_plural = _('Informaciones Cursos')