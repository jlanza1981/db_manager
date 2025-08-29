from django.db import models
from django.utils.translation import gettext_lazy as _
from django.utils import timezone
from core.models import BaseModel

# Modelos de cotizaciones (clases en inglés, campos legacy) managed=False

ESTADOS_COT = (
    ('A', _('Venta Total')),
    ('R', _('Rechazada')),
    ('P', _('Venta Pendiente')),
    ('E', _('Venta Reservada')),
    ('B', _('Inscripción Pagada')),
    ('I', _('Reserva Pendiente')),
    ('C', _('Venta Concretada')),
    ('S', _('Venta Asignada al Asesor')),
    ('M', _('Pago de Matricula')),
    ('F', _('Pago de Booking Fee')),
    ('J', _('Inscripción y Booking Fee')),
    ('L', _('Costo, Inscripción, Matricula y Booking Fee')),
    ('H', _('Inscripción, Matricula y Booking Fee')),
    ('T', _('Matricula y Booking Fee')),
    ('Q', _('Costo Administrativo, Inscripción y Matricula')),
    ('U', _('Abono de Matricula y adicionales')),
    ('V', _('Vencida')),
)
ESTADOS_OPORTUNIDAD = (
    ('S', _('Asignado')),
    ('P', _('Pendiente')),
    ('C', _('Cerrado')),
)

class Quotation(BaseModel):
    fecha_creacion = models.DateTimeField(default=timezone.now)
    estatus = models.CharField(max_length=1, choices=ESTADOS_COT, default='P', verbose_name=_('Estatus'))
    estado_oportunidad = models.CharField(max_length=1, choices=ESTADOS_OPORTUNIDAD, default='P', verbose_name=_('Estado en la oportunidad'))
    usuario = models.ForeignKey('core.User', on_delete=models.CASCADE)
    asesor = models.ForeignKey('core.User', on_delete=models.SET_NULL, related_name='asesor', null=True)
    cerrada = models.BooleanField(default=False)
    archivo = models.FileField(max_length=200, null=True, blank=True, upload_to='cotizaciones', verbose_name=_('PDF'))
    por_pagar = models.BooleanField(default=False)
    fecha_vencimiento = models.DateTimeField(auto_now_add=False, editable=True, blank=True, null=True, verbose_name=_('Fecha de Vencimiento'))
    fecha_link = models.DateField(null=True, blank=True, default=timezone.now, verbose_name=_('Fecha de envío del link'))
    class Meta:
        db_table = 'cotizaciones'
        managed = False
        verbose_name = _('Cotizacion')
        verbose_name_plural = _('Cotizaciones')

class QuotationCampusCourse(BaseModel):
    cotizacion = models.ForeignKey('quotations.Quotation', on_delete=models.CASCADE)
    curso_sede = models.ForeignKey('courses.CampusCourse', null=True, on_delete=models.CASCADE)
    programa_sede = models.ForeignKey('courses.CampusPrograms', null=True, default=None, on_delete=models.CASCADE)
    intensidad = models.ForeignKey('courses.Intensity', null=True, default=None, on_delete=models.CASCADE)
    tipo_costo = models.ForeignKey('finance.AdministrativeCostType', related_name='tipo_costo_cotizacion', verbose_name=_('Tipo de Costo'), null=True, on_delete=models.CASCADE)
    promocode = models.CharField(max_length=15, null=True, blank=True, verbose_name=_('Promocode'))
    costo_administrativo = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_('Costo Administrativos'))
    monto_inscripcion = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_('Monto de inscripción'))
    descuento_inscripcion = models.IntegerField(default=0, verbose_name=_('Descuento Inscripción'))
    matricula_inst = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_('matricula de la institucion'))
    descuento_lc = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_('descuento en matricula en %'))
    descuento_lc_fijo = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_('descuento en matricula en monto'))
    matricula_lc = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_('matricula con descuento lc'))
    tipos_alojamiento = models.CharField(max_length=1, default='T', verbose_name=_('Tipo de alojamiento'))
    fecha_inicio_alojamiento = models.DateTimeField(auto_now_add=False, editable=True, blank=True, null=True, verbose_name=_('Fecha de Inicio'))
    fecha_fin_alojamiento = models.DateTimeField(auto_now_add=False, editable=True, blank=True, null=True, verbose_name=_('Fecha de Finalizacion'))
    dias_extra = models.IntegerField(default=0, verbose_name=_('Dias Extra'))
    plan_sede = models.ForeignKey('finance.PaymentPlanHeadquarters', null=True, blank=True, on_delete=models.SET_NULL)
    nombre_plan_sede = models.TextField(default='', verbose_name=_('Nombre del Plan'))
    monto_alojamiento = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_('Monto de Alojamiento'))
    diario_alojamiento = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_('Precio Diario Alojamiento'))
    semanal_alojamiento = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_('Precio Semanal Alojamiento'))
    monto_reservacion = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_('Monto de reservacion'))
    recargo_temporada = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_('Recargo por Temporada'))
    semanas_alojamiento = models.IntegerField(blank=True, null=True, default=0, verbose_name=_('Semanas de Alojamiento'))
    seguro = models.ForeignKey('finance.InsuranceProviderCountryPrice', null=True, blank=True, on_delete=models.SET_NULL)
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
    tipo_costo_material = models.ForeignKey('courses.TypesCostMaterial', related_name='tipo_costo_material_cotizacion', verbose_name=_('Tipo de Costo'), null=True, on_delete=models.SET_NULL)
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
        managed = False
        verbose_name = _('Cotización curso sede')
        verbose_name_plural = _('Cotizaciones curso sede')

TIPOS_DURACION = (
    ('A', _('Año(s)')),
    ('S', _('Semestres')),
    ('w', _('Semanas')),
)
class QuotationExtension(BaseModel):
    cotizacion_curso = models.ForeignKey('quotations.QuotationCampusCourse', null=True, on_delete=models.PROTECT)
    fecha_inicio = models.DateField(null=True, blank=True, verbose_name=_('Fecha de Inicio'))
    fecha_final = models.DateField(null=True, blank=True, verbose_name=_('Fecha de Final'))
    precio_semana = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, default=0.0, verbose_name=_('Precio por Semana'))
    duracion = models.IntegerField(null=True, blank=True, default=0, verbose_name=_('Porcentaje de Descuento'))
    tipo_duracion = models.CharField(max_length=1, choices=TIPOS_DURACION, default='w', null=True, verbose_name=_('Tipo de Duración'))
    total = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, default=0.0, verbose_name=_('Monto de la Extension'))
    class Meta:
        db_table = 'cotizacion_extensiones'
        managed = False
        verbose_name = _('Extensión de la Cotización')
        verbose_name_plural = _('Extensiones de las Cotizaciones')

TIPOS_ABONO = (
    ('M', _('Matricula')),
    ('H', _('Home Stay')),
)
class QuotationCredit(BaseModel):
    cotizacion_curso = models.ForeignKey('quotations.QuotationCampusCourse', null=True, on_delete=models.PROTECT)
    monto_abono = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, default=0.0, verbose_name=_('Monto de la Extension'))
    tipo_abono = models.CharField(max_length=1, choices=TIPOS_ABONO, default='M', null=True, verbose_name=_('Tipo de Abono'))
    class Meta:
        db_table = 'cotizacion_abonos'
        managed = False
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
    cotizacion = models.ForeignKey('quotations.Quotation', on_delete=models.CASCADE)
    curso_sede = models.ForeignKey('quotations.QuotationCampusCourse', null=True, on_delete=models.CASCADE)
    programa_sede = models.ForeignKey('courses.CampusPrograms', null=True, default=None, on_delete=models.CASCADE)
    intensidad = models.ForeignKey('courses.Intensity', null=True, default=None, on_delete=models.CASCADE)
    nombre_descuento = models.TextField(null=False, blank=False, default="", verbose_name=_('Nombre del Servicio'))
    costo_original = models.DecimalField(max_digits=10,decimal_places=2,null=False,blank=False,default=0,verbose_name=_('Costo Administrativos'))
    descuento_porc = models.DecimalField(max_digits=10,decimal_places=2,null=False,blank=False,default=0,verbose_name=_('descuento en %'))
    descuento_fijo = models.DecimalField(max_digits=10,decimal_places=2,null=False,blank=False,default=0,verbose_name=_('descuento en monto'))

    class Meta:
        db_table = 'cotizacion_descuentos_costos'
        verbose_name = _('Descuento Costo Administrativo de la Cotización')
        verbose_name_plural = _('Descuentos Costo Administrativo de las Cotizaciones')

class QuotesSurcharges(BaseModel):
    cotizacion = models.ForeignKey('quotations.Quotation', on_delete=models.CASCADE)
    curso_sede = models.ForeignKey('quotations.QuotationCampusCourse', null=True, on_delete=models.CASCADE)
    programa_sede = models.ForeignKey('courses.CampusPrograms', null=True, default=None, on_delete=models.CASCADE)
    intensidad = models.ForeignKey('courses.Intensity', null=True, default=None,on_delete=models.CASCADE)
    recargo = models.ForeignKey('finance.SeasonPriceByHeadquarters', blank=True, null=True, on_delete=models.SET_NULL)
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
# Aliases legacy
Cotizaciones = Quotation
CotizacionCursosSedes = QuotationCampusCourse
ExtensionCotizacion = QuotationExtension
AbonosCotizacion = QuotationCredit
CotizacionAjusteFechasInicio = QuotationAdjustmentDatesStart
CotizacionDescuentosCostoAdministrativo = QuotationsDiscountsCostAdministrative
CotizacionRecargos = QuotesSurcharges