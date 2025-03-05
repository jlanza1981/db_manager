from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.quotesCoursesHeadquarters import CotizacionCursosSedes


class CotizacionAjusteFechasInicio(Modelo):
	cotizacion_curso = models.ForeignKey(CotizacionCursosSedes, null=True, on_delete=models.PROTECT)
	fecha_inicio = models.DateField(auto_now_add=False, editable=True, blank=True, null=True, verbose_name=_('Fecha de Inicio'))
	fecha_fin = models.DateField(auto_now_add=False, editable=True, blank=True, null=True, verbose_name=_('Fecha de Finalizacion'))
	cantidad_semanas = models.IntegerField(blank=True, null=True, default=0, verbose_name=_('Semanas'))

	class Meta:
		db_table = 'cotizacion_fechas_inicio'
		verbose_name = _('Nueva fecha de inicio de la Cotización')
		verbose_name_plural = _('Nuevas fechas de inicio de las Cotizaciones')