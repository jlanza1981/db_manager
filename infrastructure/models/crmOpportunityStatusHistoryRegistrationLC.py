from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.institution import  Institucion
from infrastructure.models.onlineRegistrationForm import  PlanillaInscripcionEnLinea
from infrastructure.models.crmOpportunityStatusHistory import OpportunityStatusHistory

ESTUTAS_REGISTRO_CHOICE = (
        ('P', 'PENDIETE'),
        ('L', 'VENTA CERRADA'),
        ('C', 'VENTA CANCELADA'),
)
class OpportunityStatusHistoryRegistrationLC(Modelo):
    oportunidad_estatus_historial = models.ForeignKey(OpportunityStatusHistory, related_name='registros_lc', on_delete=models.PROTECT)
    escuela = models.ForeignKey(Institucion, null=True, blank=True, related_name='registros_lc_escuela', on_delete=models.PROTECT)
    tiene_registro_lc = models.BooleanField(default=False, verbose_name=_('¿Tienes registro LC?'))
    is_family_group = models.BooleanField(default=False, verbose_name=_('¿Es Grupo Familiar?'))
    planilla = models.ForeignKey(PlanillaInscripcionEnLinea,  null=True, blank=True, related_name='registros_lc_planilla', on_delete=models.PROTECT)
    fecha_pago = models.DateField(verbose_name=_('Fecha de Pago'), null=True, blank=True)
    numero_orden = models.CharField(max_length=255, verbose_name=_('Número de Orden'), null=True, blank=True)
    nombre_pagador = models.CharField(max_length=255, verbose_name=_('Nombre del Pagador'), null=True, blank=True)
    monto_pagado = models.DecimalField(max_digits=10, decimal_places=2, verbose_name=_('Monto Pagado'), null=True, blank=True)
    status_pago = models.CharField(max_length=30, choices=ESTUTAS_REGISTRO_CHOICE, default='P', verbose_name=_('Estatus para el pago'))
    moneda = models.CharField(max_length=4, verbose_name=_('Moneda'), default='USD')


    class Meta:
        db_table = 'oportunidad_estatus_historial_registro_lc'
        verbose_name = _('Registro LC Estatu Historial')
        verbose_name_plural = _('Registros LC Estatus Historial')

