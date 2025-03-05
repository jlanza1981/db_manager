from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.helpers.pathAndRenameForm import planilla_path
from infrastructure.models.baseModel import Modelo
from infrastructure.models.crmRegistrationFormInputs import PlanillaInputs
from infrastructure.models.institution import Institucion


class PlanillaInstitucion(Modelo):
    nombre = models.CharField(max_length=150, blank=True, null=False)
    archivo = models.FilePathField(path=planilla_path)
    institucion = models.ForeignKey(Institucion, on_delete=models.PROTECT)
    inputs = models.ManyToManyField(PlanillaInputs)

    def __str__(self):

        return self.nombre

    class Meta:
        db_table = 'planilla_institucion'
        verbose_name = _('Planilla de Inscripcion por Institucion')
        verbose_name_plural = _('Planillas de inscripcion por Institucion')
