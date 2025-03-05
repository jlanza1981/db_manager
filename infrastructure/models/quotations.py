from django.db import models
from django.utils.translation import gettext_lazy as _
from django.utils import timezone

from infrastructure.helpers.pathAndRename import path_and_rename
from infrastructure.helpers.quotesOldManager import CotizacionesAntiguasManager
from infrastructure.models.baseModel import Modelo
from infrastructure.models.users import Usuarios

ESTADOS = (
	('A', _('Venta Total')),
	('R', _('Rechazada')),
	('P', _('Venta Pendiente')),
	('E', _('Venta Reservada')),
	('B', _('Inscripción Pagada')),
	('I', _('Reserva Pendiente')),
	('C', _('Venta Concretada')),
	('S', _('Venta Asignada al Asesor')),
	('M', _('Pago de Matricula')),
	('F', _('Pago de Booking Fee')),
	('J', _('Inscripción y Booking Fee')),
	('L', _('Costo, Inscripción, Matricula y Booking Fee')),
	('H', _('Inscripción, Matricula y Booking Fee')),
	('T', _('Matricula y Booking Fee')),
	('Q', _('Costo Administrativo, Inscripción y Matricula')),
	('U', _('Abono de Matricula y adicionales')),
	('V', _('Vencida')),
)

ESTADOS_OPORTUNIDAD = (
	('S', _('Asignado')),
	('P', _('Pendiente')),
	('C', _('Cerrado'))
	)


class Cotizaciones(Modelo):

	def rename_foto(self, filename):
		return path_and_rename("cotizaciones", filename)

	fecha_creacion = models.DateTimeField(default=timezone.now)
	estatus = models.CharField(
		max_length=1, choices=ESTADOS, default='P', verbose_name=_('Estatus'))
	estado_oportunidad = models.CharField(max_length=1, choices=ESTADOS_OPORTUNIDAD, default='P', verbose_name=_('Estado en la oportunidad'))
	usuario = models.ForeignKey(Usuarios, on_delete=models.CASCADE)
	asesor = models.ForeignKey(Usuarios, on_delete=models.SET_NULL, related_name="asesor", null=True)
	cerrada = models.BooleanField(default=False)
	archivo = models.FileField(
		max_length=200,
		null=True,
		blank=True,
		upload_to=rename_foto,
		verbose_name=_('PDF')
	)
	por_pagar = models.BooleanField(default=False)
	fecha_vencimiento = models.DateTimeField(auto_now_add=False, editable=True,  blank=True, null=True, verbose_name=_('Fecha de Vencimiento'))
	fecha_link = models.DateField(null=True, blank=True, default=timezone.now, verbose_name=_('Fecha de envío del link'))

	objects = models.Manager()
	antiguas = CotizacionesAntiguasManager()

	class Meta:
		db_table = 'cotizaciones'
		verbose_name = _('Cotizacion')
		verbose_name_plural = _('Cotizaciones')