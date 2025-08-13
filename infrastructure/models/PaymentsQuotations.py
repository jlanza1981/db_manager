from django.db import models
from django.utils.translation import gettext_lazy as _
from django.utils import timezone

from infrastructure.models.baseModel import Modelo
from infrastructure.models.quotationExtension import ExtensionCotizacion
from infrastructure.models.quotesCoursesHeadquarters import CotizacionCursosSedes
from infrastructure.models.quotesCredit import AbonosCotizacion
from infrastructure.models.users import Usuarios

TIPOS = (
		('C', _('Costo Administrativo')),
		('I', _('Inscripción')),
		('A', _('Costo Administrativo e Inscripción')),
		('E', _('Extension de Matricula')),
		('M', _('Matricula')),
		('B', _('Inscripción y Matricula')),
		('T', _('Costo Administrativo, Inscripción y Matricula')),
		('P', _('Abono de Matricula')),
		('F', _('Inscripción con Abono de Matricula')),
		('G', _('Costo e Inscripción con Abono de Matricula')),
		('N', _('Abono de Adicionales')),
		('O', _(' Todo Excepto Costo')),
		('K', _('Registro de HomeStay')),
		('J', _('Inscripción y Registro de HomeStay')),
		('L', _('Costo, Inscripción, Matricula y Registro de HomeStay')),
		('R', _('Inscripción, Matricula y Registro de HomeStay ')),
		('S', _(' Matricula y Registro de HomeStay ')),
		('U', _(' Adicionales completos')),
		('D', _('Pago Total')),
		('W', _('Inscripción, Matricula, Booking Fee y adicionales')),
		('V', _('Abono de Matricula y adicionales')),
		('Z', _('Costo con Abono de Matricula')),
	)

class PagosCotizaciones(Modelo):
	fecha_pago = models.DateTimeField(default=timezone.now)
	tipo = models.CharField(max_length=1, choices=TIPOS, default='P', verbose_name=_('Tipo de Pago'))
	nuevo=models.BooleanField(default=False)
	cotizacion_curso = models.ForeignKey(CotizacionCursosSedes, on_delete=models.CASCADE)
	id_paypal = models.TextField(max_length=200, null=False, blank=False, default="", verbose_name=_('numero de orden de pago paypal'))
	moneda = models.CharField(max_length=10, default='USD', verbose_name=_('Moneda del Pago'))
	monto_pagado = models.DecimalField(max_digits=10, decimal_places=2, null=False, blank=False, default=0,   verbose_name=_('Monto Pagado'))
	referido = models.ForeignKey(
		Usuarios,
		null=True,
		blank=True,
		on_delete=models.PROTECT,
		related_name='asesor_referido_pago',
		verbose_name=_('Asesor que lo atiende'))
	extension = models.ForeignKey(ExtensionCotizacion, on_delete=models.CASCADE, null=True)
	abono = models.ForeignKey(AbonosCotizacion, on_delete=models.CASCADE, null=True)
	verificado = models.BooleanField(default=False)
	fecha_verificado = models.DateField(null=True, blank=True, verbose_name=_('Fecha de Verificación'))
	reasignado_de = models.IntegerField(blank=False, null=True, verbose_name=_('Curso Pagado original y reasignado'))
	nombre_pagador = models.CharField(max_length=50, default='', verbose_name=_('Nombre del Pagador'))

	class Meta:
		db_table = 'pagos_cotizaciones'
		verbose_name = _('Pago de la Cotización')
		verbose_name_plural = _('Pagos de las Cotizaciones')