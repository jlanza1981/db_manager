from django.db import models
from django.utils.translation import gettext_lazy as _
from django.utils import timezone
from core.models import BaseModel
from share.choices.choices import ONLINE_FORM_CHOICES
from share.choices.courses import TYPES_DURATION_CHOICES
from share.choices.quotations import QUOTE_CREDIT_TYPES
from share.pathAndRename import path_and_rename


def file_upload_to(instance, filename):
    return path_and_rename('planillas_online', filename)
def inscription_upload_to(instance, filename):
    return path_and_rename('planillas_lc', filename)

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
    planilla = models.ForeignKey('payment_orders.OnlineRegistrationForm', null=True, on_delete=models.PROTECT, related_name='online_registration_form_extension_form')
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
    planilla = models.ForeignKey('payment_orders.OnlineRegistrationForm', null=True, on_delete=models.PROTECT, related_name='online_registration_form_credit_form')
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
