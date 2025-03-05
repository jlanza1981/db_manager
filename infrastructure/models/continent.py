from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo


class Continente(Modelo):
    name = models.CharField(
        max_length=60, null=False, blank=False, verbose_name=_('Continente'))

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'continentes'
        verbose_name = _('Continente')
        verbose_name_plural = _('Continentes')
        get_latest_by = 'name'
        ordering = ('name',)