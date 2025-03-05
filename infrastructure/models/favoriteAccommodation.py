from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.immovables import Inmuebles
from infrastructure.models.users import Usuarios


class FavoritoAlojamiento(Modelo):
	usuario = models.ForeignKey(Usuarios, on_delete=models.CASCADE)
	inmueble = models.ForeignKey(Inmuebles, on_delete=models.CASCADE)

	class Meta:
		db_table = 'favorito_alojamiento'
		verbose_name = _('Favorito de Alojamiento')
		verbose_name_plural = _('Favoritos de Alojamientos')