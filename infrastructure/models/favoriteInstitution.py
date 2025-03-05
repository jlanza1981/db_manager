from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.headquarters import Sedes
from infrastructure.models.users import Usuarios


class FavoritoInstitucion(Modelo):
	usuario = models.ForeignKey(Usuarios, on_delete=models.CASCADE)
	institucion = models.ForeignKey(Sedes, on_delete=models.CASCADE)

	class Meta:
		db_table = 'favorito_institucion'
		verbose_name = _('Favorito de Institucuión')
		verbose_name_plural = _('Favoritos de Institucuiones')