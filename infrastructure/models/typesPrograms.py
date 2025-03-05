from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo

class TiposProgramas(Modelo):
    nombre = models.CharField(
        max_length=100,
        null=False,
        blank=False,
        verbose_name=_('Nombre del Tipo'))

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'tipos_programas'
        verbose_name = _('Tipo de Programa')
        verbose_name_plural = _('Tipos de Programas')
        get_latest_by = 'id'