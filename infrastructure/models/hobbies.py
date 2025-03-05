from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo

class Hobbies(Modelo):
    descripcion = models.TextField(
        null=False, blank=False, verbose_name=_('Descripción del hobbie'))

    def __str__(self):
        return self.descripcion

    class Meta:
        db_table = 'alojamiento_hobbies'
        verbose_name = _('hobby')
        verbose_name_plural = _('hobbies')