from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo


class MaterialApoyo(Modelo):
    material_apoyo = models.CharField(
        max_length=100,
        null=False,
        blank=False,
        verbose_name=_('Material de Apoyo'))


    def __str__(self):
        return self.material_apoyo

    class Meta:
        db_table = 'material_apoyo'
        verbose_name = _('Material de Apoyo')
        verbose_name_plural = _('Materiales de Apoyo')
        get_latest_by = 'id'