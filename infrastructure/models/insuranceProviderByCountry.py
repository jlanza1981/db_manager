from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.softDeletionModel import SoftDeletionModel
from infrastructure.models.countries import Paises
from infrastructure.models.insuranceProvider import ProveedorSeguros


class ProveedorPaises(SoftDeletionModel):

    proveedor = models.ForeignKey(
    ProveedorSeguros, related_name='proveedor', on_delete=models.PROTECT)
    pais = models.ForeignKey(Paises, related_name='proveedor_pais',on_delete=models.PROTECT)
    precio = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0.00,
        null=False,
        blank=False,
        verbose_name=_('Precio'))

    class Meta:
        db_table = 'proveedor_seguros_precios'