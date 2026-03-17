from decimal import Decimal
from django.utils.translation import gettext_lazy as _
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator, FileExtensionValidator
from django.db import models, transaction
from django.db.models.aggregates import Sum

from core.models import BaseModel
from share.choices.payments import SALE_TYPES, INVOICE_STATUS, CREDIT_STATUS, DISCOUNT_TYPE
from share.generate_correlative import generate_correlative
from share.path_and_rename import path_and_rename


def administrative_document_upload_to(instance, filename):
    path_and_rename("administrative_document", filename)

def invoice_file_upload_to(instance, filename):
    path_and_rename("invoice_file", filename)
# Create your models here.
class Invoice(BaseModel):
    # Automatic invoice numbering
    invoice_number = models.CharField(max_length=50, unique=True, editable=False, verbose_name=_('Invoice Number'),
                                      db_index=True)
    # Main relationships
    user = models.ForeignKey('core.User', on_delete=models.PROTECT, related_name='invoice',
                             verbose_name=_('Student'))
    advisor = models.ForeignKey('core.User', on_delete=models.PROTECT, null=True, blank=True,
                                related_name='invoice_advisor', verbose_name=_('Advisor'))
    payment_order = models.ForeignKey('payment_orders.PaymentOrder', default=None, on_delete=models.PROTECT, related_name='invoices_payment_order',
                                           verbose_name=_('Orden de Pago'), help_text=_('Una factura corresponde a UNA orden de pago'))
    credits = models.ManyToManyField('StudentCreditBalance', blank=True, through='InvoiceCreditDetail',
                                     related_name='invoice_credits',
                                     verbose_name=_('Abonos aplicados'))
    # Sale type
    sale_type = models.CharField(max_length=1, choices=SALE_TYPES, default='D', verbose_name=_('Tipo de venta'))
    # Amounts
    subtotal = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal(0.00), verbose_name=_('Subtotal'),
                                   validators=[MinValueValidator(0)])
    taxes = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal(0.00), verbose_name=_('Impuestos'),
                                validators=[MinValueValidator(0)])
    total = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal(0.00), verbose_name=_('Total'),
                                validators=[MinValueValidator(0)])
    balance_due = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal(0.00), verbose_name=_('Saldo deudor'),
                                      validators=[MinValueValidator(0)], help_text=_('Monto pendiente por pagar'))
    # Currency
    currency = models.CharField(max_length=10, default='USD', verbose_name=_('Currency'))
    # Status
    status = models.CharField(max_length=2, choices=INVOICE_STATUS, default='B', verbose_name=_('Status'),
                              db_index=True)
    discount_type = models.CharField(max_length=10, choices=DISCOUNT_TYPE, null=True, blank=True, default='',
                                     verbose_name=_('Tipo de descuento'))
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
            self.invoice_number = generate_correlative('invoice', 'FAC')

        # Calculate total
        self.total = self.calculate_total()

        # If it's a new invoice, balance due equals total
        if not self.pk:
            self.balance_due = self.total

        super().save(*args, **kwargs)

    def calculate_total(self):
        return self.subtotal + self.taxes

    def update_status_balance_due(self):
        if self.balance_due <= 0:
            self.status = 'P'
        elif self.balance_due < self.total:
            self.status = 'PP'  # Parcialmente Pagada

    def update_balance(self):
        """
        Actualiza el saldo y el estado de la factura basado en los pagos recibidos.
        Genera la factura final PDF cuando se completa el pago.
        """
        # Facturas Anuladas o Exoneradas siempre tienen balance 0
        if self.status in ('A', 'E'):  # Anulada o Exonerada
            self.balance_due = Decimal('0.00')
            self.notes = f"Pago Exonerado el : {self.updated_at.strftime('%d/%m/%Y')}"
            self.save(update_fields=['balance_due', 'notes', 'updated_at'])
            return

        # Importar aquí para evitar import circular
        from apps.pagos.models import PaymentAllocation

        # Calcular total pagado basándose SOLO en PaymentAllocation.amount_applied
        # Esto es correcto porque PaymentAllocation ya distribuye el monto del pago
        # entre los conceptos de la factura
        total_paid = PaymentAllocation.objects.filter(
            invoice_detail__invoice=self,
            payment__status__in=['D', 'V']  # Pagos disponibles y verificados
        ).aggregate(total=models.Sum('amount_applied'))['total'] or Decimal('0.00')


        # Actualizar saldo pendiente
        self.balance_due = self.total - total_paid

        # Actualizar estado basado en el saldo
        if self.balance_due <= 0:
            self.status = 'P'  # Pagada

            # Actualizar orden de pago asociada
            if self.payment_order:
                self.payment_order.mark_as_paid()

        elif self.balance_due < self.total:
            self.status = 'PP'  # Parcialmente Pagada

            # Activar orden para pagos parciales si no está activa
            if self.payment_order and self.payment_order.allows_partial_payment:
                self.payment_order.activate_for_payments()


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
    payment_concept = models.ForeignKey(
        'payment_orders.PaymentConcept',
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name='invoice_details',
        verbose_name=_('Concepto de Pago')
    )
    description = models.CharField(max_length=100, verbose_name=_('Nombre del concepto de pago'), help_text=_('Descripción detallada del pago'))
    quantity = models.IntegerField(default=1, verbose_name=_('Cantidad'))
    unit_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name=_('Precio Unitario'),
                                     validators=[MinValueValidator(0)])
    discount = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name=_('Descuento'),
                                   validators=[MinValueValidator(0)])
    discount_type = models.CharField(max_length=10, choices=DISCOUNT_TYPE, null=True, blank=True, default='',
                                     verbose_name=_('Tipo de descuento'))
    subtotal = models.DecimalField(max_digits=10, decimal_places=2, verbose_name=_('Subtotal'),
                                   validators=[MinValueValidator(0)])

    def calculate_subtotal(self):
        return (self.quantity * self.unit_price) - self.discount

    def save(self, *args, **kwargs):
        # Calculate subtotal
        self.clean()
        with transaction.atomic():
            self.subtotal = self.calculate_subtotal()
            super().save(*args, **kwargs)

            # Recalculate invoice totals
            invoice_subtotal = self.invoice.details.aggregate(total=Sum('subtotal'))['total'] or Decimal('0.00')
            # Actualizar directamente en la base de datos sin disparar señales

            Invoice.objects.filter(pk=self.invoice_id).update(
                subtotal=invoice_subtotal,
                total=models.F('taxes') + models.Value(invoice_subtotal)
            )

    def clean(self):
        super().clean()

        # Validación: concepto requiere programa
        if self.payment_concept.requires_program and not getattr(self.invoice.payment_order, 'payment_order_program', None):
            raise ValidationError({
                'payment_concept': _(
                    'El concepto "{}" requiere que la orden de pago tenga un programa asociado.'.format(self.payment_concept.name))
            })
    class Meta:
        db_table = 'invoice_details'
        verbose_name = _('Invoice Detail')
        verbose_name_plural = _('Invoice Details')
        unique_together = [['invoice', 'payment_concept']]

class InvoiceCreditDetail(BaseModel):

    invoice = models.ForeignKey('Invoice', on_delete=models.PROTECT,
                                related_name='invoice_credit_detail_invoice')
    payment_receipt = models.ForeignKey('PaymentReceipt', null=True, blank=True, on_delete=models.PROTECT,
                                        related_name='credit_details_receipt')
    credit_balance = models.ForeignKey('StudentCreditBalance', null=True, blank=True,
                                       on_delete=models.PROTECT, related_name='credit_details',
                                       verbose_name=_('Saldo a Favor'))
    amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, default=0.0,
                                 verbose_name=_('Monto del abono'), validators=[MinValueValidator(0)])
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

class PaymentReceipt(BaseModel):
    """
    Recibo de pago / Constancia de abono
    Se genera automáticamente cuando se registra un pago (parcial o total)
    """

    receipt_number = models.CharField(
        max_length=50,
        unique=True,
        editable=False,
        verbose_name=_('Número de Recibo'),
        db_index=True,
        help_text=_('Formato: REC-2025-000001')
    )

    payment = models.OneToOneField(
        'payments.Payment',
        on_delete=models.PROTECT,
        related_name='receipt',
        verbose_name=_('Pago asociado')
    )

    invoice = models.ForeignKey(
        'Invoice',
        on_delete=models.PROTECT,
        related_name='receipts',
        verbose_name=_('Factura'),
        db_index=True
    )

    student = models.ForeignKey(
        'core.User',
        on_delete=models.PROTECT,
        related_name='payment_receipts',
        verbose_name=_('Estudiante'),
        db_index=True
    )

    # Información del pago en el momento del recibo
    amount_paid = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name=_('Monto pagado'),
        validators=[MinValueValidator(0)]
    )

    previous_balance = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name=_('Saldo anterior'),
        validators=[MinValueValidator(0)]
    )

    new_balance = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name=_('Nuevo saldo'),
        validators=[MinValueValidator(0)]
    )

    payment_method = models.CharField(
        max_length=2,
        verbose_name=_('Método de pago')
    )

    payment_date = models.DateTimeField(
        verbose_name=_('Fecha del pago')
    )

    currency = models.CharField(
        max_length=10,
        default='USD',
        verbose_name=_('Moneda')
    )

    # PDF generado
    receipt_file = models.FileField(
        max_length=200,
        null=True,
        blank=True,
        upload_to='receipts/%Y/%m/',
        validators=[FileExtensionValidator(allowed_extensions=['pdf'])],
        verbose_name=_('Recibo PDF'),
        help_text=_('PDF del recibo generado automáticamente')
    )

    # Control de envío por email
    sent_to_student = models.BooleanField(
        default=False,
        verbose_name=_('Enviado al estudiante')
    )

    sent_at = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name=_('Fecha de envío por email')
    )

    # Notas adicionales
    notes = models.TextField(
        null=True,
        blank=True,
        verbose_name=_('Notas')
    )

    def save(self, *args, **kwargs):
        # Generar número de recibo automáticamente
        if not self.receipt_number:
            self.receipt_number = generate_correlative('receipt', 'REC-')
        super().save(*args, **kwargs)

    def __str__(self):
        return f'{self.receipt_number} - {self.student.get_full_name()} - ${self.amount_paid}'


    def get_receipt_structure(self):
        """
        Retorna la estructura del recibo con información básica.
        
        Note:
            - Este método provee datos básicos del recibo y pago
            - No incluye estructura completa de factura (eso está en api/apps/billing/models.py)
        """
        receipt_json = {
            'receipt_number': self.receipt_number,
            'amount_paid': "{:,.2f}".format(Decimal(self.amount_paid).quantize(Decimal('0.01'))),
            'previous_balance': "{:,.2f}".format(Decimal(self.previous_balance).quantize(Decimal('0.01'))),
            'new_balance': "{:,.2f}".format(Decimal(self.new_balance).quantize(Decimal('0.01'))),
            'payment_method': self.payment_method,
            'payment_date': self.payment_date.strftime("%d/%m/%Y %H:%M:%S") if self.payment_date else None,
            'currency': self.currency,
            'notes': self.notes,
            'invoice': {
                'invoice_number': self.invoice.invoice_number,
                'total': "{:,.2f}".format(Decimal(self.invoice.total).quantize(Decimal('0.01'))),
                'balance_due': "{:,.2f}".format(Decimal(self.invoice.balance_due).quantize(Decimal('0.01'))),
                'status': self.invoice.status,
                'currency': self.invoice.currency,
            },
            'student': {
                'name': self.student.get_full_name(),
                'email': self.student.email,
            },
            'payment': {
                'id': self.payment.id,
                'payment_reference_number': self.payment.payment_reference_number,
                'status': self.payment.status,
                'payment_method': self.payment.payment_method,
                'amount': "{:,.2f}".format(Decimal(self.payment.amount).quantize(Decimal('0.01'))),
                'currency': self.payment.currency,
                'payer_name': self.payment.payer_name,
            }
        }

        return receipt_json

    class Meta:
        db_table = 'payment_receipts'
        verbose_name = _('Recibo de Pago')
        verbose_name_plural = _('Recibos de Pago')
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['-created_at']),
            models.Index(fields=['student', '-created_at']),
            models.Index(fields=['invoice', '-created_at']),
        ]