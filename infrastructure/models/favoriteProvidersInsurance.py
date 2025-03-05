from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.insuranceProvider import ProveedorSeguros
from infrastructure.models.users import Usuarios


class FavoritoProveedoresSeguros(Modelo):
	usuario = models.ForeignKey(Usuarios, on_delete=models.CASCADE)
	proveedor = models.ForeignKey(ProveedorSeguros, on_delete=models.CASCADE)

	class Meta:
		db_table = 'favorito_proveedor_seguros'
		verbose_name = _('Favorito de Proveedor de Seguro')
		verbose_name_plural = _('Favoritos de Proveedor de Seguros')