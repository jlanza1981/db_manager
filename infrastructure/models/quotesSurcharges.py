from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.coursesHeadquarters import CursosSedes
from infrastructure.models.headquartersPrograms import ProgramasSedes
from infrastructure.models.intensity import Intensidad
from infrastructure.models.quotations import Cotizaciones
from infrastructure.models.seasonPriceByHeadquarters import PreciosTemporadaSedes


class CotizacionRecargos(Modelo):
	cotizacion = models.ForeignKey(Cotizaciones, on_delete=models.CASCADE)
	curso_sede = models.ForeignKey(CursosSedes, null=True, on_delete=models.CASCADE)
	programa_sede = models.ForeignKey(ProgramasSedes, null=True, default=None, on_delete=models.CASCADE)
	intensidad = models.ForeignKey(Intensidad, null=True, default=None,on_delete=models.CASCADE)
	recargo = models.ForeignKey(PreciosTemporadaSedes, blank=True, null=True, on_delete=models.SET_NULL)
	nombre_recargo = models.TextField(null=False, blank=False, default="", verbose_name=_('Nombre del Servicio'))
	semanas = models.IntegerField(blank=True, null=True, default=0, verbose_name=_('Semanas Recargo'))
	monto_semanal = models.DecimalField(max_digits=10,decimal_places=2,null=False,blank=False,default=0,verbose_name=_('Precio Semanal'))
	dias = models.IntegerField(	blank=True, null=True, default=0, verbose_name=_('Dias Recargo'))
	monto_diario = models.DecimalField(max_digits=10,decimal_places=2,null=False,blank=False,default=0,verbose_name=_('Precio Diario'))
	total_semanal = models.DecimalField(max_digits=10,decimal_places=2,null=False,blank=False,default=0,verbose_name=_('Total por Semana'))
	total_diario = models.DecimalField(max_digits=10,decimal_places=2,null=False,blank=False,default=0,verbose_name=_('Total por Dia'))

	class Meta:
		db_table = 'cotizacion_regargos'
		verbose_name = _('Recargo de la Cotización')
		verbose_name_plural = _('Recargos de las Cotizaciones')