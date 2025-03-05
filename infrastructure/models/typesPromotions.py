from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo


class TiposPromociones(Modelo):
	nombre = models.CharField(
		max_length=100, blank=False, unique=True, null=False, verbose_name=_('Nombre del Tipo de Promocion'))
	codigo = models.CharField(
		max_length=15, unique=True, null=True, blank=True, verbose_name=_('Codigo'))
	descuento_porc = models.IntegerField(
		null=True,
		blank=True,
		default=0,
		verbose_name=_('Porcentaje de Descuento'))
	descuento_fijo = models.DecimalField(
		max_digits=10,
		decimal_places=2,
		null=True,
		blank=True,
		default=0.0,
		verbose_name=_('Monto de Descuento'))
	fecha_inicio = models.DateField(
		null=True, blank=True, verbose_name=_('Fecha de Inicio'))
	fecha_final = models.DateField(
		null=True, blank=True, verbose_name=_('Fecha de Final'))
	activo = models.BooleanField(default=True)
	fecha_creacion = models.DateTimeField(auto_now_add=True, editable=False, verbose_name=_('Fecha de Creación'))
	def __str__(self):
		return self.nombre
	class Meta:
		db_table = 'promociones_tipos'
		verbose_name = _('Tipo de Promociones')
		verbose_name_plural = _('Tipos de Promociones')