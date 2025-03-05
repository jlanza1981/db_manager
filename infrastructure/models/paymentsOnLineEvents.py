from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.users import Usuarios

TIPOS = (
    ('C', _('Costo Administrativo')),
    ('I', _('Inscripción')),
    ('A', _('Costo Administrativo e Inscripción')),
    ('T', _('Costo Administrativo, Inscripción y Matricula')),
)

ESTADOS = (
    ('P', _('Pendiente')),
    ('D', _('Disponible')),
    ('A', _('Asignado a Cotizacion')),
)
TIPOS_EVENTOS = (
    ('expomundo', _('Expomundo')),
)

class PagosEnLineaEventos(Modelo):
    usuario = models.ForeignKey(Usuarios, on_delete=models.PROTECT)
    tipo = models.CharField(max_length=1, choices=TIPOS, default='C', verbose_name=_('Tipo de Pago'))
    id_paypal = models.TextField(max_length=200, null=True, blank=True, default="",
                                 verbose_name=_('numero de orden de pago paypal'))
    monto_pagado = models.DecimalField(max_digits=10, decimal_places=2, null=False, blank=False, default=0,
                                       verbose_name=_('Monto Pagado'))
    moneda = models.CharField(max_length=10, default='USD', verbose_name=_('Moneda del Pago'))
    estatus = models.CharField(max_length=1, choices=ESTADOS, default='D', verbose_name=_('Estatus'))
    pagador=models.CharField(max_length=50, default='', verbose_name=_('pagador'))
    descripcion = models.CharField(max_length=100,default='', verbose_name=_('descripcion'))
    tipo_evento = models.CharField(max_length=50, default='', verbose_name=_('tipo_evento'))
    terminos = models.BooleanField(default=True)
    evento =models.CharField(max_length=50, choices=TIPOS_EVENTOS, default='', verbose_name=_('Tipo de Evento'))

    class Meta:
        db_table = 'pagos_en_linea_eventos'
        verbose_name = _('pago en linea evento expomundo')
        verbose_name_plural = _('pagos en linea eventos expomundo')