from django.db import models
from django.utils.translation import gettext_lazy as _
from core.models import BaseModel, SoftDeletionModel
from share.choices.finance import PRICE_TYPES
from django.utils import timezone

# Para compatibilidad con migraciones desde LC (Django 2.2)
try:
    from django.db.models import JSONField
except ImportError:
    from django.contrib.postgres.fields import JSONField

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
    institucion = models.ForeignKey('institutions.Institution', on_delete=models.PROTECT, verbose_name=_('Institution'), related_name='administrative_cost_institution')
    pais = models.ManyToManyField('geography.Countries', verbose_name=_('Country'))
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
    nombre = models.CharField(max_length=100, blank=False, unique=True, null=False, verbose_name=_('Nombre del Tipo de Promocion'))
    codigo = models.CharField(max_length=15, unique=True, null=True, blank=True, verbose_name=_('Codigo'))
    descuento_porc = models.IntegerField(null=True, blank=True, default=0, verbose_name=_('Porcentaje de Descuento'))
    descuento_fijo = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, default=0.0, verbose_name=_('Monto de Descuento'))
    fecha_inicio = models.DateField(null=True, blank=True, verbose_name=_('Fecha de Inicio'))
    fecha_final = models.DateField(null=True, blank=True, verbose_name=_('Fecha de Final'))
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
        verbose_name = _('Pagar estudio')
        verbose_name_plural = _('Pagar estudios')

class IntegrationServicePlanDetail(BaseModel):
    precio = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name=_('Price'))
    servicios_lc_integracion = models.ForeignKey('services.IntegrationServicePlan', on_delete=models.CASCADE, verbose_name=_('Integration Service'), related_name='integration_Service_plan_detail_lc_integration_services')
    ciudad = models.ManyToManyField('geography.Cities', verbose_name=_('City'))

    class Meta:
        db_table = 'detalle_plan_servicio_integracion'
        verbose_name = _('Integration Service Plan Detail')
        verbose_name_plural = _('Integration Service Plan Details')

class InsuranceProviderCountryPrice(SoftDeletionModel):
    proveedor = models.ForeignKey('services.InsuranceProvider', on_delete=models.PROTECT, verbose_name=_('Insurance Provider'), related_name='insurance_provider_country_price_provider')
    pais = models.ForeignKey('geography.Countries', on_delete=models.PROTECT, verbose_name=_('Country'), related_name='insurance_provider_country_price_country')
    precio = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name=_('Price'))

    class Meta:
        db_table = 'proveedor_seguros_precios'
        verbose_name = _('Precio de Proveedor de Seguros por País')
        verbose_name_plural = _('Precios de Proveedor de Seguros por País')

class AdministrativeCostType(SoftDeletionModel):
    nombre = models.CharField(max_length=100, unique=True, verbose_name=_('Cost Type'))
    fecha_creacion = models.DateTimeField(auto_now_add=True, editable=False, verbose_name=_('Created At'))

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'tipo_costo'
        verbose_name = _('LC Administrative Cost Type')
        verbose_name_plural = _('LC Administrative Cost Types')

class PromotionAdministrativeCost(BaseModel):
    promocion = models.ForeignKey('Promotions', on_delete=models.PROTECT, verbose_name=_('Promotion'), related_name='promotion_administrative_Cost_promotion')
    pais = models.ManyToManyField('geography.Countries', related_name='paises', verbose_name=_('Countries'))
    tipo = models.ManyToManyField('TypesPromotions', related_name='tipos', verbose_name=_('Promotion Types'))

    class Meta:
        db_table = 'promociones_costo_administrativo'
        verbose_name = _('Promotion Administrative Cost')
        verbose_name_plural = _('Promotion Administrative Costs')

class Surcharge(BaseModel):
    monto = models.DecimalField(max_digits=10, decimal_places=2, null=False, blank=False, verbose_name=_('Monto'))
    mes = JSONField(null=False, blank=False, verbose_name=_('Mes'))  # Compatible con migraciones desde LC (Django 2.2)

    def __str__(self):
        return str(self.monto)

    class Meta:
        db_table = 'recargos'
        verbose_name = _('Recargo')
        verbose_name_plural = _('Recargos')

class HostingPaymentPlan(BaseModel):
    nombre = models.TextField(null=False, blank=False, verbose_name=_('Nombre del Plan'))
    descripcion = models.TextField(null=False, blank=False, verbose_name=_('Descripción del plan'))
    costo = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, null=False, blank=False, verbose_name=_('costo del plan'))
    recargo = models.ForeignKey('Surcharge', on_delete=models.PROTECT, null=False, blank=False, verbose_name=_('informacion de recargo'))

    def __str__(self):
        return self.descripcion

    class Meta:
        db_table = 'planes_pago_alojamiento'
        verbose_name = _('Plan de Pago')
        verbose_name_plural = _('Planes de Pago')

class PaymentPlanHeadquarters(BaseModel):  # PlanPagoSedes
    sede = models.ForeignKey('institutions.Campus', on_delete=models.PROTECT, verbose_name=_('Sede'), related_name='payment_plan_headquarters_campus')
    nombre = models.TextField(verbose_name=_('Nombre del Plan'))
    tipo = models.ForeignKey('housing.PropertyType', null=True, blank=True, on_delete=models.PROTECT, verbose_name=_('Tipo de Inmueble'))
    descripcion = models.TextField(verbose_name=_('Descripción del plan'))
    costo_semana = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name=_('costo por semana'))
    costo_diario = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name=_('costo por día'))
    costo_reservacion = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name=_('costo por reservacion'))

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'costos_alojamiento_sedes'
        verbose_name = _('Plan de Pago por Sede')
        verbose_name_plural = _('Planes de Pago por Sedes')
        unique_together = ('nombre', 'sede', 'tipo')

class TypesFixedPricesByHeadquarters(SoftDeletionModel):
    nombre = models.CharField(max_length=500, null=False, blank=False, verbose_name=_('Nombre'))
    tipo = models.CharField(max_length=1, choices=PRICE_TYPES, verbose_name=_('Tipo de Precio Fijo'))

    class Meta:
        db_table = 'tipos_precios_fijos_edes'
        verbose_name = _('Tipo de Precio Fijo por Sede')
        verbose_name_plural = _('Tipos de Precios Fijos por Sedes')
        get_latest_by = 'id'

class FixedPricesByHeadquarters(BaseModel):
    sede = models.ForeignKey('institutions.Campus', on_delete=models.PROTECT, verbose_name=_('Sede'), related_name='fixed_prices_by_headquarters_campus')
    tipo = models.ForeignKey('TypesFixedPricesByHeadquarters', null=True, blank=True, verbose_name=_('Tipo de Precio Fijo'),on_delete=models.PROTECT, related_name='fixed_prices_by_headquarters_type')
    descripcion_precio = models.CharField(max_length=100, null=False, blank=False, verbose_name=_('Descripción del Costo'))
    precio = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, null=False, blank=False, verbose_name=_('Precio'))
    descuento = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, null=False, blank=False, verbose_name=_('Descuento'))

    def __str__(self):
        return self.descripcion_precio

    class Meta:
        db_table = 'precios_fijos_sedes'
        verbose_name = _('Precio Fijo por Sede')
        verbose_name_plural = _('Precios Fijos por Sedes')
        unique_together = ('descripcion_precio', 'sede')

class AdministrativeCostTypePromotionCost(BaseModel):
    costo_administrativo = models.ForeignKey('PromotionAdministrativeCost', verbose_name=_('Costo Administrativo'), on_delete=models.PROTECT, related_name='administrative_cost_type_promotion_cost_administrative_cost')
    tipo = models.ForeignKey('AdministrativeCostType', on_delete=models.PROTECT, verbose_name=_('Tipo de Costo'), related_name='administrative_cost_type_promotion_cost_type')
    pais_moneda = models.ForeignKey('geography.Countries', null=True, default=None, on_delete=models.PROTECT, verbose_name=_('Pais de la Moneda'), related_name='administrative_cost_type_promotion_cost_country_currency')
    costo = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name=_('costo administrativo de LC'))

    class Meta:
        db_table = 'promociones_costo_administrativo_costos'
        verbose_name = _('Tipo de costo administrativo Costo de promoción')
        verbose_name_plural = _('Tipos de costos administrativos Costos de promoción')

class SeasonPriceByHeadquarters(BaseModel):
    plan = models.ForeignKey('PaymentPlanHeadquarters', default=None, on_delete=models.PROTECT, verbose_name=_('Plan de Alojamiento'), related_name='season_price_by_headquarters_plan')
    descripcion = models.CharField(max_length=100, null=False, blank=True, verbose_name=_('Descripción del Costo'))
    precio = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, null=False, blank=True, verbose_name=_('Precio'))
    fecha_inicio = models.DateField(null=True, blank=True, verbose_name=_('Fecha de Inicio'))
    fecha_final = models.DateField(null=True, blank=True, verbose_name=_('Fecha de Final'))

    def __str__(self):
        return self.descripcion

    class Meta:
        db_table = 'precios_temporada_sedes'
        verbose_name = _('Precio por temporada por Sede')
        verbose_name_plural = _('Precios  por temporadas por Sedes')

class CorrelativeLetters(BaseModel):
    letra = models.CharField(max_length=3, default='', verbose_name=_('Letra del Correlativo'))
    tabla = models.CharField(max_length=30, null=True, blank=True, verbose_name=_('Tabla del Correlativo'))
    document_type = models.CharField(max_length=50, default='')
    last_number = models.PositiveIntegerField(default=0)
    year = models.PositiveIntegerField(default=timezone.now().year)

    class Meta:
        db_table = 'letras_correlativos'
        verbose_name = _('Letra Correlativa')
        verbose_name_plural = _('Letras Correlativas')
