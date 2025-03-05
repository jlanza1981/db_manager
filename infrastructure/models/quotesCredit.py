from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.quotesCoursesHeadquarters import CotizacionCursosSedes

TIPOS_ABONO = (
    ('M', _('Matricula')),
    ('H', _('Home Stay'))
)

class AbonosCotizacion(Modelo):
	cotizacion_curso = models.ForeignKey(CotizacionCursosSedes, null=True,on_delete=models.PROTECT)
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
		db_table = 'cotizacion_abonos'
		verbose_name = _('Abono de la Cotización')
		verbose_name_plural = _('Abonos de las Cotizaciones')