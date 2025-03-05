from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.softDeletionModel import SoftDeletionModel
from infrastructure.models.baseModel import Modelo

TIPOS_PRECIOS = (
    ('I', _('Inscripcion')), ('A', _('Alojamientos')),
    ('C', _('Costo Administrativo'))
)

class TiposPreciosFijosSedes(SoftDeletionModel):
    nombre = models.CharField(
        max_length=500, null=False, blank=False, verbose_name=_('Nombre'))
    tipo = models.CharField(
        max_length=1,
        choices=TIPOS_PRECIOS,
        verbose_name=_('Tipo de Precio Fijo'))


    class Meta:
        db_table = 'tipos_precios_fijos_edes'
        get_latest_by = 'id'