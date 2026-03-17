from decimal import Decimal
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from django.utils.translation import gettext_lazy as _

from core.models import BaseModel

class CommissionType(BaseModel):
    nombre = models.CharField(max_length=150)

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'tipo_comision'
        verbose_name = _('Tipo Comisión')
        verbose_name_plural = _('Tipos de Comisión')

class Commission(BaseModel):
    instituciones = models.ManyToManyField('institutions.Institution')
    categoria = models.ForeignKey('catalog.Categories', related_name='commission_category', on_delete=models.CASCADE)
    comisiones = models.ManyToManyField('CommissionType', through='CommissionTypeCommission')
    terminos = models.TextField(blank=False, null=False)

    class Meta:
        db_table = 'comisiones'
        verbose_name = _('Comisión')
        verbose_name_plural = _('Comisiones')

class CommissionTypeCommission(BaseModel):
    tipo_comision = models.ForeignKey('CommissionType', on_delete=models.CASCADE)
    comision = models.ForeignKey('Commission', on_delete=models.CASCADE)
    ganancia = models.DecimalField(max_digits=5, decimal_places=2)

    class Meta:
        db_table = 'comisiones_tipo_comision'
        verbose_name = _('Comisión vs Tipo')
        verbose_name_plural = _('Comisiones vs Tipos')


# ============================================
# NUEVOS MODELOS PARA COMISIONES DE ASESORES
# ============================================

class AdvisorCommission(BaseModel):
    """
    Registro de comisiones calculadas para asesores.
    Se genera automáticamente cuando se verifica un pago.
    """
    STATUS_CHOICES = (
        ('PENDING', 'Pendiente'),
        ('APPROVED', 'Aprobada'),
        ('PAID', 'Pagada'),
        ('CANCELLED', 'Cancelada'),
    )
    
    # Relaciones principales
    advisor = models.ForeignKey(
        'core.User', 
        on_delete=models.PROTECT, 
        related_name='advisor_commissions',
        verbose_name=_('Asesor')
    )
    payment_order = models.ForeignKey(
        'payment_orders.PaymentOrder', 
        on_delete=models.PROTECT,
        related_name='commissions',
        verbose_name=_('Orden de Pago')
    )
    payment = models.ForeignKey(
        'payments.Payment',
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name='commissions',
        verbose_name=_('Pago')
    )
    
    # Tipo de comisión (usando el modelo existente)
    commission_type = models.ForeignKey(
        'CommissionType',
        on_delete=models.PROTECT,
        related_name='advisor_commissions',
        verbose_name=_('Tipo de Comisión')
    )
    
    # Datos para el cálculo
    institution = models.ForeignKey(
        'institutions.Institution',
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        verbose_name=_('Institución')
    )
    payment_concept = models.ForeignKey(
        'payment_orders.PaymentConcept',
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        verbose_name=_('Concepto de Pago')
    )
    quantity = models.IntegerField(
        default=1,
        validators=[MinValueValidator(1)],
        verbose_name=_('Cantidad'),
        help_text=_('Semanas, registros, etc.')
    )
    base_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.00'))],
        verbose_name=_('Monto Base')
    )
    
    # Comisión calculada
    commission_percentage = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.00')), MaxValueValidator(Decimal('100.00'))],
        verbose_name=_('Porcentaje de Comisión')
    )
    commission_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.00'))],
        verbose_name=_('Monto de Comisión')
    )
    
    # Estado y período
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='PENDING',
        verbose_name=_('Estado'),
        db_index=True
    )
    period_start = models.DateField(verbose_name=_('Inicio de Período'))
    period_end = models.DateField(verbose_name=_('Fin de Período'))
    
    # Notas y observaciones
    notes = models.TextField(
        blank=True,
        null=True,
        verbose_name=_('Notas')
    )
    
    def __str__(self):
        return f"{self.advisor.get_full_name()} - {self.commission_type.nombre} - ${self.commission_amount}"
    
    class Meta:
        db_table = 'advisor_commissions'
        verbose_name = _('Comisión de Asesor')
        verbose_name_plural = _('Comisiones de Asesores')
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['advisor', '-created_at']),
            models.Index(fields=['status', '-created_at']),
            models.Index(fields=['period_start', 'period_end']),
        ]


class CommissionPayment(BaseModel):
    """
    Registro de pagos realizados a asesores por sus comisiones.
    Agrupa múltiples comisiones en un solo pago.
    """
    PAYMENT_STATUS = (
        ('PENDING', 'Pendiente'),
        ('PROCESSED', 'Procesado'),
        ('COMPLETED', 'Completado'),
        ('FAILED', 'Fallido'),
    )
    
    # Datos del pago
    payment_number = models.CharField(
        max_length=50,
        unique=True,
        verbose_name=_('Número de Pago')
    )
    advisor = models.ForeignKey(
        'core.User',
        on_delete=models.PROTECT,
        related_name='commission_payments',
        verbose_name=_('Asesor')
    )
    
    # Comisiones incluidas
    commissions = models.ManyToManyField(
        'AdvisorCommission',
        related_name='payments',
        verbose_name=_('Comisiones Incluidas')
    )
    
    # Montos
    total_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.00'))],
        verbose_name=_('Monto Total')
    )
    currency = models.CharField(
        max_length=10,
        default='USD',
        verbose_name=_('Moneda')
    )
    
    # Estado y fechas
    status = models.CharField(
        max_length=20,
        choices=PAYMENT_STATUS,
        default='PENDING',
        verbose_name=_('Estado'),
        db_index=True
    )
    payment_date = models.DateField(
        null=True,
        blank=True,
        verbose_name=_('Fecha de Pago')
    )
    
    # Período cubierto
    period_start = models.DateField(verbose_name=_('Inicio de Período'))
    period_end = models.DateField(verbose_name=_('Fin de Período'))
    
    # Método de pago y referencia
    payment_method = models.CharField(
        max_length=50,
        blank=True,
        verbose_name=_('Método de Pago')
    )
    payment_reference = models.CharField(
        max_length=100,
        blank=True,
        verbose_name=_('Referencia de Pago')
    )
    
    # Notas
    notes = models.TextField(
        blank=True,
        null=True,
        verbose_name=_('Notas')
    )
    
    def __str__(self):
        return f"{self.payment_number} - {self.advisor.get_full_name()} - ${self.total_amount}"
    
    class Meta:
        db_table = 'commission_payments'
        verbose_name = _('Pago de Comisión')
        verbose_name_plural = _('Pagos de Comisiones')
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['advisor', '-created_at']),
            models.Index(fields=['status']),
            models.Index(fields=['period_start', 'period_end']),
        ]


