from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.onlineRegistrationForm import PlanillaInscripcionEnLinea

TIPOS_ABONO = (
	('M', _('Matricula')),
	('H', _('Home Stay'))
)

class AbonosPlanillaEnLinea(Modelo):
	planilla = models.ForeignKey(PlanillaInscripcionEnLinea, null=True, on_delete=models.CASCADE)
	monto_abono = models.DecimalField(
		max_digits=10,
		decimal_places=2,
		null=True,
		blank=True,
		default=0.0,
		verbose_name=_('Monto de la Extension'))
	tipo_abono = models.CharField(
		max_length=1,
		choices=TIPOS_ABONO,
		default='M',
		null=True,
		verbose_name=_('Tipo de Abono'))

	class Meta:
		db_table = 'planilla_inscripcion_en_linea_abonos'
		verbose_name = _('Formulario de inscripción en linea abono ')
		verbose_name_plural = _('Formularios de inscripción en linea abonos')