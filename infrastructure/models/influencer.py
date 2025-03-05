from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo

class Influencer(Modelo):
    id = models.CharField(max_length=3, primary_key=True, verbose_name=_('Codigo influencer'))
    nombre = models.CharField(max_length=100, null=False, blank=False, verbose_name=_('Nombre del influencer'))

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'influencer'
        verbose_name = _('influencer LC')
        verbose_name_plural = _('influencer LC')