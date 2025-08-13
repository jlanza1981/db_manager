from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.onlineRegistrationForm import PlanillaInscripcionEnLinea
from infrastructure.models.onlineRegistrationFormCredit import AbonosPlanillaEnLinea
from infrastructure.models.onlineRegistrationFormExtesion import ExtensionDePlanillaEnLinea
from infrastructure.models.users import Usuarios

TIPOS = (
    ('C', _('Costo Administrativo')),
    ('I', _('Inscripción')),
    ('A', _('Costo Administrativo e Inscripción')),
    ('E', _('Extension de Matricula')),
    ('M', _('Matricula')),
    ('B', _('Inscripción y Matricula')),
    ('T', _('Costo Administrativo, Inscripción y Matricula')),
    ('P', _('Abono de Matricula')),
    ('F', _('Inscripción con Abono de Matricula')),
    ('G', _('Costo e Inscripción con Abono de Matricula')),
    ('N', _('Abono de Adicionales')),
    ('O', _('Todo Excepto Costo')),
    ('K', _('Registro de HomeStay')),
    ('J', _('Inscripción y Registro de HomeStay')),
    ('L', _('Costo, Inscripción, Matricula y Registro de HomeStay')),
    ('R', _('Inscripción, Matricula y Registro de HomeStay ')),
    ('S', _('Matricula y Registro de HomeStay ')),
    ('U', _(' Adicionales completos')),
    ('D', _('Pago Total')),
    ('W', _('Inscripción, Matricula, Booking Fee y adicionales')),
    ('V', _('Abono de Matricula y adicionales')),
    ('Z', _('Costo con Abono de Matricula')),
)

ESTADOS = (
    ('P', _('Pendiente')),
    ('D', _('Disponible')),
    ('A', _('Asignado a Cotizacion')),
)

class PagosEnLinea(Modelo):
    fecha_pago = models.DateTimeField(auto_now_add=False, editable=False, blank=True, null=True)
    tipo = models.CharField(max_length=1, choices=TIPOS, default='C', verbose_name=_('Tipo de Pago'))
    planilla = models.ForeignKey(PlanillaInscripcionEnLinea,on_delete=models.CASCADE)
    extension = models.ForeignKey(ExtensionDePlanillaEnLinea, on_delete=models.CASCADE, null=True)
    abono = models.ForeignKey(AbonosPlanillaEnLinea, on_delete=models.CASCADE, null=True)
    usuario = models.ForeignKey(Usuarios,on_delete=models.CASCADE,)
    id_paypal = models.TextField(max_length=200, null=True, blank=True, default="",verbose_name=_('numero de orden de pago paypal'))
    monto_pagado = models.DecimalField(max_digits=10,decimal_places=2,null=False,blank=False,default=0,verbose_name=_('Monto Pagado'))
    moneda = models.CharField(max_length=10, default='USD', verbose_name=_('Moneda del Pago'))
    estatus = models.CharField(max_length=1, choices=ESTADOS, default='D', verbose_name=_('Estatus'))
    terminos = models.BooleanField(default=True)
    verificado = models.BooleanField(default=False)
    fecha_verificado = models.DateField(null=True, blank=True, verbose_name=_('Fecha de Verificación'))
    referido = models.ForeignKey(
        Usuarios,
        null=True,
        blank=True,
        on_delete=models.PROTECT,
        related_name='asesor_referido_pago_online',
        verbose_name=_('Asesor que lo atiende'))
    reasignado_de = models.IntegerField(blank=False, null=True, verbose_name=_('planilla Pagada original y reasignado'))
    nombre_pagador = models.CharField(max_length=50, default='', verbose_name=_('Nombre del Pagador'))

    class Meta:
        db_table = 'pagos_en_linea'
        verbose_name = _('Pago Formulario de inscripción en linea')
        verbose_name_plural = _('Pagos Formularios de inscripción en linea')