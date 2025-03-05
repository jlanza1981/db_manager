from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo


class TipoCostoAdministrativoLC(Modelo):
	nombre = models.CharField(
		max_length=100, blank=False, unique=True, null=False, verbose_name=_('Tipo de Costo'))
	fecha_creacion = models.DateTimeField(auto_now_add=True, editable=False, verbose_name=_('Fecha de Creación'))
	activo = models.BooleanField(default=True)
	def __str__(self):
		return self.nombre
	class Meta:
		db_table = 'tipo_costo'
		verbose_name = _('Tipo de costo administrativo LC')
		verbose_name_plural = _('Tipo de costo administrativo LC')