from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator, MinValueValidator
from django.db import models, transaction
from django.db.models.aggregates import Sum
from django.utils.translation import gettext_lazy as _
from core.models import BaseModel
from share.choices.payments import PAYMENT_TYPES, STATUS_PAYMENT, EVENT_TYPES, SALE_TYPES, INVOICE_STATUS, \
    PAYMENT_METHODS, PAYMENT_STATUS
from share.generate_correlative import generate_correlative
from share.path_and_rename import path_and_rename

def administrative_document_upload_to(instance, filename):
    path_and_rename("administrative_document", filename)

def invoice_file_upload_to(instance, filename):
    path_and_rename("invoice_file", filename)

def payment_proofs_upload_to(instance, filename):
    path_and_rename("payment_proofs", filename)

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
    pago_online = models.ForeignKey('OnlineRegistrationPayment', null=True, on_delete=models.PROTECT, related_name='associated_payment_online')
    pago_cotizacion = models.ForeignKey('QuotationPayment', null=True, on_delete=models.PROTECT, related_name='associated_payment_quotation')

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

class Invoice(BaseModel):
    # Automatic invoice numbering
    invoice_number = models.CharField(max_length=50, unique=True, editable=False, verbose_name=_('Invoice Number'),
                                      db_index=True)
    # Main relationships
    user = models.ForeignKey('core.User', on_delete=models.PROTECT, related_name='invoice',
                             verbose_name=_('Student'))
    advisor = models.ForeignKey('core.User', on_delete=models.PROTECT, null=True, blank=True,
                                related_name='invoice_advisor', verbose_name=_('Advisor'))
    payment_order = models.ManyToManyField('payment_orders.PaymentOrder', related_name='invoices_payment_order',
                                           verbose_name=_('Orden de Pago'))
    credits = models.ManyToManyField('StudentCreditBalance', blank=True, through='InvoiceCreditDetail',
                                     related_name='invoice_credits',
                                     verbose_name=_('Abonos aplicados'))
    # Sale type
    sale_type = models.CharField(max_length=1, choices=SALE_TYPES, default='D', verbose_name=_('Tipo de venta'))
    # Amounts
    subtotal = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name=_('Subtotal'),
                                   validators=[MinValueValidator(0)])
    total_discounts = models.DecimalField(max_digits=10, decimal_places=2, default=0.00,
                                          validators=[MinValueValidator(0)],
                                          verbose_name=_('Descuentos totales'))
    taxes = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name=_('Impuestos'),
                                validators=[MinValueValidator(0)])
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name=_('Total'),
                                validators=[MinValueValidator(0)])
    balance_due = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name=_('Saldo deudor'),
                                      validators=[MinValueValidator(0)], help_text=_('Monto pendiente por pagar'))
    # Currency
    currency = models.CharField(max_length=10, default='USD', verbose_name=_('Currency'))
    # Status
    status = models.CharField(max_length=2, choices=INVOICE_STATUS, default='B', verbose_name=_('Status'),
                              db_index=True)
    # Notes
    notes = models.TextField(null=True, blank=True, verbose_name=_('Notes'))
    administrative_document = models.FileField(max_length=200, null=True, blank=True,
                                               upload_to=administrative_document_upload_to, validators=[
            FileExtensionValidator(allowed_extensions=['pdf', 'jpg', 'jpeg', 'png', 'doc', 'docx'])],
                                               verbose_name=_('Documento de Referencia'),
                                               help_text=_(
                                                   'Documentos administrativos relacionados (orden de compra, autorización, etc.)'))
    invoice_file = models.FileField(max_length=200, null=True, blank=True,
                                    upload_to=invoice_file_upload_to,
                                    validators=[FileExtensionValidator(allowed_extensions=['pdf'])],
                                    verbose_name=_('Factura generada'), help_text=_(
            'PDF de la factura generada por el sistema, que se enviará al estudiante'))

    def save(self, *args, **kwargs):
        # Generate invoice number automatically if it doesn't exist
        if not self.invoice_number:
            self.invoice_number = generate_correlative('invoice', 'FAC-')

        # Calculate total
        self.total = self.calculate_total()

        # If it's a new invoice, balance due equals total
        if not self.pk:
            self.balance_due = self.total

        super().save(*args, **kwargs)
    def calculate_total(self):
        return self.subtotal - self.total_discounts + self.taxes
    def update_status_balance_due(self):
        if self.balance_due <= 0:
            self.status = 'PV'  # Pendiente por Verificar
        elif self.balance_due < self.total:
            self.status = 'PP'  # Parcialmente Pagada
        else:
            self.status = 'I'

    def calculate_balance_due(self, credits):
        credit_paid = 0
        # Sumar pagos directos a la factura
        total_paid = self.payments_invoice.filter(status='D').aggregate(
            total=models.Sum('amount')
        )['total'] or 0
        # Sumar abonos aplicados y actualizar su estatus si corresponde
        for credit in credits:
            credit.credit_status = 'P'
            credit.save()
            credit_paid += credit.amount or 0

        total_paid += credit_paid

        return total_paid

    def update_balance(self):
        """
        Update balance due based on verified payments
        """
        if self.status == 'A':  # Anulada
            return

        credits = self.invoice_credit_detail_invoice.filter(credit_status='E')
        total_paid = self.calculate_balance_due(credits)

        # Calcular saldo pendiente
        self.balance_due = self.total - total_paid
        # Update status based on balance
        if credits.exists():
            self.update_status_balance_due()

        # Descripción de pagos y saldo
        payment_description = f"Pagado: {total_paid:.2f}, Pendiente: {self.balance_due:.2f}"
        self.notes = payment_description
        self.save()

    def update_status(self, status):
        self.status = status
        self.save()

    def __str__(self):
        return f'{self.invoice_number} - {self.user.get_full_name()}'

    class Meta:
        db_table = 'invoices'
        verbose_name = _('Invoice')
        verbose_name_plural = _('Invoices')
        ordering = ['-updated_at']


class InvoiceDetail(BaseModel):
    """
    Invoice line items (billed concepts)
    """

    invoice = models.ForeignKey('Invoice', on_delete=models.PROTECT, related_name='details', verbose_name=_('Invoice'))
    description = models.TextField(verbose_name=_('Description'), help_text=_('Descripción detallada del pago'))
    quantity = models.IntegerField(default=1, verbose_name=_('Cantidad'))
    unit_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name=_('Precio Unitario'),
                                     validators=[MinValueValidator(0)])
    discount = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name=_('Descuento'),
                                   validators=[MinValueValidator(0)])
    subtotal = models.DecimalField(max_digits=10, decimal_places=2, verbose_name=_('Subtotal'),
                                   validators=[MinValueValidator(0)])
    created_at = models.DateTimeField(auto_now_add=True, editable=False, verbose_name=_('Created At'))

    def calculate_subtotal(self):
        return (self.quantity * self.unit_price) - self.discount

    def save(self, *args, **kwargs):
        # Calculate subtotal
        with transaction.atomic():
            self.subtotal = self.calculate_subtotal()
            super().save(*args, **kwargs)

            # Recalculate invoice totals
            invoice_subtotal = self.invoice.details.aggregate(total=Sum('subtotal'))['total'] or 0
            # Actualizar directamente en la base de datos sin disparar señales

            Invoice.objects.filter(pk=self.invoice).update(subtotal=invoice_subtotal)

    class Meta:
        db_table = 'invoice_details'
        verbose_name = _('Invoice Detail')
        verbose_name_plural = _('Invoice Details')


class InvoiceCreditDetail(BaseModel):
    TYPES = (('M', _('Matricula')), ('H', _('Adicionales')))
    CREDIT_STATUS = (
        ('E', _('Emitido')),
        ('P', _('Pago')),
    )
    invoice = models.ForeignKey('Invoice', on_delete=models.PROTECT,
                                related_name='invoice_credit_detail_invoice')
    credit_balance = models.ForeignKey('StudentCreditBalance', null=True, blank=True,
                                       on_delete=models.PROTECT, related_name='credit_details',
                                       verbose_name=_('Saldo a Favor'))
    amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, default=0.0,
                                 verbose_name=_('Monto del abono'), validators=[MinValueValidator(0)])
    type = models.CharField(max_length=1, choices=TYPES, default='M', null=True, verbose_name=_('Tipo de Abono'))
    credit_status = models.CharField(max_length=1, choices=CREDIT_STATUS, default='E', null=True,
                                     verbose_name=_('Estatus del Abono'))

    def __str__(self):
        return f"Crédito {self.amount} aplicado a {self.invoice.invoice_number}"

    class Meta:
        db_table = 'invoice_credit_detail'
        verbose_name = _('Detalle de Abono en la Factura')
        verbose_name_plural = _('Detalles de Abono en la Factura')


class StudentCreditBalance(BaseModel):
    """
    Model to track student credit balances for future payments"""

    student = models.ForeignKey("core.User", on_delete=models.PROTECT,
                                related_name='credit_balances_student')
    origin_invoice = models.ForeignKey("Invoice", on_delete=models.PROTECT,
                                       related_name='credit_balances_origin_invoice')
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    available_amount = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    reason = models.TextField(blank=True, null=True)
    active = models.BooleanField(default=True)

    def apply_to_invoice(self, destination_invoice, amount):
        """
        Aplica parte del saldo a una nueva factura.
        """
        if amount is None or amount == 0:
            raise ValueError("El monto no puede ser None o cero.")

        if amount > self.available_amount:
            raise ValueError("El monto a aplicar excede el saldo disponible.")

        # Registrar aplicación
        with transaction.atomic():
            ApplicationBalance.objects.create(balance=self, destination_invoice=destination_invoice,
                                              amount_applied=amount)
            # Actualizar saldo disponible
            self.available_amount -= amount
            if self.available_amount <= 0:
                self.active = False
            self.save()

    class Meta:
        db_table = 'student_credit_balance'
        verbose_name = _('saldo a favor del estudiante')
        verbose_name_plural = _('saldo a favor de los estudiantes')


class ApplicationBalance(BaseModel):
    """
    Registro de aplicaciones de saldo de crédito a facturas.
    """
    balance = models.ForeignKey('StudentCreditBalance', on_delete=models.PROTECT, related_name='application_balance')
    destination_invoice = models.ForeignKey("Invoice", on_delete=models.PROTECT,
                                            related_name='application_balance_destination_invoice')
    amount_applied = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    application_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Aplicación de {self.amount_applied} a {self.destination_invoice.invoice_number}"

    class Meta:
        db_table = 'application_balance'
        verbose_name = _('Aplicacion del saldo a favor')
        verbose_name_plural = _('Aplicaciones del saldo a favor')


class Payment(BaseModel):
    payment_number = models.CharField(max_length=50, unique=True, editable=False, verbose_name=_('Payment Number'),
                                      db_index=True)
    # Relationship with invoice
    invoice = models.ForeignKey(Invoice, on_delete=models.PROTECT, related_name='payments_invoice',
                                verbose_name=_('Factura'), db_index=True)
    # Payment type (from original PagosEnLinea)
    payment_type = models.ForeignKey('payment_orders.PaymentType', on_delete=models.PROTECT,
                                     related_name='payments_payment_type',
                                     verbose_name=_('Tipo de Pago'), db_index=True)
    # User who made the payment
    user = models.ForeignKey('core.User', on_delete=models.PROTECT, verbose_name=_('User'),
                             related_name='payments_user')
    # Advisor reference
    advisor = models.ForeignKey('core.User', null=True, blank=True, on_delete=models.PROTECT,
                                related_name='payments_advisor', verbose_name=_('Advisor'))
    payment_reference_number = models.CharField(max_length=200, null=True, blank=True,
                                                verbose_name=_('Número de Referencia del Pago PayPal, Stripe u otro'))
    # Dates
    payment_date = models.DateTimeField(auto_now_add=True, editable=False, blank=True, null=True,
                                        verbose_name=_('Fecha de Pago'))
    verification_date = models.DateField(null=True, blank=True, verbose_name=_('Fecha de Verificación por Tesorería'))
    # Payment method
    payment_method = models.CharField(max_length=2, choices=PAYMENT_METHODS, default='PP',
                                      verbose_name=_('Método de Pago'))
    payment_proof = models.FileField(max_length=200, null=True, blank=True,
                                     upload_to=payment_proofs_upload_to,
                                     validators=[
                                         FileExtensionValidator(allowed_extensions=['pdf', 'jpg', 'jpeg', 'png'])],
                                     verbose_name=_('Comprobante de Pago'),
                                     help_text=_('Adjuntar comprobante de transferencia, depósito, etc.'))
    # Amounts
    amount = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name=_('Monto Pagado'),
                                 validators=[MinValueValidator(0)])
    currency = models.CharField(max_length=10, default='USD', verbose_name=_('Moneda'))
    # Status
    status = models.CharField(max_length=1, choices=PAYMENT_STATUS, default='D', verbose_name=_('Estatus del Pago'),
                              db_index=True)
    # Payer name
    payer_name = models.CharField(max_length=50, default='', verbose_name=_('Payer Name'))
    payment_terms_conditions = models.BooleanField(default=True, verbose_name=_('Aceptó Términos y Condiciones'))

    def save(self, *args, **kwargs):
        # Generate payment number automatically
        if not self.payment_number:
            self.payment_number = generate_correlative('payment', 'PAY-')

        super().save(*args, **kwargs)

        # Update invoice balance
        # skip_balance_update se pasa cuando se guarda desde update_balance()
        if not kwargs.get('skip_balance_update', False):
            self.invoice.update_balance()

    def __str__(self):
        return f'{self.payment_number} - {self.invoice.invoice_number} - ${self.amount}'

    def clean(self):
        super().clean()

        # Validar que pagos externos requieren comprobante
        if self.payment_method in ['TF', 'EF', 'CH'] and not self.payment_proof:
            if self.status in ['D', 'V']:  # Disponible o Verificado
                raise ValidationError({
                    'payment_proof': _('Los pagos externos requieren comprobante adjunto de referencia')
                })

    class Meta:
        db_table = 'payments'
        verbose_name = _('Payment')
        verbose_name_plural = _('Payments')
        ordering = ['-payment_date']