from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo

class Promociones(Modelo):
	nombre = models.CharField(max_length=100, blank=False, unique=True, null=False, verbose_name=_('Nombre de la Promocion'))
	fecha_creacion = models.DateTimeField(auto_now_add=True, editable=False, verbose_name=_('Fecha de Creación'))

	class Meta:
		db_table = 'promociones'
		verbose_name = _('Promocion')
		verbose_name_plural = _('Promociones')