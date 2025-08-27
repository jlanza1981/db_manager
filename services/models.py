from django.db import models
from django.utils.translation import gettext_lazy as _
from django.utils.text import slugify

from core.models import SoftDeletionModel, BaseModel
from institutions.models import HeadquartersServicePrice
from media.models import Multimedia
from share.pathAndRename import path_and_rename

GROUP_CHOICES = (
    ('ASESORIA', _('ASESORIA')),
    ('SEGURO MÉDICO', _('SEGURO MÉDICO')),
    ('ALOJAMIENTO', _('ALOJAMIENTO')),
    ('PROCESOS DE VISA', _('PROCESOS DE VISA')),
    ('INTEGRACIÓN', _('INTEGRACIÓN')),
    ('GENERAL', _('GENERAL')),
    ('INMIGRACION', _('INMIGRACION')),
    ('GIMNASIO', _('GIMNASIO')),
    ('CARTA DE CUSTODIA', _('CARTA DE CUSTODIA')),
    ('MENSAJERIA', _('MENSAJERIA')),
)
STATUS = (
    ('A', _('Active')),
    ('I', _('Inactive'))
)
# Función upload
def upload_to(instance, filename):
    return path_and_rename('servicios', filename)

# ---------------------------------------------------------------------------
# Modelos (clase) en inglés, verbose_name en español (tablas legacy)
# ---------------------------------------------------------------------------
class ServiceType(BaseModel):
    nombre = models.CharField(
        max_length=100,
        null=False,
        blank=False,
        unique=True,
        verbose_name=_('Nombre de Sección'))

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'tipo_servicio'
        verbose_name = _('Tipo de Servicio')
        verbose_name_plural = _('Tipos de Servicios')
        managed = False


class FacilityBenefits(SoftDeletionModel):
    tipo_servicio = models.ManyToManyField(ServiceType, verbose_name=_('Tipo de Servicio'))
    archivo = models.FileField(null=True, blank=True, upload_to=upload_to, verbose_name=_('Archivo'))
    descripcion = models.TextField(null=False, blank=False, verbose_name=_('Descripción'), default='')

    def __str__(self):
        return self.descripcion

    class Meta:
        db_table = 'servicios'
        verbose_name = _('Servicio')
        verbose_name_plural = _('Servicios')
        managed = False


class CompanyServices(BaseModel):
    nombre = models.CharField(max_length=200, verbose_name=_('Nombre del Servicio'))
    url = models.SlugField(max_length=250, null=False, blank=False)
    icono = models.ForeignKey(Multimedia, related_name='icono', verbose_name=_('Icono'), on_delete=models.CASCADE)
    imagen_inicial = models.ForeignKey(Multimedia, null=True, blank=True, related_name='imagen_inicial', verbose_name=_('imagen'), on_delete=models.CASCADE)
    grupo = models.CharField(max_length=30, choices=GROUP_CHOICES, default='', null=True, blank=True, verbose_name=_('Grupo'))

    def save(self, *args, **kwargs):
        self.url = slugify(self.nombre)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'servicios_lc'
        verbose_name = _('Servicio_lc')
        verbose_name_plural = _('Servicios_lc')
        managed = False

class CountryService(BaseModel):
    pais = models.ManyToManyField('geography.Countries')
    descripcion = models.TextField(verbose_name=_('Description'))
    precio = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name=_('Service Cost (CAD)'))
    posicion = models.PositiveIntegerField(default=1, verbose_name=_('Position'))
    publicado = models.BooleanField(default=False, verbose_name=_('Published'))
    servicios_lc = models.ForeignKey('services.CompanyServices', on_delete=models.PROTECT, verbose_name=_('Service Type'))
    multimedia = models.ManyToManyField('media.Multimedia')
    posee_planes = models.BooleanField(default=False, verbose_name=_('Has Plans'))
    url_video = models.URLField(max_length=300, null=True, blank=True, default='', verbose_name=_('YouTube video URL'))
    class Meta:
        db_table = 'servicios_lc_pais'
        verbose_name = _('LC Service by Country')
        verbose_name_plural = _('LC Services by Country')


class IntegrationServicePlan(BaseModel):
    servicios_lc_pais = models.ForeignKey('services.CountryService', on_delete=models.PROTECT, verbose_name=_('Integration Service'))
    nombre_plan = models.CharField(max_length=100, unique=True, default='', verbose_name=_('Plan Name'))
    numero_plan = models.CharField(max_length=20, null=True, blank=True, default='', verbose_name=_('Plan Number'))
    descripcion_plan = models.TextField(verbose_name=_('Description'))
    imagen = models.ForeignKey('media.Multimedia', related_name='integracion_imagen', null=True, blank=True, on_delete=models.SET_NULL)
    catalogo = models.ForeignKey('media.Multimedia', related_name='integracion_catalogo', null=True, blank=True, on_delete=models.SET_NULL)
    estatus = models.CharField(max_length=1, choices=STATUS, default='A', verbose_name=_('Status'))
    publicado = models.BooleanField(default=False, verbose_name=_('Published'))

    class Meta:
        db_table = 'planes_servicio_integracion'
        verbose_name = _('Plan de servicio de integracion')
        verbose_name_plural = _('Planes de servicio de integracion')

class InsuranceProvider(BaseModel):
    nombre = models.CharField(max_length=200, verbose_name=_('Company Name'))
    descripcion = models.TextField(verbose_name=_('Description'))
    logo = models.FileField(max_length=200, upload_to='proveedor_seguros', verbose_name=_('Logo'))
    url = models.SlugField(max_length=250)
    multimedia = models.ManyToManyField('media.Multimedia')
    pais = models.ManyToManyField('geography.Countries', through='finance.InsuranceProviderCountryPrice')
    activo = models.BooleanField(default=True, verbose_name=_('Active'))
    servicio = models.ForeignKey('services.CompanyServices', on_delete=models.CASCADE)

    def __str__(self):
        return self.nombre

    def save(self, *args, **kwargs):
        self.url = slugify(self.nombre)
        super().save(*args, **kwargs)

    class Meta:
        db_table = 'proveedor_seguros'
        verbose_name = _('Proveedor de seguro')
        verbose_name_plural = _('Proveedores de seguros')

class QuotationService(BaseModel):
    cotizacion = models.ForeignKey('quotations.Cotizaciones', on_delete=models.CASCADE, verbose_name=_('Cotización'))
    curso_sede = models.ForeignKey('courses.CampusCourse', null=True, on_delete=models.CASCADE, verbose_name=_('Curso Sede'))
    programa_sede = models.ForeignKey('courses.CampusPrograms', null=True, default=None, on_delete=models.CASCADE, verbose_name=_('Programa Sede'))
    intensidad = models.ForeignKey('courses.Intensity', null=True, default=None, on_delete=models.CASCADE, verbose_name=_('Intensidad'))
    servicio_lc = models.ForeignKey(
        'finance.DetallePlanServicioIntegracion', blank=True, null=True, related_name='servicio_lc', on_delete=models.SET_NULL, verbose_name=_('Detalle Plan Integración'))
    servicio_sede = models.ForeignKey(
        HeadquartersServicePrice, blank=True, null=True, related_name='servicio_sede', on_delete=models.SET_NULL, verbose_name=_('Precio Servicio Sede'))
    nombre_servicio_sede = models.TextField(null=False, blank=False, default="", verbose_name=_('Nombre del Servicio'))
    monto = models.DecimalField(max_digits=10, decimal_places=2, null=False, blank=False, default=0, verbose_name=_('Monto del Servicio'))

    class Meta:
        db_table = 'cotizacion_servicios'
        verbose_name = _('Servicios de la Cotización')
        verbose_name_plural = _('Servicios de las Cotizaciones')
        managed = False


# Aliases legacy para compatibilidad (nombres anteriores en español)
TipoServicio = ServiceType
ServiciosAlojamiento = FacilityBenefits
ServiciosLC = CompanyServices
PreciosServiciosSedes = HeadquartersServicePrice
CotizacionServicios = QuotationService

__all__ = [
    'ServiceType','FacilityBenefits','CompanyServices','HeadquartersServicePrice','QuotationService',
    'TipoServicio','ServiciosAlojamiento','ServiciosLC','PreciosServiciosSedes','CotizacionServicios'
]
