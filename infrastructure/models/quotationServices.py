from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.coursesHeadquarters import CursosSedes
from infrastructure.models.detailIntegrationServicePlan import DetallePlanServicioIntegracion
from infrastructure.models.headquartersPrograms import ProgramasSedes
from infrastructure.models.intensity import Intensidad
from infrastructure.models.pricesServicesByHeadquarters import PreciosServiciosSedes
from infrastructure.models.quotations import Cotizaciones


class CotizacionServicios(Modelo):
	cotizacion = models.ForeignKey(Cotizaciones, on_delete=models.CASCADE)
	curso_sede = models.ForeignKey(CursosSedes, null=True, on_delete=models.CASCADE)
	programa_sede = models.ForeignKey(ProgramasSedes, null=True, default=None, on_delete=models.CASCADE)
	intensidad = models.ForeignKey(Intensidad, null=True, default=None, on_delete=models.CASCADE)
	servicio_lc = models.ForeignKey(
		DetallePlanServicioIntegracion, blank=True, null=True, related_name='servicio_lc', on_delete=models.SET_NULL)
	servicio_sede = models.ForeignKey(
		PreciosServiciosSedes, blank=True, null=True, related_name='servicio_sede', on_delete=models.SET_NULL)
	nombre_servicio_sede = models.TextField(null=False, blank=False, default="", verbose_name=_('Nombre del Servicio'))
	monto = models.DecimalField(max_digits=10,decimal_places=2,null=False,blank=False,default=0,verbose_name=_('Monto del Servicio'))


	class Meta:
		db_table = 'cotizacion_servicios'
		verbose_name = _('Servicios de la Cotización')
		verbose_name_plural = _('Servicios de las Cotizaciones')