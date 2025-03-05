from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.paymentPlanbyHeadquarters import PlanPagoSedes


class PreciosTemporadaSedes(Modelo):
    plan = models.ForeignKey(
        PlanPagoSedes,
        default=None,
        on_delete=models.PROTECT,
        verbose_name=_('Plan de Alojamiento'))
    descripcion = models.CharField(
        max_length=100,
        null=False,
        blank=True,
        verbose_name=_('Descripción del Costo'))
    precio = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0.00,
        null=False,
        blank=True,
        verbose_name=_('Precio'))
    fecha_inicio = models.DateField(
        null=True, blank=True, verbose_name=_('Fecha de Inicio'))
    fecha_final = models.DateField(
        null=True, blank=True, verbose_name=_('Fecha de Final'))


    def __str__(self):
        return self.descripcion

    class Meta:
        db_table = 'precios_temporada_sedes'
        verbose_name = _('Precio por temporada por Sede')
        verbose_name_plural = _('Precios  por temporadas por Sedes')