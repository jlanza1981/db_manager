from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo

class Rutas(Modelo):
    url = models.CharField(blank=True, max_length=255, verbose_name=_('Url'))

    class Meta:
        db_table = 'rutas'
        verbose_name = _('Rutas del Menu')
        verbose_name_plural = _('Rutas de los Menus')