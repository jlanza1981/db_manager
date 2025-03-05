from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.coursesHeadquarters import CursosSedes
from infrastructure.models.headquartersPrograms import ProgramasSedes
from infrastructure.models.insuranceProviderByCountry import  ProveedorPaises
from infrastructure.models.intensity import Intensidad
from infrastructure.models.paymentPlanbyHeadquarters import PlanPagoSedes
from infrastructure.models.quotations import Cotizaciones
from infrastructure.models.typeAdministrativeCostLC import TipoCostoAdministrativoLC
from infrastructure.models.typesCostMaterial import TiposCostoMaterial

tipos_alojamiento = (
    ('', _('Ninguno')),
    ('T', _('TOTAL')),
    ('N', _('NOCHES EXTRA')),
    ('D', _('DIAS ESPECIFICOS')),
)

class CotizacionCursosSedes(Modelo):
	cotizacion = models.ForeignKey(Cotizaciones, on_delete=models.CASCADE)
	curso_sede = models.ForeignKey(CursosSedes, null=True, on_delete=models.CASCADE)
	programa_sede = models.ForeignKey(ProgramasSedes, null=True, default=None, on_delete=models.CASCADE)
	intensidad = models.ForeignKey(Intensidad, null=True, default=None,on_delete=models.CASCADE)
	tipo_costo = models.ForeignKey(TipoCostoAdministrativoLC, related_name='tipo_costo_cotizacion', verbose_name=_('Tipo de Costo'), null=True,on_delete=models.CASCADE)
	promocode = models.CharField(max_length=15, null=True, blank=True, verbose_name=_('Promocode'))
	costo_administrativo = models.DecimalField(max_digits=10,decimal_places=2,null=False,blank=False,default=0,verbose_name=_('Costo Administrativos'))
	monto_inscripcion = models.DecimalField(max_digits=10,decimal_places=2,null=False,blank=False,default=0,verbose_name=_('Monto de inscripción'))
	descuento_inscripcion = models.IntegerField(blank=False, null=False, default=0, verbose_name=_('Descuento Inscripción'))
	matricula_inst = models.DecimalField(max_digits=10,decimal_places=2,null=False,blank=False,default=0,verbose_name=_('matricula de la institucion'))
	descuento_lc = models.DecimalField(max_digits=10,decimal_places=2,null=False,blank=False,default=0,verbose_name=_('descuento en matricula en %'))
	descuento_lc_fijo = models.DecimalField(max_digits=10,decimal_places=2,null=False,blank=False,default=0,verbose_name=_('descuento en matricula en monto'))
	matricula_lc = models.DecimalField(max_digits=10,decimal_places=2,null=False,blank=False,default=0,verbose_name=_('matricula con descuento lc'))
	tipos_alojamiento = models.CharField(
		max_length=1, choices=tipos_alojamiento, default='T', verbose_name=_('Tipo de alojamiento'))
	fecha_inicio_alojamiento = models.DateTimeField(
		auto_now_add=False, editable=True, blank=True, null=True, verbose_name=_('Fecha de Inicio'))
	fecha_fin_alojamiento = models.DateTimeField(
		auto_now_add=False, editable=True,  blank=True, null=True, verbose_name=_('Fecha de Finalizacion'))
	dias_extra = models.IntegerField(
		blank=False, null=False, default=0, verbose_name=_('Dias Extra'))
	plan_sede = models.ForeignKey(PlanPagoSedes, null=True, blank=True, on_delete=models.SET_NULL)
	nombre_plan_sede = models.TextField(null=False, blank=False, default="", verbose_name=_('Nombre del Plan'))
	monto_alojamiento = models.DecimalField(max_digits=10,decimal_places=2,null=False,blank=False,default=0,verbose_name=_('Monto de Alojamiento'))
	diario_alojamiento = models.DecimalField(max_digits=10,decimal_places=2,null=False,blank=False,default=0,verbose_name=_('Precio Diario Alojamiento'))
	semanal_alojamiento = models.DecimalField(max_digits=10,decimal_places=2,null=False,blank=False,default=0,verbose_name=_('Precio Semanal Alojamiento'))
	monto_reservacion = models.DecimalField(max_digits=10,decimal_places=2,null=False,blank=False,default=0,verbose_name=_('Monto de reservacion'))
	recargo_temporada = models.DecimalField(max_digits=10,decimal_places=2,null=False,blank=False,default=0,verbose_name=_('Recargo por Temporada'))
	semanas_alojamiento = models.IntegerField(
		blank=True, null=True, default=0, verbose_name=_('Semanas de Alojamiento'))
	seguro = models.ForeignKey(ProveedorPaises, null=True, blank=True, on_delete=models.SET_NULL)
	precio_seguro = models.DecimalField(max_digits=10,decimal_places=2,null=False,blank=False,default=0,verbose_name=_('Precio del Seguro'))
	fecha_inicio = models.DateTimeField(
		auto_now_add=False, editable=True, blank=True, null=True, verbose_name=_('Fecha de Inicio'))
	fecha_fin = models.DateTimeField(
		auto_now_add=False, editable=True, blank=True, null=True, verbose_name=_('Fecha de Finalizacion'))
	cantidad_semanas = models.IntegerField(
		blank=True, null=True, default=0, verbose_name=_('Semanas'))
	rango1 = models.IntegerField(
		default=0, null=True, verbose_name=_('Rango Semana 1'))
	rango2 = models.CharField(
		max_length=2, default='', null=True, verbose_name=_('Rango Semana 2'))
	fecha_college = models.CharField(
		max_length=50, default='',blank=True, null=True, verbose_name=_('Fecha College'))
	total = models.DecimalField(max_digits=10,decimal_places=2,null=False,blank=False,default=0,verbose_name=_('total cotizacion'))
	por_pagar = models.BooleanField(default=False)
	###CAMPOS PARA DESCUENTOS
	tiene_descuento_costo = models.BooleanField(default=False)
	tiene_descuento_inscripcion = models.BooleanField(default=False)
	tiene_descuento_matricula = models.BooleanField(default=False)
	tiene_descuento_fee = models.BooleanField(default=False)
	costo_material = models.DecimalField(max_digits=10, decimal_places=2,null=True, blank=True, default=0,verbose_name=_('Costo de Material'))
	tipo_costo_material = models.ForeignKey(TiposCostoMaterial,related_name='tipo_costo_material_cotizacion',verbose_name=_('Tipo de Costo'), null=True,on_delete=models.SET_NULL)
	moneda_costo_administrativo = models.CharField(max_length=10, null=True, blank=True, default='', verbose_name=_('Moneda del Costo Administrativo'))
	descuento_porc_costo = models.IntegerField(
		null=True,
		blank=True,
		default=0,
		verbose_name=_('Porcentaje de Descuento Registro'))
	descuento_fijo_costo = models.DecimalField(
		max_digits=10,
		decimal_places=2,
		null=True,
		blank=True,
		default=0.0,
		verbose_name=_('Monto de Descuento Registro'))
	descuento_porc_inscripcion = models.IntegerField(
		null=True,
		blank=True,
		default=0,
		verbose_name=_('Porcentaje de Descuento Inscripción'))
	descuento_fijo_inscripcion = models.DecimalField(
		max_digits=10,
		decimal_places=2,
		null=True,
		blank=True,
		default=0.0,
		verbose_name=_('Monto de Descuento Inscripción'))
	descuento_porc_fee = models.IntegerField(
		null=True,
		blank=True,
		default=0,
		verbose_name=_('Porcentaje de Descuento Fee Alojamiento'))
	descuento_fijo_fee = models.DecimalField(
		max_digits=10,
		decimal_places=2,
		null=True,
		blank=True,
		default=0.0,
		verbose_name=_('Monto de Descuento Fee Alojamiento'))
	precio_semana = models.DecimalField(
		max_digits=10,
		decimal_places=2,
		null=True,
		blank=True,
		default=0.0,
		verbose_name=_('Precio de la Matricula'))

	class Meta:
		db_table = 'cotizacion_cursos_sedes'
		verbose_name = _('Cotización curso sede')
		verbose_name_plural = _('Cotizaciones curso sede')
