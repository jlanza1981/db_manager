from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.countries import Paises


class Ciudades(Modelo):
    ciudad = models.CharField(
        max_length=60, null=False, blank=False, verbose_name=_('Ciudad'))
    pais = models.ForeignKey(Paises, on_delete=models.PROTECT)

    def __str__(self):
        return self.ciudad

    class Meta:
        db_table = 'ciudades'
        verbose_name = _('Ciudad')
        verbose_name_plural = _('Ciudades')
        get_latest_by = 'ciudad'
        ordering = ('ciudad',)