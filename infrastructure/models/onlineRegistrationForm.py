from django.db import models
from django.utils import timezone
from django.utils.translation import gettext_lazy as _

from infrastructure.helpers.pathAndRename import path_and_rename
from infrastructure.models import Enterarse
from infrastructure.models.baseModel import Modelo
from infrastructure.models.categories import Categorias
from infrastructure.models.citys import Ciudades
from infrastructure.models.correlativeLetters import LetrasCorrelativos
from infrastructure.models.countries import Paises
from infrastructure.models.courses import Cursos
from infrastructure.models.institution import Institucion
from infrastructure.models.intensity import Intensidad
from infrastructure.models.typeAdministrativeCostLC import TipoCostoAdministrativoLC
from infrastructure.models.typesCostMaterial import TiposCostoMaterial
from infrastructure.models.users import Usuarios

TIPOS_DURACION = (
	('A', _('Año(s)')),
	('S', _('Semestres')),
	('w', _('Semanas'))
)

ESTADOS = (
	('S', _('Asignada')),
	('R', _('Rechazada')),
	('P', _('Pendiente')),
	('C', _('Cerrada'))
)

class PlanillaInscripcionEnLinea(Modelo):

	def rename_foto(self, filename):
		return path_and_rename("planillas_online", filename)


	usuario = models.ForeignKey(Usuarios, null=True,on_delete=models.PROTECT)
	promocode = models.CharField(
		max_length=15, null=True, blank=True, verbose_name=_('Promocode'))
	programa = models.ForeignKey(Cursos, null=True, blank=True, default=None,on_delete=models.PROTECT)
	intensidad = models.ForeignKey(
		Intensidad, null=True, blank=True, default=None,on_delete=models.PROTECT)
	tipo_programa = models.ForeignKey(
		Categorias, on_delete=models.PROTECT, null=True)
	institucion = models.ForeignKey(
		Institucion, on_delete=models.PROTECT, null=True)
	pais = models.ForeignKey(
		Paises, on_delete=models.PROTECT, null=True)
	ciudad = models.ForeignKey(
		Ciudades, on_delete=models.PROTECT, null=True)
	tipo_costo = models.ForeignKey(
		TipoCostoAdministrativoLC, on_delete=models.PROTECT, null=True)
	enterarse = models.ForeignKey(
		Enterarse, on_delete=models.PROTECT, null=True)
	descripcion_de_programa = models.TextField(
		blank=True,
		verbose_name=_('Descripción del Programa'))
	nombre_asesor = models.CharField(max_length=30, null=True, blank=True, verbose_name=_('Nombre de Asesor'))
	asesor = models.ForeignKey(Usuarios, null=True, related_name='asesor_planilla',on_delete=models.PROTECT)
	fecha_inicio = models.DateField(
		null=True, blank=True, verbose_name=_('Fecha de Inicio'))
	fecha_final = models.DateField(
		null=True, blank=True, verbose_name=_('Fecha de Final'))
	descuento_porc_costo = models.IntegerField(
		null=True,
		blank=True,
		default=0,
		verbose_name=_('Porcentaje de Descuento'))
	descuento_fijo_costo = models.DecimalField(
		max_digits=10,
		decimal_places=2,
		null=True,
		blank=True,
		default=0.0,
		verbose_name=_('Monto de Descuento'))
	descuento_porc_inscripcion = models.IntegerField(
		null=True,
		blank=True,
		default=0,
		verbose_name=_('Porcentaje de Descuento'))
	descuento_fijo_inscripcion = models.DecimalField(
		max_digits=10,
		decimal_places=2,
		null=True,
		blank=True,
		default=0.0,
		verbose_name=_('Monto de Descuento'))
	monto_abonado_adicionales = models.DecimalField(
		max_digits=10,
		decimal_places=2,
		null=True,
		blank=True,
		default=0.0,
		verbose_name=_('Monto Abonado a Adicionales'))
	precio_semana = models.DecimalField(
		max_digits=10,
		decimal_places=2,
		null=True,
		blank=True,
		default=0.0,
		verbose_name=_('Precio de la Matricula'))
	monto_abonado = models.DecimalField(
		max_digits=10,
		decimal_places=2,
		null=True,
		blank=True,
		default=0.0,
		verbose_name=_('Monto Abonado a Matricula'))
	monto_abonado_adicionales = models.DecimalField(
		max_digits=10,
		decimal_places=2,
		null=True,
		blank=True,
		default=0.0,
		verbose_name=_('Monto Abonado a Adicionales'))
	duracion = models.IntegerField(
		null=True,
		blank=True,
		default=0,
		verbose_name=_('Porcentaje de Descuento'))
	tipo_duracion = models.CharField(
		max_length=1,
		choices=TIPOS_DURACION,
		default='',
		null=True,
		verbose_name=_('Tipo de Duración'))
	costo_sede = models.BooleanField(default=False)
	correlativo=models.ForeignKey(LetrasCorrelativos, null=True, default=1, related_name='correlativo_planilla_enlinea',on_delete=models.PROTECT)
	fecha_link = models.DateField(null=True, blank=True, default=timezone.now, verbose_name=_('Fecha de envío del link'))
	estatus = models.CharField(
		max_length=1, choices=ESTADOS, default='P', verbose_name=_('Estatus'))
	pagada = models.BooleanField(default=False)
	archivo = models.FileField(
		max_length=200,
		null=True,
		blank=True,
		upload_to=rename_foto,
		verbose_name=_('PDF')
	)
	costo_material = models.DecimalField(max_digits=10, decimal_places=2,null=True, blank=True, default=0,verbose_name=_('Costo de Material'))
	tipo_costo_material = models.ForeignKey(TiposCostoMaterial, related_name='tipo_costo_material_planilla',verbose_name=_('Tipo de Costo'), null=True,blank=True, on_delete=models.SET_NULL)

	class Meta:
		db_table = 'planilla_inscripcion_en_linea'
		verbose_name = _('Formulario de inscripción en linea')
		verbose_name_plural = _('Formularios de inscripción en linea')