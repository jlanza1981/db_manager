import secrets
from datetime import timedelta
from decimal import Decimal

from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator
from django.db import models
from django.utils.translation import gettext_lazy as _
from django.utils import timezone
from core.models import BaseModel
from share.choices.choices import ONLINE_FORM_CHOICES, FIELD_TYPES
from share.choices.courses import TYPES_DURATION_CHOICES
from share.choices.payments import DISCOUNT_TYPE, STATUS_PAY_CHOICES
from share.choices.quotations import QUOTE_CREDIT_TYPES
from share.constant_variables import MESES, PROGRAM_DEPENDENT_TYPES, INDEPENDENT_PAYMENT_TYPES
from share.generate_correlative import generate_correlative
from share.path_and_rename import path_and_rename


def file_upload_to(instance, filename):
    return path_and_rename('planillas_online', filename)
def inscription_upload_to(instance, filename):
    return path_and_rename('planillas_lc', filename)
def payment_order_upload_to(instance, filename):
    path_and_rename("payment_order", filename)

class OnlineRegistrationForm(BaseModel):
    usuario = models.ForeignKey('core.User', null=True, on_delete=models.PROTECT)
    promocode = models.CharField(max_length=15, null=True, blank=True, verbose_name=_('Promocode'))
    programa = models.ForeignKey('courses.Course', null=True, blank=True, default=None, on_delete=models.PROTECT, related_name='online_registration_form_course')
    intensidad = models.ForeignKey('courses.Intensity', null=True, blank=True, default=None, on_delete=models.PROTECT, related_name='online_registration_form_intensity')
    tipo_programa = models.ForeignKey('catalog.Categories', on_delete=models.PROTECT, null=True, verbose_name=_('Tipo de Programa'), related_name='online_registration_form_category')
    institucion = models.ForeignKey('institutions.Institution', on_delete=models.PROTECT, null=True, verbose_name=('Institución'), related_name='online_registration_form_institution')
    pais = models.ForeignKey('geography.Countries', on_delete=models.PROTECT, null=True, verbose_name=('País'), related_name='online_registration_form_country')
    ciudad = models.ForeignKey('geography.Cities', on_delete=models.PROTECT, null=True, verbose_name=('Ciudad'), related_name='online_registration_form_city')
    tipo_costo = models.ForeignKey('finance.AdministrativeCostType', on_delete=models.PROTECT, null=True, verbose_name=('Tipo de Costo'), related_name='online_registration_form_cost_type')
    enterarse = models.ForeignKey('marketing.FindOut', on_delete=models.PROTECT, null=True, verbose_name=('¿Cómo se enteró?'), related_name='online_registration_form_find_out')
    descripcion_de_programa = models.TextField(blank=True, verbose_name=_('Descripción del Programa'))
    nombre_asesor = models.CharField(max_length=30, null=True, blank=True, verbose_name=_('Nombre de Asesor'))
    asesor = models.ForeignKey('core.User', null=True, on_delete=models.PROTECT, verbose_name=_('Asesor'), related_name='online_registration_form_advisor' )
    fecha_inicio = models.DateField(null=True, blank=True, verbose_name=_('Fecha de Inicio'))
    fecha_final = models.DateField(null=True, blank=True, verbose_name=_('Fecha de Final'))
    descuento_porc_costo = models.IntegerField(null=True, blank=True, default=0, verbose_name=_('Porcentaje de Descuento'))
    descuento_fijo_costo = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, default=0.0, verbose_name=_('Monto de Descuento'))
    descuento_porc_inscripcion = models.IntegerField(null=True, blank=True, default=0, verbose_name=_('Porcentaje de Descuento'))
    descuento_fijo_inscripcion = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, default=0.0, verbose_name=_('Monto de Descuento'))
    monto_abonado_adicionales = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, default=0.0, verbose_name=_('Monto Abonado a Adicionales'))
    precio_semana = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, default=0.0, verbose_name=_('Precio de la Matricula'))
    monto_abonado = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, default=0.0, verbose_name=_('Monto Abonado a Matricula'))
    duracion = models.IntegerField(null=True, blank=True, default=0, verbose_name=_('Porcentaje de Descuento'))
    tipo_duracion = models.CharField(max_length=1, choices=TYPES_DURATION_CHOICES, default='', null=True, verbose_name=_('Tipo de Duración'))
    costo_sede = models.BooleanField(default=False)
    correlativo = models.ForeignKey('finance.CorrelativeLetters', null=True, default=1, related_name='correlativo_planilla_enlinea', on_delete=models.PROTECT)
    fecha_link = models.DateField(null=True, blank=True, default=timezone.now, verbose_name=_('Fecha de envío del link'))
    estatus = models.CharField(max_length=1, choices=ONLINE_FORM_CHOICES, default='P', verbose_name=_('Estatus'))
    pagada = models.BooleanField(default=False)
    archivo = models.FileField(max_length=200, null=True, blank=True, upload_to=file_upload_to, verbose_name=_('PDF'))
    costo_material = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, default=0, verbose_name=_('Costo de Material'))
    tipo_costo_material = models.ForeignKey('courses.TypesCostMaterial', verbose_name=_('Tipo de Costo'), null=True, blank=True, on_delete=models.PROTECT, related_name='online_registration_form_material_cost_type')

    class Meta:
        db_table = 'planilla_inscripcion_en_linea'
        verbose_name = _('Formulario de link de pago en linea')
        verbose_name_plural = _('Formularios de link de pagos en linea')

class OnlineRegistrationFormExtension(BaseModel):
    planilla = models.ForeignKey('OnlineRegistrationForm', null=True, on_delete=models.PROTECT, related_name='online_registration_form_extension_form')
    fecha_inicio = models.DateField(null=True, blank=True, verbose_name=_('Fecha de Inicio'))
    fecha_final = models.DateField(null=True, blank=True, verbose_name=_('Fecha de Final'))
    precio_semana = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, default=0.0, verbose_name=_('Precio por Semana'))
    duracion = models.IntegerField(null=True, blank=True, default=0, verbose_name=_('Porcentaje de Descuento'))
    tipo_duracion = models.CharField(max_length=1, choices=TYPES_DURATION_CHOICES, default='w', null=True, verbose_name=_('Tipo de Duración'))
    total = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, default=0.0, verbose_name=_('Monto de la Extension'))

    class Meta:
        db_table = 'planilla_inscripcion_en_linea_extensiones'
        verbose_name = _('Formulario de inscripción en linea extensión ')
        verbose_name_plural = _('Formularios de inscripción en linea extensiones')

class OnlineRegistrationFormCredit(BaseModel):
    planilla = models.ForeignKey('OnlineRegistrationForm', null=True, on_delete=models.PROTECT, related_name='online_registration_form_credit_form')
    monto_abono = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, default=0.0, verbose_name=_('Monto de la Extension'))
    tipo_abono = models.CharField(max_length=1, choices=QUOTE_CREDIT_TYPES, default='M', null=True, verbose_name=_('Tipo de Abono'))

    class Meta:
        db_table = 'planilla_inscripcion_en_linea_abonos'
        verbose_name = _('Formulario de inscripción en linea abono ')
        verbose_name_plural = _('Formularios de inscripción en linea abonos')

class StudentRegistrationForm(BaseModel):
    usuario = models.ForeignKey('core.User', on_delete=models.CASCADE)
    cotizacion_curso = models.IntegerField(blank=False, null=False, verbose_name=_('Curso Pagado'))
    nombre_contacto = models.CharField(max_length=60, blank=True, null=True, verbose_name=_('Nombre del Contacto'))
    apellido_contacto = models.CharField(max_length=60, blank=True, null=True, verbose_name=_('Apellido del Contacto'))
    correo_contacto = models.EmailField(max_length=80,  null=True, blank=True, verbose_name=_('Correo Electronico del Contacto'))
    direccion_contacto = models.TextField(max_length=250, null=True, blank=True, verbose_name=_('Dirección del Contacto'))
    telefono_contacto = models.CharField(max_length=20, null=True, blank=True, verbose_name=_('Teléfono del Contacto'))
    condicion_medica = models.CharField(max_length=200, null=True, blank=True, verbose_name=_('Condicion Médica'))
    fecha_llegada = models.DateTimeField(auto_now_add=False, editable=True, blank=True, null=True, verbose_name=_('Fecha de Llegada'))
    archivo = models.FileField(max_length=200, null=True,blank=True, upload_to=inscription_upload_to, verbose_name=_('PDF'))
    correlativo = models.ForeignKey('finance.CorrelativeLetters', null=True, default=2, related_name='correlativo_planilla', on_delete=models.CASCADE)
    pagada = models.BooleanField(default=False)

    class Meta:
        db_table = 'planilla_inscripcion'
        verbose_name = _('Formulario de inscripción')
        verbose_name_plural = _('Formularios de inscripción')

class PaymentCategory(BaseModel):
    """
    Categoría para clasificar tipos de pago.
    Permite filtrar y organizar conceptos según su naturaleza.
    """
    code = models.CharField(max_length=20, unique=True, verbose_name=_('Código'))
    name = models.CharField(max_length=100, verbose_name=_('Nombre de la Categoría'))
    requires_program = models.BooleanField(default=False, verbose_name=_('Requiere Programa'))

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'payment_category'
        verbose_name = _('Categoría de Pago')
        verbose_name_plural = _('Categorías de Pago')

class PaymentConcept(BaseModel):
    """
    Concepto de pago atómico (unidad básica).
    Representa un solo concepto facturable como Inscripción, Matrícula, etc.
    """
    code = models.CharField(max_length=5, unique=True, verbose_name=_('Código del Concepto'))
    name = models.CharField(max_length=100, verbose_name=_('Nombre del Concepto'))
    category = models.ForeignKey(
        'PaymentCategory',
        on_delete=models.PROTECT,
        related_name='concepts',
        verbose_name=_('Categoría')
    )
    is_active = models.BooleanField(default=True, verbose_name=_('Activo'))
    description = models.TextField(blank=True, verbose_name=_('Descripción'))

    def __str__(self):
        return f"{self.code} - {self.name}"

    class Meta:
        db_table = 'payment_concept'
        verbose_name = _('Concepto de Pago')
        verbose_name_plural = _('Conceptos de Pago')

### este modelo fue pensado para definir las estructura por tipo de pago
class PaymentStructure(BaseModel):
    payment_type = models.ForeignKey(
        'PaymentConcept',
        on_delete=models.PROTECT,
        related_name='structure',
        verbose_name=_('Tipo de Pago')
    )
    is_active = models.BooleanField(default=True)
    notes = models.TextField(_('Notas'), blank=True)
    has_discount = models.BooleanField(default=False)
    choices = models.JSONField(null=True, blank=True)

    def __str__(self):
        return f'{self.payment_type.code} - {self.payment_type.description}'

    def to_json(self):
        """
        Retorna un JSON estructurado con:
        - Información básica de la estructura
        - Tipo de pago principal
        - Fields dinámicos asociados (PaymentStructureFields)
        """
        return {
            "id": self.id,
            "payment_type": {
                "id": self.payment_type.id,
                "name": self.payment_type.description,
                "code": getattr(self.payment_type, "code", None),
            },
            "has_discount": self.has_discount,
            "notes": self.notes,
            "is_active": self.is_active,
            "fields": [
                {
                    "id": field.id,
                    "name": field.name,
                    "label": field.label,
                    "field_type": field.field_type,
                    "choice": field.choices,
                    "required": field.required,
                    "order": field.order,
                    "default_value": field.default_value,
                    "active": field.active,
                }
                for field in self.structure_section_payment_structure.all().order_by("order")
            ],
        }

    class Meta:
        db_table = 'payment_structure'
        verbose_name = _('Estructura de Pago')
        verbose_name_plural = _('Estructuras de Pago')

class PaymentStructureFields(BaseModel):
    payment_structure = models.ForeignKey('PaymentStructure', related_name='structure_section_payment_structure',
                                          on_delete=models.PROTECT, verbose_name=_('Estructura'))
    name = models.CharField(max_length=50)  # Ej: "precio", "descuento_pct"
    label = models.CharField(max_length=100)  # Ej: "Precio", "Descuento (%)"
    field_type = models.CharField(max_length=20, choices=FIELD_TYPES)
    choices = models.JSONField(null=True, blank=True)
    required = models.BooleanField(default=True)
    readonly = models.BooleanField(default=False)
    order = models.IntegerField(default=1)
    default_value = models.CharField(max_length=100, blank=True, null=True)
    active = models.BooleanField(default=True)

    def __str__(self):
        return f'{self.payment_structure.payment_type}::{self.name}'

    class Meta:
        db_table = 'payment_structure_section'
        verbose_name = _('Sección de Estructura de Pago')
        verbose_name_plural = _('Secciones de Estructura de Pago')
        ordering = ['order']

class PaymentOrder(BaseModel):
    order_number = models.CharField(max_length=15, unique=True)
    student = models.ForeignKey('core.User', on_delete=models.PROTECT, related_name='payment_orders')
    advisor = models.ForeignKey('core.User', on_delete=models.PROTECT, related_name='created_orders')
    opportunity = models.ForeignKey('crm.Opportunity', on_delete=models.PROTECT, null=True, blank=True)
    quotation = models.ForeignKey('quotations.Quotation', on_delete=models.PROTECT, null=True, blank=True)
    status = models.CharField(max_length=20, default='PENDING', choices=STATUS_PAY_CHOICES)
    payment_link_date = models.DateField(auto_now_add=True, null=True, blank=True, verbose_name=_('Fecha de envío del link'))
    payment_types = models.ManyToManyField('PaymentConcept', through='PaymentOrderDetails', related_name='payment_types')
    total_order = models.DecimalField(max_digits=10, decimal_places=2, verbose_name=_('Monto total de la orden'))
    payment_order_file = models.FileField(max_length=200, null=True, blank=True, upload_to=payment_order_upload_to,
                                          validators=[FileExtensionValidator(allowed_extensions=['pdf'])],
                                          verbose_name=_('Orden de pago generada'), help_text=_(
            'PDF de la orden de pago  generada por el sistema, que se enviará al estudiante'))
    link_expires_at = models.DateField(default=None, null=True, blank=True)
    token = models.CharField(max_length=128, default='', unique=True, db_index=True)
    consumed = models.BooleanField(default=False)
    allows_partial_payment = models.BooleanField(default=False, verbose_name=_('Permite pagos parciales'), help_text=_('Si está activo, el estudiante puede pagar por abonos'))
    minimum_payment_amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name=_('Monto mínimo de abono'), help_text=_('Monto mínimo permitido para cada abono (opcional)'))

    def save(self, *args, **kwargs):
        # Generate payment order number automatically if it doesn't exist
        if not self.order_number:
            self.order_number = generate_correlative('payment order', 'PO')
        if self.link_expires_at == '':
            self.link_expires_at = None
        super().save(*args, **kwargs)

    def cancel(self) -> bool:
        if self.status == 'PENDING':
            self.status = 'CANCELLED'
            self.save(update_fields=['status', 'updated_at'])
            return True
        return False

    @property
    def calculated_total(self):
        return self.payment_order_details.aggregate(sub_total=models.Sum('sub_total'))['sub_total'] or Decimal('0.00')

    def mark_as_paid(self) -> bool:
        if self.status in ['ACTIVE', 'PENDING'] and self.get_balance_due() <= 0:
            self.status = 'PAID'
            self.save(update_fields=['status', 'updated_at'])
            return True
        return False

    def mark_consumed(self):
        self.consumed = True
        self.save(update_fields=["consumed", "updated_at"])

    def is_expired(self) -> bool:
        return timezone.now() > self.link_expires_at

    def verify(self) -> bool:
        """
        Verifica la orden por tesorería.
        Solo se pueden verificar órdenes en estado PAID.

        Returns:
            bool: True si se verificó, False si no se puede
        """
        if self.status == 'PAID':
            self.status = 'VERIFIED'
            self.save(update_fields=['status', 'updated_at'])
            return True
        return False

    def can_be_updated(self) -> bool:
        return self.status == 'PENDING'

    def can_receive_payments(self) -> bool:
        """
        Verifica si la orden puede recibir pagos.
        Solo órdenes PENDING o ACTIVE pueden recibir pagos.
        """
        if self.status not in ['PENDING', 'ACTIVE']:
            return False
        if self.link_expires_at and timezone.now().date() > self.link_expires_at:
            return False
        return True

    def get_total_paid(self) -> Decimal:
        """
        Obtiene el total pagado a través de la factura asociada.
        """
        invoice = self.invoices_payment_order.first()
        if invoice:
            return invoice.total - invoice.balance_due
        return Decimal('0.00')

    def get_balance_due(self) -> Decimal:
        """
        Obtiene el saldo pendiente de la orden.
        """
        return self.total_order - self.get_total_paid()

    def activate_for_payments(self) -> bool:
        """
        Activa la orden para comenzar a recibir pagos parciales.
        """
        if self.status == 'PENDING' and self.allows_partial_payment:
            self.status = 'ACTIVE'
            self.save(update_fields=['status', 'updated_at'])
            return True
        return False

    def should_split_orders(self) -> tuple[bool, list, list]:
        """
        Determina si la orden debe dividirse en dos órdenes separadas.

        Una orden debe dividirse cuando contiene tipos de pago independientes (C, F)
        combinados con tipos que requieren programa.

        Returns:
            tuple: (debe_separar, detalles_independientes, detalles_dependientes)
        """
        independent_details = []
        dependent_details = []

        for detail in self.payment_order_details.all():
            payment_code = getattr(detail.payment_type, 'code', None)

            if payment_code in INDEPENDENT_PAYMENT_TYPES:
                independent_details.append(detail)
            elif payment_code in PROGRAM_DEPENDENT_TYPES:
                dependent_details.append(detail)

        # Solo separar si hay ambos tipos
        should_split = len(independent_details) > 0 and len(dependent_details) > 0

        return should_split, independent_details, dependent_details

    def generate_token_and_expiration_date(self, days_valid: int = 7):
        self.token = secrets.token_urlsafe(32)
        self.link_expires_at = (timezone.now() + timedelta(days=days_valid)).date()
        self.save(update_fields=['token', 'link_expires_at', 'updated_at'])
        return self.token

    def __str__(self):
        return f"Order {self.order_number} - {self.student}"

    @property
    def formatted_date_range(self):
        """
        Retorna el rango de fechas en formato:
        27 de octubre 2025 – 19 de diciembre 2025
        """
        program = getattr(self, 'payment_order_program', None)
        if not program or not program.start_date:
            return ''
        start = f'{program.start_date.day} de {MESES[program.start_date.month - 1]} {program.start_date.year}'
        if program.end_date:
            end = f'{program.end_date.day} de {MESES[program.end_date.month - 1]} {program.end_date.year}'
            return f'{start} – {end}'
        return start

    def get_order_structure(self, another_program=None):
        """
        Retorna un dict con la estructura completa de la orden de pago:
        - Datos del estudiante
        - Datos del programa
        - Conceptos a facturar (tipos de pago con sus montos)
        """

        order_json = {
            "order_number": self.order_number,
            "student": {
                "id": self.student.id,
                "identity_document": self.student.identity_document(),
                "name": str(self.student.get_full_name()),
                "email": getattr(self.student, 'email', None)
            },
            "advisor": {
                "id": self.advisor.id,
                "name": str(self.advisor)
            },
            "status": self.status,
            "payment_link_date": self.payment_link_date.strftime('%d/%m/%Y') if self.payment_link_date else None,
            "link_expires_at": self.link_expires_at.strftime('%d/%m/%Y') if self.link_expires_at else None,
            "total_order": float(self.total_order),
            "calculated_total": float(self.calculated_total),
            "program": {},
            "payment_concepts": []
        }
        _PROGRAM_DEPENDENT_TYPES = ('M', 'B', 'T', 'E', 'L', 'R', 'S', 'W')

        # Programa
        program = getattr(self, 'payment_order_program', None)
        order_json['currency'] = program.country.country_code if program.country else None
        if program:
            order_json["program"] = {
                "program_type": program.program_type.nombre if program.program_type else None,
                "program_name": program.program.nombre if program.program else program.another_program,
                "institution": program.institution.nombre if program.institution else None,
                "currency": program.country.country_code if program.country else None,
                "country": program.country.nombre if program.country else None,
                "city": program.city.nombre if program.city else None,
                "intensity": program.intensity.nombre if program.intensity else None,
                "start_date": program.start_date.isoformat() if program.start_date else None,
                "end_date": program.end_date.isoformat() if program.end_date else None,
                "duration": self.formatted_date_range,
                "duration_type": program.duration_type,
                "price_week": float(program.price_week),
                "tuition_subtotal": float(program.tuition_subtotal),
                "material_cost": float(program.material_cost),
                "material_cost_type": program.material_cost_type.nombre if program.material_cost_type else None,
                "total_material": float(program.total_material),
                "total_enrollment": float(program.total_enrollment)
            }
        elif another_program:
            order_json["program"] = another_program

        # Conceptos de pago (detalles)
        details = self.payment_order_details.select_related('payment_type', 'type_administrative_cost')

        for detail in details:
            payment_code = getattr(detail.payment_type, 'code', None)
            cost_type = " / " + detail.type_administrative_cost.nombre if detail.type_administrative_cost else ''
            # Tipos dependientes del programa
            if program and payment_code in _PROGRAM_DEPENDENT_TYPES:
                # Concepto de matrícula
                tuition_amount = float(program.tuition_subtotal)
                order_json["payment_concepts"].append({
                    "payment_type_code": payment_code,
                    "payment_type_name": f"{detail.payment_type.description}",
                    "amount": tuition_amount,
                    "quantity": program.duration,
                    "unit": program.get_duration_type_display(),
                    "discount_type": detail.get_discount_type_display() if detail.discount_type else None,
                    "discount_amount": float(detail.discount_amount),
                    "sub_total": tuition_amount
                })

                # Concepto de material (si aplica)
                if program.total_material > 0:
                    order_json["payment_concepts"].append({
                        "payment_type_code": payment_code,
                        "payment_type_name": "Material de Estudio",
                        "quantity": program.duration,
                        "unit": program.get_duration_type_display(),
                        "amount": float(program.total_material),
                        "discount_type": detail.get_discount_type_display() if detail.discount_type else None,
                        "discount_amount": float(detail.discount_amount),
                        "sub_total": float(program.total_material)
                    })
            else:
                # Otros tipos de pago

                concept = {
                    "payment_type_code": payment_code,
                    "payment_type_name": detail.payment_type.description + ' ' + cost_type,
                    "quantity": program.duration,
                    "unit": program.get_duration_type_display(),
                    "amount": float(detail.amount),
                    "discount_type": detail.get_discount_type_display() if detail.discount_type else None,
                    "discount_amount": float(detail.discount_amount),
                    "sub_total": float(detail.sub_total)
                }

                # Agregar tipo de costo administrativo si existe
                if detail.type_administrative_cost:
                    concept["administrative_cost_type"] = detail.type_administrative_cost.nombre

                order_json["payment_concepts"].append(concept)

        return order_json

    class Meta:
        db_table = 'payment_order'

class PaymentOrderDetails(BaseModel):
    payment_order = models.ForeignKey('PaymentOrder', on_delete=models.PROTECT, related_name="payment_order_details")
    payment_concept = models.ForeignKey(
        'PaymentConcept',
        on_delete=models.PROTECT,
        related_name='order_details',
        null=True,
        blank=True,
        verbose_name=_('Concepto de pago'),
        help_text=_('Concepto específico facturado. Si el tipo de pago es combinado, se crea un detalle por cada concepto.')
    )
    type_administrative_cost = models.ForeignKey('courses.TypesCostMaterial', on_delete=models.PROTECT, null=True, blank=True,
                                                 related_name='payment_order_administrative_cost_type')
    discount_type = models.CharField(max_length=10, choices=DISCOUNT_TYPE, null=True, blank=True, default='',
                                     verbose_name=_('Tipo de descuento'))
    discount_amount = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'),
                                          verbose_name=_('Monto del descuento'))
    amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name=_('Monto neto del pago'))
    sub_total = models.DecimalField(max_digits=10, decimal_places=2, verbose_name=_('Monto total a pagar'))

    @staticmethod
    def create_from_payment_type(payment_order, payment_type, amount, discount_type=None, discount_amount=Decimal('0.00'), **kwargs):
        """
        Crea uno o múltiples PaymentOrderDetails según si el tipo de pago es simple o combinado.

        Args:
            payment_order: Instancia de PaymentOrder
            payment_type: Instancia de PaymentType
            amount: Monto total para este tipo de pago
            discount_type: Tipo de descuento ('percentage' o 'fixed')
            discount_amount: Monto o porcentaje del descuento
            **kwargs: Campos adicionales como type_administrative_cost

        Returns:
            list: Lista de instancias PaymentOrderDetails creadas
        """
        details_created = []

        if payment_type.is_combined:
            # Tipo combinado: crear un detalle por cada concepto
            concepts = payment_type.get_concepts()
            concept_count = concepts.count()

            if concept_count == 0:
                raise ValidationError(
                    _('El tipo de pago combinado "{}" no tiene conceptos asociados.').format(payment_type.code)
                )

            # Dividir el monto entre los conceptos
            amount_per_concept = (amount / concept_count).quantize(Decimal('0.01'))
            discount_per_concept = (discount_amount / concept_count).quantize(Decimal('0.01')) if discount_amount else Decimal('0.00')

            for concept in concepts:
                detail = PaymentOrderDetails(
                    payment_order=payment_order,
                    payment_type=payment_type,
                    concept=concept,
                    amount=amount_per_concept,
                    discount_type=discount_type,
                    discount_amount=discount_per_concept,
                    **kwargs
                )
                detail.save()
                details_created.append(detail)
        else:
            # Tipo simple: crear un solo detalle
            # Intentar obtener el concepto asociado si existe
            concept = payment_type.get_concepts().first() if payment_type.get_concepts().exists() else None

            detail = PaymentOrderDetails(
                payment_order=payment_order,
                payment_type=payment_type,
                concept=concept,
                amount=amount,
                discount_type=discount_type,
                discount_amount=discount_amount,
                **kwargs
            )
            detail.save()
            details_created.append(detail)

        return details_created

    def calculate_amount(self):
        """
        Calcula el amount automáticamente si el tipo de pago requiere usar datos del programa.
        """
        PROGRAM_DEPENDENT_TYPES = ('M', 'B', 'T', 'E', 'L', 'R', 'S', 'W')
        program = getattr(self.payment_order, 'payment_order_program', None)  # usa related_name de PaymentOrderProgram
        if getattr(self.payment_type, 'code', None) == PROGRAM_DEPENDENT_TYPES:
            if program:
                return program.total_enrollment
            return Decimal('0.00')

        return Decimal(self.amount or 0).quantize(Decimal('0.01'))

    def get_applied_discount(self):
        base = Decimal(self.amount)
        discount = Decimal(self.discount_amount or 0)
        if self.discount_type == 'percentage' and discount > 0:
            return (base * discount / Decimal('100')).quantize(Decimal('0.01'))
        elif self.discount_type == 'fixed' and discount > 0:
            return min(discount, base).quantize(Decimal('0.01'))
        return Decimal('0.00')

    @property
    def calculate_total(self):
        return (Decimal(self.amount) - self.get_applied_discount()).quantize(Decimal('0.01'))

    def save(self, *args, **kwargs):
        self.clean()
        # calcular amount automáticamente
        self.amount = self.calculate_amount()
        # calcular total usando final_total
        self.sub_total = self.calculate_total
        super().save(*args, **kwargs)

    def clean(self):
        # Validar descuento porcentual entre 1% y 50%
        if self.discount_type == 'percentage':
            if self.discount_amount < 0 or self.discount_amount > 50:
                raise ValidationError({
                    "discount_amount": _("El descuento porcentual debe estar entre 0% y 30%.")
                })

        # Si es monto fijo, no puede superar el amount
        if self.discount_type == 'fixed':
            if self.discount_amount > self.amount:
                raise ValidationError({
                    "discount_amount": _("El descuento fijo no puede ser mayor que el monto base.")
                })
    class Meta:
        db_table = 'payment_order_details'

class PaymentOrderProgram(BaseModel):
    payment_order = models.OneToOneField(PaymentOrder, on_delete=models.PROTECT, related_name="payment_order_program")
    program_type = models.ForeignKey('catalog.Categories', on_delete=models.PROTECT)
    institution = models.ForeignKey('institutions.Institution', on_delete=models.PROTECT)
    country = models.ForeignKey('geography.Countries', on_delete=models.PROTECT)
    city = models.ForeignKey('geography.Cities', on_delete=models.PROTECT)
    program = models.ForeignKey('courses.Course', null=True, blank=True, default=None, on_delete=models.PROTECT)
    intensity = models.ForeignKey('courses.Intensity', null=True, blank=True, default=None, on_delete=models.PROTECT)
    another_program = models.CharField(max_length=255, null=True, blank=True, verbose_name=_('Otro Programa'))
    start_date = models.DateField(verbose_name=_('Fecha de Inicio'))
    end_date = models.DateField(null=True, blank=True, verbose_name=_('Fecha de Final'))
    duration = models.IntegerField(default=0, verbose_name=_('Duracion'))
    duration_type = models.CharField(max_length=1, choices=TYPES_DURATION_CHOICES, default='w',
                                     verbose_name=_('Tipo de Duración'))
    price_week = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'),
                                     verbose_name=_('Precio por semana de la matricula'))
    material_cost = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'),
                                        verbose_name=_('Costo de Material'))
    material_cost_type = models.ForeignKey('courses.TypesCostMaterial', verbose_name=_('Tipo de Costo de Material'), null=True,
                                           blank=True, on_delete=models.PROTECT,
                                           related_name='payment_order_material_cost_type')

    @property
    def tuition_subtotal(self):
        duration = Decimal(self.duration or 0)
        price_week = Decimal(self.price_week or 0)
        return (price_week * duration).quantize(Decimal('0.01'))

    @property
    def total_material(self):
        return Decimal(self.material_cost or 0).quantize(Decimal('0.01'))

    @property
    def total_enrollment(self):
        return (self.tuition_subtotal + self.total_material).quantize(Decimal('0.01'))

    def clean(self):
        nombre = (self.program_type.nombre or '').lower()
        dt = self.duration_type  # 'A' = años, 'S' = semestres, 'w' = semanas

        if nombre == 'idiomas' and dt != 'w':
            raise ValidationError(_('Los programas de idiomas deben tener duración en semanas.'))
        if nombre in ('maestria', 'educacion superior') and dt not in ('S', 'A'):
            raise ValidationError(_('Las maestrías deben tener duración en semestres o años.'))

    class Meta:
        db_table = 'payment_order_program'