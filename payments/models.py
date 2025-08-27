from django.db import models
from django.utils.translation import gettext_lazy as _
from core.models import BaseModel

# ---------------------------------------------------------------------------
# Dominio Pagos: clases en inglés, campos legacy en español (tablas existentes)
# ---------------------------------------------------------------------------

PAYMENT_TYPES = (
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
EVENT_TYPES = (
    ('expomundo', _('Expomundo')),
)

class QuotationPayment(BaseModel):  # PagosCotizaciones
    fecha_pago = models.DateTimeField(verbose_name=_('Fecha de Pago'))
    tipo = models.CharField(max_length=1, choices=PAYMENT_TYPES, default='P', verbose_name=_('Tipo de Pago'))
    nuevo = models.BooleanField(default=False)
    cotizacion_curso = models.ForeignKey('quotations.QuotationCampusCourse', on_delete=models.CASCADE)
    extension = models.ForeignKey('quotations.QuotationExtension', null=True, on_delete=models.CASCADE)
    abono = models.ForeignKey('quotations.QuotationCredit', null=True, on_delete=models.CASCADE)
    id_paypal = models.TextField(max_length=200, default='', verbose_name=_('numero de orden de pago paypal'))
    moneda = models.CharField(max_length=10, default='USD', verbose_name=_('Moneda del Pago'))
    monto_pagado = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_('Monto Pagado'))
    referido = models.ForeignKey('core.User', null=True, blank=True, on_delete=models.PROTECT, related_name='asesor_referido_pago', verbose_name=_('Asesor que lo atiende'))
    verificado = models.BooleanField(default=False)
    fecha_verificado = models.DateField(null=True, blank=True, verbose_name=_('Fecha de Verificación'))
    reasignado_de = models.IntegerField(null=True, blank=True, verbose_name=_('Curso Pagado original y reasignado'))
    nombre_pagador = models.CharField(max_length=50, default='', verbose_name=_('Nombre del Pagador'))
    class Meta:
        db_table = 'pagos_cotizaciones'
        verbose_name = _('Pago de la Cotización')
        verbose_name_plural = _('Pagos de las Cotizaciones')
        managed = False

class OnlineRegistrationPayment(BaseModel):  # PagosEnLinea
    fecha_pago = models.DateTimeField(auto_now_add=False, editable=False, blank=True, null=True)
    tipo = models.CharField(max_length=1, choices=PAYMENT_TYPES, default='C', verbose_name=_('Tipo de Pago'))
    planilla = models.ForeignKey('payment_orders.OnlineRegistrationForm', on_delete=models.CASCADE)
    extension = models.ForeignKey('payment_orders.OnlineRegistrationFormExtension', null=True, on_delete=models.CASCADE)
    abono = models.ForeignKey('payment_orders.OnlineRegistrationFormCredit', null=True, on_delete=models.CASCADE)
    usuario = models.ForeignKey('core.User', on_delete=models.CASCADE)
    id_paypal = models.TextField(max_length=200, null=True, blank=True, default='', verbose_name=_('numero de orden de pago paypal'))
    monto_pagado = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_('Monto Pagado'))
    moneda = models.CharField(max_length=10, default='USD', verbose_name=_('Moneda del Pago'))
    estatus = models.CharField(max_length=1, choices=ESTADOS, default='D', verbose_name=_('Estatus'))
    terminos = models.BooleanField(default=True)
    verificado = models.BooleanField(default=False)
    fecha_verificado = models.DateField(null=True, blank=True, verbose_name=_('Fecha de Verificación'))
    referido = models.ForeignKey('core.User', null=True, blank=True, on_delete=models.PROTECT, related_name='asesor_referido_pago_online', verbose_name=_('Asesor que lo atiende'))
    reasignado_de = models.IntegerField(null=True, blank=True, verbose_name=_('planilla Pagada original y reasignado'))
    nombre_pagador = models.CharField(max_length=50, default='', verbose_name=_('Nombre del Pagador'))
    class Meta:
        db_table = 'pagos_en_linea'
        verbose_name = _('Pago Formulario de inscripción en linea')
        verbose_name_plural = _('Pagos Formularios de inscripción en linea')
        managed = False

class AssociatedPayment(BaseModel):  # PagosAsociados
    planilla = models.ForeignKey('payment_orders.PlanillaInscripcionEnLinea', null=True, on_delete=models.PROTECT)
    cotizacion_curso = models.ForeignKey('quotations.QuotationCampusCourse', null=True, on_delete=models.PROTECT)
    pago_online = models.ForeignKey('payments.OnlineRegistrationPayment', null=True, on_delete=models.PROTECT)
    pago_cotizacion = models.ForeignKey('payments.QuotationPayment', null=True, on_delete=models.PROTECT)
    class Meta:
        db_table = 'pagos_asociados'
        verbose_name = _('Pago Asociado al Usuario')
        verbose_name_plural = _('Pagos Asociados al Usuario')
        managed = False

class EventOnlinePayment(BaseModel):  # PagosEnLineaEventos
    usuario = models.ForeignKey('core.User', on_delete=models.PROTECT)
    tipo = models.CharField(max_length=1, choices=PAYMENT_TYPES, default='P', verbose_name=_('Tipo de Pago'))
    id_paypal = models.TextField(max_length=200, null=True, blank=True, default='', verbose_name=_('numero de orden de pago paypal'))
    monto_pagado = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_('Monto Pagado'))
    moneda = models.CharField(max_length=10, default='USD', verbose_name=_('Moneda del Pago'))
    estatus = models.CharField(max_length=1, choices=ESTADOS, default='D', verbose_name=_('Estatus'))
    pagador = models.CharField(max_length=50, default='', verbose_name=_('pagador'))
    descripcion = models.CharField(max_length=100, default='', verbose_name=_('descripcion'))
    tipo_evento = models.CharField(max_length=50, default='', verbose_name=_('tipo_evento'))
    terminos = models.BooleanField(default=True)
    evento = models.CharField(max_length=50, choices=EVENT_TYPES, default='', verbose_name=_('Tipo de Evento'))
    class Meta:
        db_table = 'pagos_en_linea_eventos'
        verbose_name = _('pago en linea evento expomundo')
        verbose_name_plural = _('pagos en linea eventos expomundo')
        managed = False

class PaymentError(BaseModel):  # ErroresPagos
    fecha_pago = models.DateTimeField(verbose_name=_('Fecha de Pago'))
    tipo = models.CharField(max_length=1, default='P', verbose_name=_('Tipo de Pago'))
    cotizacion_curso = models.ForeignKey('quotations.QuotationCampusCourse', null=True, blank=True, on_delete=models.CASCADE)
    id_paypal = models.TextField(max_length=200, default='', verbose_name=_('numero de orden de pago paypal'))
    monto_pagado = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_('Monto Pagado'))
    id_usuario = models.ForeignKey('core.User', null=True, blank=True, on_delete=models.PROTECT)
    class Meta:
        db_table = 'pagos_errores'
        verbose_name = _('Pago con Error')
        verbose_name_plural = _('Pagos con Error')
        managed = False



# Aliases legacy (compatibilidad)
PagosCotizaciones = QuotationPayment
PagosEnLinea = OnlineRegistrationPayment
PagosAsociados = AssociatedPayment
PagosEnLineaEventos = EventOnlinePayment
ErroresPagos = PaymentError

__all__ = [
    'QuotationPayment','OnlineRegistrationPayment','AssociatedPayment','EventOnlinePayment','PaymentError',
    'PagosCotizaciones','PagosEnLinea','PagosAsociados','PagosEnLineaEventos','ErroresPagos'
]