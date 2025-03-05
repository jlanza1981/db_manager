from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.headquarters import Sedes
from infrastructure.models.immovablesType import InmueblesTipo


class PlanPagoSedes(Modelo):
    sede = models.ForeignKey(
        Sedes,
        related_name='sede',
        on_delete=models.PROTECT,
        verbose_name=_('Sede'))
    nombre = models.TextField(
        null=False, blank=False, verbose_name=_('Nombre del Plan'))
    tipo = models.ForeignKey(
        InmueblesTipo,
        null=True,
        blank=True,
        verbose_name=_('Tipo de Inmueble'),on_delete=models.PROTECT)
    descripcion = models.TextField(
        null=False, blank=False, verbose_name=_('Descripción del plan'))
    costo_semana = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0.00,
        null=False,
        blank=False,
        verbose_name=_('costo por semana'))
    costo_diario = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0.00,
        null=False,
        blank=False,
        verbose_name=_('costo por día'))
    costo_reservacion = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0.00,
        null=False,
        blank=False,
        verbose_name=_('costo por reservacion'))

    class Meta:
        db_table = 'costos_alojamiento_sedes'
        verbose_name = _('Plan de Pago por Sede')
        verbose_name_plural = _('Planes de Pago por Sedes')
        unique_together = ('nombre', 'sede', 'tipo')