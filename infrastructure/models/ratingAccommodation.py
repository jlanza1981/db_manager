from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.immovables import Inmuebles
from infrastructure.models.users import Usuarios


class RatingAlojamiento(Modelo):
	usuario = models.ManyToManyField(Usuarios)
	user_rating = models.DecimalField(max_digits=2, decimal_places=1)
	rating = models.DecimalField(max_digits=2, decimal_places=1)
	inmueble = models.ForeignKey(Inmuebles, on_delete=models.CASCADE)

	class Meta:
		db_table = 'rating_alojamiento'
		verbose_name = _('Calificación del Alojamiento')
		verbose_name_plural = _('Calificaciones del Alojamiento')