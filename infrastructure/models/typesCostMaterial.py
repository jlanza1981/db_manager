from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.softDeletionModel import SoftDeletionModel

class TiposCostoMaterial(SoftDeletionModel):
    TIPOS_PRECIOS = (('S', _('Semanal')), ('Q', _('Quincenal')), ('M', _('Mensual')))
    nombre = models.CharField(
        max_length=500, null=False, blank=False, verbose_name=_('Nombre'))
    tipo = models.CharField(
        max_length=1,
        choices=TIPOS_PRECIOS,
        verbose_name=_('Tipo costo material'))

    class Meta:
        db_table = 'tipos_costo_material'
        get_latest_by = 'id'