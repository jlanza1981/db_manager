from django.db import models
from django.utils.translation import gettext_lazy as _
from core.models import BaseModel, SoftDeletionModel  # añadido SoftDeletionModel
from profiles.models import UserFinancialInformation as ProfilesUserFinancialInformation

VISA_CHOICES = (
    ('si', _('YES')),
    ('no', _('NO'))
)
CHOICES_CARD = (
    ('', _('Select')),
    ('si', _('YES')),
    ('no', _('NO'))
)
OPTIONS_CARD_CHOICES = (
    ('', _('Select')),
    ('A través de mi representante o familiar', _('Through my representative or family')),
    ('A través de una institución ﬁnanciera o prestamista', _('Through a financial institution or lender')),
    ('Ninguna', _('None')),
    ('Personal', _('Personal'))
)
CONTACT_HOURS = (
    ('', _('Select')),
    ('Email', _('Email')),
    ('Llamada Teléfonica', _('Phone Call')),
    ('Whatsapp', _('Whatsapp'))
)
PAY_STUDY_CHOICES = (
    ('', _('Select')),
    ('Ahorros-Personales', _('Personal savings')),
    ('Apoyo familiar', _('Family support')),
    ('Credito', _('Bank credit'))
)
BUDGET_STUDIES_CHOICES = (
    ('', _('Select')),
    ('Hasta US $7,000.00', _('Up to US $7,000.00')),
    ('Desde US $7,000.00 a US $12,000.00', _('From US $7,000.00 to US $12,000.00')),
    ('Desde US $12,000.00 a US $20,000.00', _('From US $12,000.00 to US $20,000.00')),
    ('Desde US $20,000.00 US $25,000.00', _('From US $20,000.00 to US $25,000.00')),
    ('Desde US $25,000.00 o más', _('From US $25,000.00 or more'))
)
# ==== English primary model names ====
class Budget(BaseModel):
    nombre = models.CharField(max_length=100)
    value_anterior = models.CharField(max_length=100)
    def __str__(self):
        return self.nombre
    class Meta:
        db_table = 'presupuestos'
        verbose_name = _('Budget')
        verbose_name_plural = _('Budgets')

class AdministrativeCost(BaseModel):
    institucion = models.ForeignKey('institutions.Institution', on_delete=models.PROTECT, verbose_name=_('Institution'))
    pais = models.ManyToManyField('geography.Country', verbose_name=_('Country'))
    costo = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name=_('LC administrative cost'))
    class Meta:
        db_table = 'institucion_costo_administrativo'
        verbose_name = _('Administrative Cost')
        verbose_name_plural = _('Administrative Costs')

class Promotions(BaseModel):
    nombre = models.CharField(max_length=100, blank=False, unique=True, null=False, verbose_name=_('Nombre de la Promocion'))
    fecha_creacion = models.DateTimeField(auto_now_add=True, editable=False, verbose_name=_('Fecha de Creación'))

    class Meta:
        db_table = 'promociones'
        verbose_name = _('Promocion')
        verbose_name_plural = _('Promociones')

class TypesPromotions(BaseModel):
    nombre = models.CharField(
        max_length=100, blank=False, unique=True, null=False, verbose_name=_('Nombre del Tipo de Promocion'))
    codigo = models.CharField(
        max_length=15, unique=True, null=True, blank=True, verbose_name=_('Codigo'))
    descuento_porc = models.IntegerField(
        null=True,
        blank=True,
        default=0,
        verbose_name=_('Porcentaje de Descuento'))
    descuento_fijo = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        default=0.0,
        verbose_name=_('Monto de Descuento'))
    fecha_inicio = models.DateField(
        null=True, blank=True, verbose_name=_('Fecha de Inicio'))
    fecha_final = models.DateField(
        null=True, blank=True, verbose_name=_('Fecha de Final'))
    activo = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True, editable=False, verbose_name=_('Fecha de Creación'))
    def __str__(self):
        return self.nombre
    class Meta:
        db_table = 'promociones_tipos'
        verbose_name = _('Tipo de Promociones')
        verbose_name_plural = _('Tipos de Promociones')

class PayStudies(BaseModel):
    nombre = models.CharField(max_length=100)
    value_anterior = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'pagar_estudio'

class IntegrationServicePlanDetail(BaseModel):
    precio = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name=_('Price'))
    servicios_lc_integracion = models.ForeignKey('finance.IntegrationServicePlan', on_delete=models.CASCADE, verbose_name=_('Integration Service'))
    ciudad = models.ManyToManyField('geography.City', verbose_name=_('City'))
    class Meta:
        db_table = 'detalle_plan_servicio_integracion'
        verbose_name = _('Integration Service Plan Detail')
        verbose_name_plural = _('Integration Service Plan Details')

class InsuranceProviderCountryPrice(SoftDeletionModel):
    proveedor = models.ForeignKey('services.InsuranceProvider', related_name='proveedor', on_delete=models.PROTECT)
    pais = models.ForeignKey('geography.Country', related_name='proveedor_pais', on_delete=models.PROTECT)
    precio = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name=_('Price'))
    class Meta:
        db_table = 'proveedor_seguros_precios'
        verbose_name = _('Insurance Provider Country Price')
        verbose_name_plural = _('Insurance Provider Country Prices')


class AdministrativeCostType(models.Model):
    nombre = models.CharField(max_length=100, unique=True, verbose_name=_('Cost Type'))
    fecha_creacion = models.DateTimeField(auto_now_add=True, editable=False, verbose_name=_('Created At'))
    activo = models.BooleanField(default=True, verbose_name=_('Active'))
    def __str__(self):
        return self.nombre
    class Meta:
        db_table = 'tipo_costo'
        managed = False  # tabla existente legacy
        verbose_name = _('LC Administrative Cost Type')
        verbose_name_plural = _('LC Administrative Cost Types')


class UserFinancialInformation(ProfilesUserFinancialInformation):
    class Meta:
        proxy = True
        verbose_name = _('User Financial Information (legacy)')
        verbose_name_plural = _('User Financial Informations (legacy)')

class PromotionAdministrativeCost(BaseModel):
    promocion = models.ForeignKey('finance.Promotions', on_delete=models.PROTECT, verbose_name=_('Promotion'))
    pais = models.ManyToManyField('geography.Country', related_name='paises', verbose_name=_('Countries'))
    tipo = models.ManyToManyField('finance.TypesPromotions', related_name='tipos', verbose_name=_('Promotion Types'))
    class Meta:
        db_table = 'promociones_costo_administrativo'
        verbose_name = _('Promotion Administrative Cost')
        verbose_name_plural = _('Promotion Administrative Costs')
# ==== Moved legacy: only class name changed (Recargos -> Surcharge) ====
class Surcharge(BaseModel):
    monto = models.DecimalField(max_digits=10, decimal_places=2, null=False, blank=False, verbose_name=_('Monto'))
    mes = models.JSONField(null=False, blank=False, verbose_name=_('Mes'))
    def __str__(self):
        return str(self.monto)
    class Meta:
        db_table = 'recargos'
        managed = False
        verbose_name = _('Recargo')
        verbose_name_plural = _('Recargos')

# ==== Moved legacy: only class name changed (PlanPago -> PaymentPlan) ====
class HostingPaymentPlan(BaseModel):
    nombre = models.TextField(null=False, blank=False, verbose_name=_('Nombre del Plan'))
    descripcion = models.TextField(null=False, blank=False, verbose_name=_('Descripción del plan'))
    costo = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, null=False, blank=False, verbose_name=_('costo del plan'))
    recargo = models.ForeignKey('finance.Surcharge', on_delete=models.PROTECT, null=False, blank=False, verbose_name=_('informacion de recargo'))
    def __str__(self):
        return self.descripcion
    class Meta:
        db_table = 'planes_pago_alojamiento'
        managed = False
        verbose_name = _('Plan de Pago')
        verbose_name_plural = _('Planes de Pago')

class PaymentPlanHeadquarters(BaseModel):  # PlanPagoSedes
    sede = models.ForeignKey('institutions.Campus', related_name='sede', on_delete=models.PROTECT, verbose_name=_('Sede'))
    nombre = models.TextField(verbose_name=_('Nombre del Plan'))
    tipo = models.ForeignKey('housing.PropertyType', null=True, blank=True, on_delete=models.PROTECT, verbose_name=_('Tipo de Inmueble'))
    descripcion = models.TextField(verbose_name=_('Descripción del plan'))
    costo_semana = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name=_('costo por semana'))
    costo_diario = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name=_('costo por día'))
    costo_reservacion = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name=_('costo por reservacion'))

    class Meta:
        db_table = 'costos_alojamiento_sedes'
        verbose_name = _('Plan de Pago por Sede')
        verbose_name_plural = _('Planes de Pago por Sedes')
        unique_together = ('nombre', 'sede', 'tipo')
        managed = False

PRICE_TYPES = (
    ('I', _('Inscripcion')),
    ('A', _('Alojamientos')),
    ('C', _('Costo Administrativo'))
)
class TypesFixedPricesByHeadquarters(SoftDeletionModel):
    nombre = models.CharField(max_length=500, null=False, blank=False, verbose_name=_('Nombre'))
    tipo = models.CharField(max_length=1, choices=PRICE_TYPES, verbose_name=_('Tipo de Precio Fijo'))

    class Meta:
        db_table = 'tipos_precios_fijos_edes'
        verbose_name = _('Tipo de Precio Fijo por Sede')
        verbose_name_plural = _('Tipos de Precios Fijos por Sedes')
        get_latest_by = 'id'

class FixedPricesByHeadquarters(BaseModel):
    sede = models.ForeignKey('institutions.Campus', related_name='sede_precio_fijo', on_delete=models.PROTECT, verbose_name=_('Sede'))
    descripcion_precio = models.CharField(max_length=100, null=False, blank=False, verbose_name=_('Descripción del Costo'))
    precio = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, null=False, blank=False, verbose_name=_('Precio'))
    descuento = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, null=False, blank=False, verbose_name=_('Descuento'))
    tipo = models.ForeignKey('finance.TypesFixedPricesByHeadquarters', null=True, blank=True, verbose_name=_('Tipo de Precio Fijo'),on_delete=models.PROTECT)

    def __str__(self):
        return self.descripcion_precio

    class Meta:
        db_table = 'precios_fijos_sedes'
        verbose_name = _('Precio Fijo por Sede')
        verbose_name_plural = _('Precios Fijos por Sedes')
        unique_together = ('descripcion_precio', 'sede')

# Nuevo modelo movido desde infrastructure (CostosTipoPromociones)
class AdministrativeCostTypePromotionCost(BaseModel):
    # Campos preservados tal cual el modelo original (solo cambia el nombre de la clase)
    costo_administrativo = models.ForeignKey('finance.PromotionAdministrativeCost', related_name='costo_costo_administrativo', verbose_name=_('Costo Administrativo'), on_delete=models.PROTECT)
    tipo = models.ForeignKey('finance.AdministrativeCostType', related_name='tipo_costo', on_delete=models.PROTECT, verbose_name=_('Tipo de Costo'))
    pais_moneda = models.ForeignKey('geography.Country', null=True, default=None, on_delete=models.PROTECT, verbose_name=_('Pais de la Moneda'))
    costo = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name=_('costo administrativo de LC'))
    class Meta:
        db_table = 'promociones_costo_administrativo_costos'
        managed = False
        verbose_name = _('Administrative Cost Type Promotion Cost')
        verbose_name_plural = _('Administrative Cost Type Promotion Costs')

class SeasonPriceByHeadquarters(BaseModel):
    plan = models.ForeignKey(
        'finance.PaymentPlanHeadquarters',
        default=None,
        on_delete=models.PROTECT,
        verbose_name=_('Plan de Alojamiento'))
    descripcion = models.CharField(
        max_length=100,
        null=False,
        blank=True,
        verbose_name=_('Descripción del Costo'))
    precio = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0.00,
        null=False,
        blank=True,
        verbose_name=_('Precio'))
    fecha_inicio = models.DateField(
        null=True, blank=True, verbose_name=_('Fecha de Inicio'))
    fecha_final = models.DateField(
        null=True, blank=True, verbose_name=_('Fecha de Final'))


    def __str__(self):
        return self.descripcion

    class Meta:
        db_table = 'precios_temporada_sedes'
        verbose_name = _('Precio por temporada por Sede')
        verbose_name_plural = _('Precios  por temporadas por Sedes')

class CorrelativeLetters(BaseModel):
    letra = models.CharField(max_length=1,default='', verbose_name=_('Letra del Correlativo'))
    tabla = models.CharField(max_length=30, null=True, blank=True, verbose_name=_('Tabla del Correlativo'))
    class Meta:
        db_table = 'letras_correlativos'
        verbose_name = _('Letra Correlativa')
        verbose_name_plural = _('Letras Correlativas')

# ==== Legacy Spanish proxy names (compat layer) ====
class PreciosTemporadaSedes(SeasonPriceByHeadquarters):
    class Meta:
        proxy = True
        verbose_name = _('Precio por temporada por Sede (legacy)')
        verbose_name_plural = _('Precios por temporadas por Sedes (legacy)')

class PlanPagoSedes(PaymentPlanHeadquarters):
    class Meta:
        proxy = True
        verbose_name = _('Plan de Pago por Sede (legacy)')
        verbose_name_plural = _('Planes de Pago por Sedes (legacy)')

class LetrasCorrelativos(CorrelativeLetters):
    class Meta:
        proxy = True
        verbose_name = _('Letra Correlativa (legacy)')
        verbose_name_plural = _('Letras Correlativas (legacy)')

class PagarEstudio(PayStudies):
    class Meta:
        proxy = True
        verbose_name = _('Pagar Estudio (legacy)')
        verbose_name_plural = _('Pagar Estudios (legacy)')
class Promociones(Promotions):
    class Meta:
        proxy = True
        verbose_name = _('Promocion (legacy)')
        verbose_name_plural = _('Promociones (legacy)')

class Presupuestos(Budget):
    class Meta:
        proxy = True
        verbose_name = _('Presupuesto (legacy)')
        verbose_name_plural = _('Presupuestos (legacy)')
class CostoAdministrativo(AdministrativeCost):
    class Meta:
        proxy = True
        verbose_name = _('Costo Administrativo (legacy)')
        verbose_name_plural = _('Costos Administrativos (legacy)')
class TiposPromociones(TypesPromotions):
    class Meta:
        proxy = True
        verbose_name = _('Tipo de Promocion (legacy)')
        verbose_name_plural = _('Tipos de Promociones (legacy)')

class DetallePlanServicioIntegracion(IntegrationServicePlanDetail):
    class Meta:
        proxy = True
        verbose_name = _('Detalle plan servicio integracion (legacy)')
        verbose_name_plural = _('Detalle planes servicio integracion (legacy)')

class ProveedorPaises(InsuranceProviderCountryPrice):
    class Meta:
        proxy = True
        verbose_name = _('Proveedor seguro precio país (legacy)')
        verbose_name_plural = _('Proveedor seguros precios país (legacy)')
class UsuarioInformacionFinanciera(UserFinancialInformation):
    class Meta:
        proxy = True
        verbose_name = _('Información Financiera Usuario (legacy)')
        verbose_name_plural = _('Informaciones Financiera Usuario (legacy)')
class CostoAdministrativoPromociones(PromotionAdministrativeCost):
    class Meta:
        proxy = True
        verbose_name = _('Promoción costo administrativo (legacy)')
        verbose_name_plural = _('Promociones costo administrativo (legacy)')
class TipoCostoAdministrativoLC(AdministrativeCostType):
    class Meta:
        proxy = True
        verbose_name = _('Tipo de costo administrativo LC (legacy)')
        verbose_name_plural = _('Tipos de costo administrativo LC (legacy)')
# Proxy legacy para CostosTipoPromociones
class CostosTipoPromociones(AdministrativeCostTypePromotionCost):
    class Meta:
        proxy = True
        verbose_name = _('Promocion tipo de costo administrativo (legacy)')
        verbose_name_plural = _('Promociones tipo de  costo administrativo (legacy)')

