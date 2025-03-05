from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.headquarters import Sedes
from infrastructure.models.servicesLC import ServiciosLC


class PreciosServiciosSedes(Modelo):
    sede = models.ForeignKey(
        Sedes,
        related_name='sede_servicio_precio',
        on_delete=models.PROTECT,
        verbose_name=_('Sede'))
    descripcion_precio = models.CharField(
        max_length=100,
        null=False,
        blank=True,
        verbose_name=_('Descripción del Servicio'))
    precio = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0.00,
        null=False,
        blank=True,
        verbose_name=_('Precio'))
    tipo_servicio = models.ForeignKey(
        ServiciosLC,
        null=True,
        blank=True,
        verbose_name=_('Tipo de Servicio'),on_delete=models.PROTECT)

    def __str__(self):
        return self.descripcion_precio

    class Meta:
        db_table = 'precios_servicio_sedes'
        verbose_name = _('Precio Servicio por Sede')
        verbose_name_plural = _('Precios Servicios por Sedes')
        unique_together = ('descripcion_precio', 'sede')