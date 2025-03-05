from django.db import models
from django.utils.translation import gettext_lazy as _
from infrastructure.models.baseModel import Modelo

class Enterarse(Modelo):
    nombre = models.CharField(
        max_length=100,
        null=False,
        blank=False,
        verbose_name=_('¿Como te enteraste de LC?'))

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'enterarse'
        verbose_name = _('LC')
        verbose_name_plural = _('LC')