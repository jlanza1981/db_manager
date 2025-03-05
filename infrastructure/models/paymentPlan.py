from django.db import models
from django.utils.translation import gettext_lazy as _


from infrastructure.models.baseModel import Modelo
from infrastructure.models.surcharges import Recargos


class PlanPago(Modelo):
    nombre = models.TextField(
        null=False, blank=False, verbose_name=_('Nombre del Plan'))
    descripcion = models.TextField(
        null=False, blank=False, verbose_name=_('Descripción del plan'))
    costo = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0.00,
        null=False,
        blank=False,
        verbose_name=_('costo del plan'))
    recargo = models.ForeignKey(
        Recargos,
        on_delete=models.PROTECT,
        null=False,
        blank=False,
        verbose_name=_('informacion de recargo'))

    def __str__(self):
        return self.descripcion

    class Meta:
        db_table = 'planes_pago_alojamiento'
        verbose_name = _('Plan de Pago')
        verbose_name_plural = _('Planes de Pago')