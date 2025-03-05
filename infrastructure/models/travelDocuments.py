from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.institution import Institucion
from infrastructure.models.users import Usuarios


class DocumentosViaje(Modelo):
	usuario = models.ForeignKey(Usuarios, on_delete=models.CASCADE)
	institucion = models.ForeignKey(Institucion, on_delete=models.CASCADE)
	cerrada = models.BooleanField(default=False)


	class Meta:
		db_table = 'documentos_viaje'
		verbose_name = _('Documento de Viaje')
		verbose_name_plural = _('Documentos de Viaje')