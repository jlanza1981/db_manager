from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.countries import Paises
from infrastructure.models.promotions import Promociones
from infrastructure.models.typesPromotions import TiposPromociones


class CostoAdministrativoPromociones(Modelo):
	promocion = models.ForeignKey(Promociones, verbose_name=_('des'),on_delete=models.PROTECT)
	pais = models.ManyToManyField(Paises, related_name='paises', verbose_name=_('Paises'))
	tipo = models.ManyToManyField(TiposPromociones, related_name='tipos', verbose_name=_('Tipos de Promociones'))

	class Meta:
		db_table = 'promociones_costo_administrativo'
		verbose_name = _('Promocion costo administrativo')
		verbose_name_plural = _('Promociones costo administrativo')