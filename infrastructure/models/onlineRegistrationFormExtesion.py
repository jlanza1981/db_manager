from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.onlineRegistrationForm import PlanillaInscripcionEnLinea

TIPOS_DURACION = (
	('A', _('Año(s)')),
	('S', _('Semestres')),
	('w', _('Semanas'))
)

class ExtensionDePlanillaEnLinea(Modelo):
	planilla = models.ForeignKey(PlanillaInscripcionEnLinea, null=True,on_delete=models.PROTECT)
	fecha_inicio = models.DateField(
		null=True, blank=True, verbose_name=_('Fecha de Inicio'))
	fecha_final = models.DateField(
		null=True, blank=True, verbose_name=_('Fecha de Final'))
	precio_semana = models.DecimalField(
		max_digits=10,
		decimal_places=2,
		null=True,
		blank=True,
		default=0.0,
		verbose_name=_('Precio por Semana'))
	duracion = models.IntegerField(
		null=True,
		blank=True,
		default=0,
		verbose_name=_('Porcentaje de Descuento'))
	tipo_duracion = models.CharField(
		max_length=1,
		choices=TIPOS_DURACION,
		default='w',
		null=True,
		verbose_name=_('Tipo de Duración'))
	total = models.DecimalField(
		max_digits=10,
		decimal_places=2,
		null=True,
		blank=True,
		default=0.0,
		verbose_name=_('Monto de la Extension'))

	class Meta:
		db_table = 'planilla_inscripcion_en_linea_extensiones'
		verbose_name = _('Formulario de inscripción en linea extensión ')
		verbose_name_plural = _('Formularios de inscripción en linea extensiones')