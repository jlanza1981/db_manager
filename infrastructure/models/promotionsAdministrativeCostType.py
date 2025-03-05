from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.countries import Paises
from infrastructure.models.promotionsAdministrativeCost import CostoAdministrativoPromociones
from infrastructure.models.typeAdministrativeCostLC import TipoCostoAdministrativoLC

class CostosTipoPromociones(Modelo):
	costo_administrativo = models.ForeignKey(CostoAdministrativoPromociones, related_name='costo_costo_administrativo', verbose_name=_('Costo Administrativo'),on_delete=models.PROTECT)
	tipo = models.ForeignKey(TipoCostoAdministrativoLC, related_name='tipo_costo', on_delete=models.PROTECT, verbose_name=_('Tipo de Costo'))
	pais_moneda = models.ForeignKey(Paises, null=True, default=None, on_delete=models.PROTECT, verbose_name=_('Pais de la Moneda'))
	costo = models.DecimalField(
		max_digits=10,
		decimal_places=2,
		default=0.00,
		null=False,
		blank=False,
		verbose_name=_('costo administrativo de LC'))

	class Meta:
		db_table = 'promociones_costo_administrativo_costos'
		verbose_name = _('Promocion tipo de costo administrativo')
		verbose_name_plural = _('Promociones tipo de  costo administrativo')