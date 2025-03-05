from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.coursesHeadquarters import CursosSedes
from infrastructure.models.headquartersPrograms import ProgramasSedes
from infrastructure.models.intensity import Intensidad
from infrastructure.models.quotations import Cotizaciones


class CotizacionDescuentosCostoAdministrativo(Modelo):
	cotizacion = models.ForeignKey(Cotizaciones, on_delete=models.CASCADE)
	curso_sede = models.ForeignKey(CursosSedes, null=True, on_delete=models.CASCADE)
	programa_sede = models.ForeignKey(ProgramasSedes, null=True, default=None, on_delete=models.CASCADE)
	intensidad = models.ForeignKey(Intensidad, null=True, default=None, on_delete=models.CASCADE)
	nombre_descuento = models.TextField(null=False, blank=False, default="", verbose_name=_('Nombre del Servicio'))
	costo_original = models.DecimalField(max_digits=10,decimal_places=2,null=False,blank=False,default=0,verbose_name=_('Costo Administrativos'))
	descuento_porc = models.DecimalField(max_digits=10,decimal_places=2,null=False,blank=False,default=0,verbose_name=_('descuento en %'))
	descuento_fijo = models.DecimalField(max_digits=10,decimal_places=2,null=False,blank=False,default=0,verbose_name=_('descuento en monto'))

	class Meta:
		db_table = 'cotizacion_descuentos_costos'
		verbose_name = _('Descuento Costo Administrativo de la Cotización')
		verbose_name_plural = _('Descuentos Costo Administrativo de las Cotizaciones')