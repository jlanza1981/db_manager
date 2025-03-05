from django.utils import timezone
from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.dating import Citas
from infrastructure.models.quotesCoursesHeadquarters import CotizacionCursosSedes


class CitasReservas(Modelo):
	fecha = models.DateTimeField(default=timezone.now)
	cotizacion_curso = models.ManyToManyField(CotizacionCursosSedes)
	cita= models.ForeignKey(Citas, null=False, blank=False, on_delete=models.CASCADE)

	class Meta:
		db_table = 'citas_reservas'
		verbose_name = _('Cita Reservada')
		verbose_name_plural = _('Citas Reservadas')