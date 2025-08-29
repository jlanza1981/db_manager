import datetime

from django.db import models
from django.utils.translation import gettext_lazy as _
from django.utils import timezone
from core.models import BaseModel
from share.choices.courses import TYPES_DURATION_CHOICES
from share.choices.quotations import QUOTE_STATUS_CHOICES, OPPORTUNITY_STATE_CHOICES, STATUS_EXTERNAL_QUOTATION_CHOICES, \
    QUOTE_CREDIT_TYPES, ACCOMMODATION_TYPE_CHOICES
from share.pathAndRename import path_and_rename


def external_quotes_upload_to(instance, filename):
    return path_and_rename('cotizaciones_externas', filename)
def quotes_upload_to(instance, filename):
    return path_and_rename('cotizaciones', filename)

class OldQuotesManager(models.Manager):
    """Manager que filtra cotizaciones mayores a 7 dias desde la fecha actual """

    def get_queryset(self):
        date_seven_days = timezone.now() - datetime.timedelta(days=7)
        return super().get_queryset().filter(fecha_creacion__lt=date_seven_days)

class Quotation(BaseModel):
    fecha_creacion = models.DateTimeField(default=timezone.now)
    estatus = models.CharField(max_length=1, choices=QUOTE_STATUS_CHOICES, default='P', verbose_name=_('Estatus'))
    estado_oportunidad = models.CharField(max_length=1, choices=OPPORTUNITY_STATE_CHOICES, default='P', verbose_name=_('Estado en la oportunidad'))
    usuario = models.ForeignKey('core.User', on_delete=models.PROTECT, related_name='quotation_user', verbose_name=_('Usuario'))
    asesor = models.ForeignKey('core.User', on_delete=models.PROTECT, null=True, related_name='quotation_advisor', verbose_name=_('Asesor'))
    cerrada = models.BooleanField(default=False)
    archivo = models.FileField(max_length=200, null=True, blank=True, upload_to=quotes_upload_to, verbose_name=_('PDF'))
    por_pagar = models.BooleanField(default=False)
    fecha_vencimiento = models.DateTimeField(auto_now_add=False, editable=True, blank=True, null=True, verbose_name=_('Fecha de Vencimiento'))
    fecha_link = models.DateField(null=True, blank=True, default=timezone.now, verbose_name=_('Fecha de envío del link'))

    objects = models.Manager()
    Old = OldQuotesManager()

    class Meta:
        db_table = 'cotizaciones'
        verbose_name = _('Cotizacion')
        verbose_name_plural = _('Cotizaciones')

class QuotationCampusCourse(BaseModel):
    cotizacion = models.ForeignKey('quotations.Quotation', on_delete=models.PROTECT, related_name='quotation_campus_course_quotation')
    curso_sede = models.ForeignKey('courses.CampusCourse', null=True, on_delete=models.PROTECT, related_name='quotation_campus_course_campus_course')
    programa_sede = models.ForeignKey('courses.CampusPrograms', null=True, default=None, on_delete=models.PROTECT, related_name='quotation_campus_course_campus_program')
    intensidad = models.ForeignKey('courses.Intensity', null=True, default=None, on_delete=models.PROTECT, related_name='quotation_campus_course_intensity')
    tipo_costo = models.ForeignKey('finance.AdministrativeCostType', verbose_name=_('Tipo de Costo'), null=True, on_delete=models.PROTECT, related_name='quotation_campus_course_cost_type')
    promocode = models.CharField(max_length=15, null=True, blank=True, verbose_name=_('Promocode'))
    costo_administrativo = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_('Costo Administrativos'))
    monto_inscripcion = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_('Monto de inscripción'))
    descuento_inscripcion = models.IntegerField(default=0, verbose_name=_('Descuento Inscripción'))
    matricula_inst = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_('matricula de la institucion'))
    descuento_lc = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_('descuento en matricula en %'))
    descuento_lc_fijo = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_('descuento en matricula en monto'))
    matricula_lc = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_('matricula con descuento lc'))
    tipos_alojamiento = models.CharField(max_length=1, default='T', choices=ACCOMMODATION_TYPE_CHOICES, verbose_name=_('Tipo de alojamiento'))
    fecha_inicio_alojamiento = models.DateTimeField(auto_now_add=False, editable=True, blank=True, null=True, verbose_name=_('Fecha de Inicio'))
    fecha_fin_alojamiento = models.DateTimeField(auto_now_add=False, editable=True, blank=True, null=True, verbose_name=_('Fecha de Finalizacion'))
    dias_extra = models.IntegerField(default=0, verbose_name=_('Dias Extra'))
    plan_sede = models.ForeignKey('finance.PaymentPlanHeadquarters', null=True, blank=True, on_delete=models.PROTECT, verbose_name=_('Plan de Alojamiento'), related_name='quotation_campus_course_payment_plan')
    nombre_plan_sede = models.TextField(default='', verbose_name=_('Nombre del Plan'))
    monto_alojamiento = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_('Monto de Alojamiento'))
    diario_alojamiento = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_('Precio Diario Alojamiento'))
    semanal_alojamiento = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_('Precio Semanal Alojamiento'))
    monto_reservacion = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_('Monto de reservacion'))
    recargo_temporada = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_('Recargo por Temporada'))
    semanas_alojamiento = models.IntegerField(blank=True, null=True, default=0, verbose_name=_('Semanas de Alojamiento'))
    seguro = models.ForeignKey('finance.InsuranceProviderCountryPrice', null=True, blank=True, on_delete=models.PROTECT, verbose_name=_('Seguro'), related_name='quotation_campus_course_insurance')
    precio_seguro = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_('Precio del Seguro'))
    fecha_inicio = models.DateTimeField(auto_now_add=False, editable=True, blank=True, null=True, verbose_name=_('Fecha de Inicio'))
    fecha_fin = models.DateTimeField(auto_now_add=False, editable=True, blank=True, null=True, verbose_name=_('Fecha de Finalizacion'))
    cantidad_semanas = models.IntegerField(blank=True, null=True, default=0, verbose_name=_('Semanas'))
    rango1 = models.IntegerField(default=0, null=True, verbose_name=_('Rango Semana 1'))
    rango2 = models.CharField(max_length=2, default='', null=True, verbose_name=_('Rango Semana 2'))
    fecha_college = models.CharField(max_length=50, default='', blank=True, null=True, verbose_name=_('Fecha College'))
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_('total cotizacion'))
    por_pagar = models.BooleanField(default=False)
    tiene_descuento_costo = models.BooleanField(default=False)
    tiene_descuento_inscripcion = models.BooleanField(default=False)
    tiene_descuento_matricula = models.BooleanField(default=False)
    tiene_descuento_fee = models.BooleanField(default=False)
    costo_material = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, default=0, verbose_name=_('Costo de Material'))
    tipo_costo_material = models.ForeignKey('courses.TypesCostMaterial', verbose_name=_('Tipo de Costo'), null=True, on_delete=models.PROTECT, related_name='quotation_campus_course_cost_material_type')
    moneda_costo_administrativo = models.CharField(max_length=10, null=True, blank=True, default='', verbose_name=_('Moneda del Costo Administrativo'))
    descuento_porc_costo = models.IntegerField(null=True, blank=True, default=0, verbose_name=_('Porcentaje de Descuento Registro'))
    descuento_fijo_costo = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, default=0.0, verbose_name=_('Monto de Descuento Registro'))
    descuento_porc_inscripcion = models.IntegerField(null=True, blank=True, default=0, verbose_name=_('Porcentaje de Descuento Inscripción'))
    descuento_fijo_inscripcion = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, default=0.0, verbose_name=_('Monto de Descuento Inscripción'))
    descuento_porc_fee = models.IntegerField(null=True, blank=True, default=0, verbose_name=_('Porcentaje de Descuento Fee Alojamiento'))
    descuento_fijo_fee = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, default=0.0, verbose_name=_('Monto de Descuento Fee Alojamiento'))
    precio_semana = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, default=0.0, verbose_name=_('Precio de la Matricula'))

    class Meta:
        db_table = 'cotizacion_cursos_sedes'
        verbose_name = _('Cotización curso sede')
        verbose_name_plural = _('Cotizaciones curso sede')


class QuotationExtension(BaseModel):
    cotizacion_curso = models.ForeignKey('quotations.QuotationCampusCourse', null=True, on_delete=models.PROTECT, related_name='extension_quotation_campus_course')
    fecha_inicio = models.DateField(null=True, blank=True, verbose_name=_('Fecha de Inicio'))
    fecha_final = models.DateField(null=True, blank=True, verbose_name=_('Fecha de Final'))
    precio_semana = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, default=0.0, verbose_name=_('Precio por Semana'))
    duracion = models.IntegerField(null=True, blank=True, default=0, verbose_name=_('Porcentaje de Descuento'))
    tipo_duracion = models.CharField(max_length=1, choices=TYPES_DURATION_CHOICES, default='w', null=True, verbose_name=_('Tipo de Duración'))
    total = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, default=0.0, verbose_name=_('Monto de la Extension'))

    class Meta:
        db_table = 'cotizacion_extensiones'
        verbose_name = _('Extensión de la Cotización')
        verbose_name_plural = _('Extensiones de las Cotizaciones')

class QuotationCredit(BaseModel):
    cotizacion_curso = models.ForeignKey('quotations.QuotationCampusCourse', null=True, on_delete=models.PROTECT, related_name='credit_quotation_campus_course')
    monto_abono = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, default=0.0, verbose_name=_('Monto de la Extension'))
    tipo_abono = models.CharField(max_length=1, choices=QUOTE_CREDIT_TYPES, default='M', null=True, verbose_name=_('Tipo de Abono'))

    class Meta:
        db_table = 'cotizacion_abonos'
        verbose_name = _('Abono de la Cotización')
        verbose_name_plural = _('Abonos de las Cotizaciones')

class QuotationAdjustmentDatesStart(BaseModel):
    cotizacion_curso = models.ForeignKey('quotations.QuotationCampusCourse', null=True, on_delete=models.PROTECT)
    fecha_inicio = models.DateField(auto_now_add=False, editable=True, blank=True, null=True, verbose_name=_('Fecha de Inicio'))
    fecha_fin = models.DateField(auto_now_add=False, editable=True, blank=True, null=True, verbose_name=_('Fecha de Finalizacion'))
    cantidad_semanas = models.IntegerField(blank=True, null=True, default=0, verbose_name=_('Semanas'))

    class Meta:
        db_table = 'cotizacion_fechas_inicio'
        verbose_name = _('Nueva fecha de inicio de la Cotización')
        verbose_name_plural = _('Nuevas fechas de inicio de las Cotizaciones')

class QuotationsDiscountsCostAdministrative(BaseModel):
    cotizacion = models.ForeignKey('quotations.Quotation', on_delete=models.PROTECT, related_name='quotes_discounts_costs_quotation')
    curso_sede = models.ForeignKey('quotations.QuotationCampusCourse', null=True, on_delete=models.PROTECT, related_name='quotes_discounts_costs_campus_course')
    programa_sede = models.ForeignKey('courses.CampusPrograms', null=True, default=None, on_delete=models.PROTECT, related_name='quotes_discounts_costs_campus_program')
    intensidad = models.ForeignKey('courses.Intensity', null=True, default=None, on_delete=models.PROTECT, related_name='quotes_discounts_costs_intensity')
    nombre_descuento = models.TextField(null=False, blank=False, default="", verbose_name=_('Nombre del Servicio'))
    costo_original = models.DecimalField(max_digits=10,decimal_places=2,null=False,blank=False,default=0,verbose_name=_('Costo Administrativos'))
    descuento_porc = models.DecimalField(max_digits=10,decimal_places=2,null=False,blank=False,default=0,verbose_name=_('descuento en %'))
    descuento_fijo = models.DecimalField(max_digits=10,decimal_places=2,null=False,blank=False,default=0,verbose_name=_('descuento en monto'))

    class Meta:
        db_table = 'cotizacion_descuentos_costos'
        verbose_name = _('Descuento Costo Administrativo de la Cotización')
        verbose_name_plural = _('Descuentos Costo Administrativo de las Cotizaciones')

class QuotesSurcharges(BaseModel):
    cotizacion = models.ForeignKey('quotations.Quotation', on_delete=models.PROTECT, related_name='quotes_surcharges_quotation')
    curso_sede = models.ForeignKey('quotations.QuotationCampusCourse', null=True, on_delete=models.PROTECT, related_name='quotes_surcharges_campus_course')
    programa_sede = models.ForeignKey('courses.CampusPrograms', null=True, default=None, on_delete=models.PROTECT, related_name='quotes_surcharges_campus_program')
    intensidad = models.ForeignKey('courses.Intensity', null=True, default=None,on_delete=models.PROTECT, related_name='quotes_surcharges_intensity')
    recargo = models.ForeignKey('finance.SeasonPriceByHeadquarters', blank=True, null=True, on_delete=models.PROTECT, related_name='quotes_surcharges_season_price')
    nombre_recargo = models.TextField(null=False, blank=False, default="", verbose_name=_('Nombre del Servicio'))
    semanas = models.IntegerField(blank=True, null=True, default=0, verbose_name=_('Semanas Recargo'))
    monto_semanal = models.DecimalField(max_digits=10,decimal_places=2,null=False,blank=False,default=0,verbose_name=_('Precio Semanal'))
    dias = models.IntegerField(	blank=True, null=True, default=0, verbose_name=_('Dias Recargo'))
    monto_diario = models.DecimalField(max_digits=10,decimal_places=2,null=False,blank=False,default=0,verbose_name=_('Precio Diario'))
    total_semanal = models.DecimalField(max_digits=10,decimal_places=2,null=False,blank=False,default=0,verbose_name=_('Total por Semana'))
    total_diario = models.DecimalField(max_digits=10,decimal_places=2,null=False,blank=False,default=0,verbose_name=_('Total por Dia'))

    class Meta:
        db_table = 'cotizacion_regargos'
        verbose_name = _('Recargo de la Cotización')
        verbose_name_plural = _('Recargos de las Cotizaciones')

class ExternalQuotation(BaseModel):
    estudiante = models.ForeignKey('core.User', related_name='external_quote_student', on_delete=models.PROTECT)
    asesor = models.ForeignKey('core.User', related_name='external_quote_advisor', on_delete=models.PROTECT)
    oportunidad = models.ForeignKey('crm.Opportunity', null=True, on_delete=models.PROTECT, related_name='external_quote_opportunity')
    archivo = models.FileField(max_length=200, null=True, blank=True, upload_to=external_quotes_upload_to)
    correlativo = models.ForeignKey('finance.CorrelativeLetters', null=True, default=4, related_name='external_quote_correlative', on_delete=models.PROTECT)
    institucion = models.ForeignKey('institutions.Institution', null=True, on_delete=models.PROTECT, related_name='external_quote_institution')
    monto = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, default=0.0)
    programa = models.CharField(max_length=255, null=True, blank=True)
    precio_semana = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, default=0.0)
    cantidad_semanas = models.IntegerField(blank=True, null=True, default=0)
    estatus = models.CharField(max_length=1, choices=STATUS_EXTERNAL_QUOTATION_CHOICES, default='P')

    class Meta:
        db_table = 'cotizaciones_externas'
        verbose_name = _('Cotización Externa')
        verbose_name_plural = _('Cotizaciones Externas')