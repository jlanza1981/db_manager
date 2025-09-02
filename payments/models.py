from django.db import models
from django.utils.translation import gettext_lazy as _
from core.models import BaseModel
from share.choices.payments import PAYMENT_TYPES, STATUS_PAYMENT, EVENT_TYPES


class QuotationPayment(BaseModel):  # PagosCotizaciones
    fecha_pago = models.DateTimeField(verbose_name=_('Fecha de Pago'))
    tipo = models.CharField(max_length=1, choices=PAYMENT_TYPES, default='P', verbose_name=_('Tipo de Pago'))
    nuevo = models.BooleanField(default=False)
    cotizacion_curso = models.ForeignKey('quotations.QuotationCampusCourse', on_delete=models.PROTECT, related_name='quotation_payment_quotation_course')
    extension = models.ForeignKey('quotations.QuotationExtension', null=True, on_delete=models.PROTECT, related_name='quotation_payment_extension')
    abono = models.ForeignKey('quotations.QuotationCredit', null=True, on_delete=models.PROTECT, related_name='quotation_payment_credit')
    id_paypal = models.TextField(max_length=200, default='', verbose_name=_('numero de orden de pago paypal'))
    moneda = models.CharField(max_length=10, default='USD', verbose_name=_('Moneda del Pago'))
    monto_pagado = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_('Monto Pagado'))
    referido = models.ForeignKey('core.User', null=True, blank=True, on_delete=models.PROTECT, verbose_name=_('Asesor que lo atiende'), related_name='quotation_payment_referido')
    verificado = models.BooleanField(default=False)
    fecha_verificado = models.DateField(null=True, blank=True, verbose_name=_('Fecha de Verificación'))
    reasignado_de = models.IntegerField(null=True, blank=True, verbose_name=_('Curso Pagado original y reasignado'))
    nombre_pagador = models.CharField(max_length=50, default='', verbose_name=_('Nombre del Pagador'))

    class Meta:
        db_table = 'pagos_cotizaciones'
        verbose_name = _('Pago de la Cotización')
        verbose_name_plural = _('Pagos de las Cotizaciones')

class OnlineRegistrationPayment(BaseModel):  # PagosEnLinea
    fecha_pago = models.DateTimeField(auto_now_add=False, editable=False, blank=True, null=True)
    tipo = models.CharField(max_length=1, choices=PAYMENT_TYPES, default='C', verbose_name=_('Tipo de Pago'))
    planilla = models.ForeignKey('payment_orders.OnlineRegistrationForm', on_delete=models.PROTECT, related_name='online_registration_payment_form')
    extension = models.ForeignKey('payment_orders.OnlineRegistrationFormExtension', null=True, on_delete=models.PROTECT, related_name='online_registration_payment_extension')
    abono = models.ForeignKey('payment_orders.OnlineRegistrationFormCredit', null=True, on_delete=models.PROTECT, related_name='online_registration_payment_credit')
    usuario = models.ForeignKey('core.User', on_delete=models.PROTECT, related_name='online_registration_payment_user')
    id_paypal = models.TextField(max_length=200, null=True, blank=True, default='', verbose_name=_('numero de orden de pago paypal'))
    monto_pagado = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_('Monto Pagado'))
    moneda = models.CharField(max_length=10, default='USD', verbose_name=_('Moneda del Pago'))
    estatus = models.CharField(max_length=1, choices=STATUS_PAYMENT, default='D', verbose_name=_('Estatus'))
    terminos = models.BooleanField(default=True)
    verificado = models.BooleanField(default=False)
    fecha_verificado = models.DateField(null=True, blank=True, verbose_name=_('Fecha de Verificación'))
    referido = models.ForeignKey('core.User', null=True, blank=True, on_delete=models.PROTECT, related_name='asesor_referido_pago_online', verbose_name=_('Asesor que lo atiende'))
    reasignado_de = models.IntegerField(null=True, blank=True, verbose_name=_('planilla Pagada original y reasignado'))
    nombre_pagador = models.CharField(max_length=50, default='', verbose_name=_('Nombre del Pagador'))

    class Meta:
        db_table = 'pagos_en_linea'
        verbose_name = _('Formulario de Pago en linea')
        verbose_name_plural = _('Formularios de Pagos en linea')

class AssociatedPayment(BaseModel):  # PagosAsociados
    planilla = models.ForeignKey('payment_orders.OnlineRegistrationForm', null=True, on_delete=models.PROTECT, related_name='associated_payment_form')
    cotizacion_curso = models.ForeignKey('quotations.QuotationCampusCourse', null=True, on_delete=models.PROTECT, related_name='associated_payment_quotation_course')
    pago_online = models.ForeignKey('payments.OnlineRegistrationPayment', null=True, on_delete=models.PROTECT, related_name='associated_payment_online')
    pago_cotizacion = models.ForeignKey('payments.QuotationPayment', null=True, on_delete=models.PROTECT, related_name='associated_payment_quotation')

    class Meta:
        db_table = 'pagos_asociados'
        verbose_name = _('Pago Asociado al Usuario')
        verbose_name_plural = _('Pagos Asociados al Usuario')

class EventOnlinePayment(BaseModel):  # PagosEnLineaEventos
    usuario = models.ForeignKey('core.User', on_delete=models.PROTECT, related_name='event_online_payment_user')
    tipo = models.CharField(max_length=1, choices=PAYMENT_TYPES, default='P', verbose_name=_('Tipo de Pago'))
    id_paypal = models.TextField(max_length=200, null=True, blank=True, default='', verbose_name=_('numero de orden de pago paypal'))
    monto_pagado = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_('Monto Pagado'))
    moneda = models.CharField(max_length=10, default='USD', verbose_name=_('Moneda del Pago'))
    estatus = models.CharField(max_length=1, choices=STATUS_PAYMENT, default='D', verbose_name=_('Estatus'))
    pagador = models.CharField(max_length=50, default='', verbose_name=_('pagador'))
    descripcion = models.CharField(max_length=100, default='', verbose_name=_('descripcion'))
    tipo_evento = models.CharField(max_length=50, default='', verbose_name=_('tipo_evento'))
    terminos = models.BooleanField(default=True)
    evento = models.CharField(max_length=50, choices=EVENT_TYPES, default='', verbose_name=_('Tipo de Evento'))

    class Meta:
        db_table = 'pagos_en_linea_eventos'
        verbose_name = _('pago en linea evento expomundo')
        verbose_name_plural = _('pagos en linea eventos expomundo')

class PaymentError(BaseModel):  # ErroresPagos
    fecha_pago = models.DateTimeField(verbose_name=_('Fecha de Pago'))
    tipo = models.CharField(max_length=1, default='P', verbose_name=_('Tipo de Pago'))
    cotizacion_curso = models.ForeignKey('quotations.QuotationCampusCourse', null=True, blank=True, on_delete=models.PROTECT, related_name='payment_error_quotation_course')
    id_paypal = models.TextField(max_length=200, default='', verbose_name=_('numero de orden de pago paypal'))
    monto_pagado = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_('Monto Pagado'))
    id_usuario = models.ForeignKey('core.User', null=True, blank=True, on_delete=models.PROTECT, related_name='payment_error_user')
    class Meta:
        db_table = 'pagos_errores'
        verbose_name = _('Pago con Error')
        verbose_name_plural = _('Pagos con Error')