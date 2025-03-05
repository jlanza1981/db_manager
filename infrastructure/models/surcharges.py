from django.db import models
from django.utils.translation import gettext_lazy as _
from django.db.models import JSONField

from infrastructure.models.baseModel import Modelo

class Recargos(Modelo):
    monto = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=False,
        blank=False,
        verbose_name=_('Monto'))
    mes = JSONField(null=False, blank=False, verbose_name=_('Mes'))


    def __str__(self):
        return self.monto

    class Meta:
        db_table = 'recargos'
        verbose_name = _('Recargo')
        verbose_name_plural = _('Recargos')
