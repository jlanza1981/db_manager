from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.PaymentsQuotations import PagosCotizaciones
from infrastructure.models.baseModel import Modelo
from infrastructure.models.onlineRegistrationForm import PlanillaInscripcionEnLinea
from infrastructure.models.paymentsOnlineRegistrationForm import PagosEnLinea
from infrastructure.models.quotesCoursesHeadquarters import CotizacionCursosSedes

class PagosAsociados(Modelo):
	planilla = models.ForeignKey(PlanillaInscripcionEnLinea, null=True,on_delete=models.PROTECT)
	cotizacion_curso = models.ForeignKey(CotizacionCursosSedes, null=True,on_delete=models.PROTECT)
	pago_online = models.ForeignKey(PagosEnLinea, null=True,on_delete=models.PROTECT)
	pago_cotizacion = models.ForeignKey(PagosCotizaciones, null=True,on_delete=models.PROTECT)

	class Meta:
		db_table = 'pagos_asociados'
		verbose_name = _('Pago Asociado al Usuario')
		verbose_name_plural = _('Pagos Asociados al Usuario')