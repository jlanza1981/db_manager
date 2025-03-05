from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.softDeletionModel import SoftDeletionModel

class OportunidadEmpleo(SoftDeletionModel):
    descripcion = models.TextField(
        null=False, blank=False, verbose_name=_('Descripción para la Vista'))

    def __str__(self):
        return self.descripcion

    class Meta:
        db_table = 'oportunidad_empleo'
        verbose_name = _('Oportunidad de Empleo')
        verbose_name_plural = _('Oportunidades de Empleo')