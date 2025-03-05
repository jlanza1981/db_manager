from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.softDeletionModel import SoftDeletionModel
from infrastructure.models.countries import Paises

TIPOS = (
    ('W', _('Web Site')),
    ('E', _('Expomundo')),
    ('N', _('Noticia LC')),
)

class Newsletter(SoftDeletionModel):
	nombre = models.CharField(
		max_length=60, blank=False, null=False, verbose_name=_('Nombre'))
	apellido = models.CharField(
		max_length=60, blank=False, null=False, verbose_name=_('Apellido'))
	correo = models.CharField(
		max_length=60,
		blank=False,
		null=False,
		verbose_name=_('Correo Electrónico'))
	tipo = models.CharField(
		max_length=1, blank=False, null=False, choices=TIPOS)
	paises = models.ManyToManyField(Paises)


	class Meta:
		db_table = 'suscripcion'
		verbose_name = _('Suscripcion')
		verbose_name_plural = _('Suscripciones')