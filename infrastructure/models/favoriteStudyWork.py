from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.studyWorkCountry import EstudiaTrabajaPais
from infrastructure.models.users import Usuarios


class FavoritoEstudiaTrabaja(Modelo):
	usuario = models.ForeignKey(Usuarios, on_delete=models.CASCADE)
	estudia_trabaja = models.ForeignKey(
		EstudiaTrabajaPais, on_delete=models.CASCADE)

	class Meta:
		db_table = 'favorito_estudia_trabaja'
		verbose_name = _('Favorito de Estudia y Trabaja')
		verbose_name_plural = _('Favoritos de Estudia y Trabaja')