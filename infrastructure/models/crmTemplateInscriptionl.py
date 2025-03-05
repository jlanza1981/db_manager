from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.institution import Institucion


class PlantillaInscripcion(Modelo):
    institucion = models.ForeignKey(Institucion, on_delete=models.PROTECT, verbose_name=_('Institucion'))
    archivo = models.CharField(max_length=200)

    class Meta:
        db_table = 'plantilla_inscripcion'
        verbose_name = _('Plantilla de inscripcion')
        verbose_name_plural = _('Plantillas de inscripciones')