from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.typesFixedPricesByHeadquarters import TiposPreciosFijosSedes
from infrastructure.models.baseModel import Modelo
from infrastructure.models.headquarters import Sedes

class PreciosFijosSedes(Modelo):
    sede = models.ForeignKey(
        Sedes,
        related_name='sede_precio_fijo',
        on_delete=models.PROTECT,
        verbose_name=_('Sede'))
    descripcion_precio = models.CharField(
        max_length=100,
        null=False,
        blank=False,
        verbose_name=_('Descripción del Costo'))
    precio = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0.00,
        null=False,
        blank=False,
        verbose_name=_('Precio'))
    descuento = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0.00,
        null=False,
        blank=False,
        verbose_name=_('Descuento'))
    tipo = models.ForeignKey(
        TiposPreciosFijosSedes,
        null=True,
        blank=True,
        verbose_name=_('Tipo de Precio Fijo'),on_delete=models.PROTECT)


    def __str__(self):
        return self.descripcion_precio

    class Meta:
        db_table = 'precios_fijos_sedes'
        verbose_name = _('Precio Fijo por Sede')
        verbose_name_plural = _('Precios Fijos por Sedes')
        unique_together = ('descripcion_precio', 'sede')