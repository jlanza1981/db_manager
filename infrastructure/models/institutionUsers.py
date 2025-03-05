from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.countries import Paises
from infrastructure.models.institution import Institucion
from infrastructure.models.users import Usuarios


class InstitucionUsuarios(Modelo):
    institucion = models.ForeignKey(Institucion, verbose_name=_('Institución'),on_delete=models.PROTECT)
    usuario = models.ForeignKey(Usuarios, verbose_name=_('Usuario'),on_delete=models.PROTECT)
    pais = models.ManyToManyField(Paises, verbose_name=_('Pais'))

    class Meta:
        db_table = 'institucion_usuarios'