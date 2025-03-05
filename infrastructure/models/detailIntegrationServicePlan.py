from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.citys import Ciudades
from infrastructure.models.integrationServicePlans import PlanServicioIntegracion


class DetallePlanServicioIntegracion(Modelo):
    precio = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0.00,
        null=False,
        blank=False,
        verbose_name=_('Precio'))
    servicios_lc_integracion = models.ForeignKey(
        PlanServicioIntegracion,
        blank=False,
        on_delete=models.CASCADE,
        verbose_name=_('Servicio de Integración'))
    ciudad = models.ManyToManyField(Ciudades, verbose_name=_('Ciudad'))

    class Meta:
        db_table = 'detalle_plan_servicio_integracion'
        verbose_name = _('Detalle plan servicio integracion')
        verbose_name_plural = _('Detalle planes servicio integracion')