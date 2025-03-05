from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.headquarters import Sedes
from infrastructure.models.users import Usuarios


class RatingInstitucion(Modelo):
	usuario = models.ManyToManyField(Usuarios)
	user_rating = models.DecimalField(max_digits=2, decimal_places=1)
	rating = models.DecimalField(max_digits=2, decimal_places=1)
	institucion = models.ForeignKey(Sedes, on_delete=models.CASCADE)

	class Meta:
		db_table = 'rating_institucion'
		verbose_name = _('Calificación Institución')
		verbose_name_plural = _('Calificaciones de la Institución')