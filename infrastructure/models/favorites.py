from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.sections import Secciones
from infrastructure.models.users import Usuarios


class Favoritos(Modelo):
    id_usuario = models.ForeignKey(Usuarios, on_delete=models.CASCADE)
    secciones = models.ForeignKey(
        Secciones,
        null=True,
        blank=True,
        on_delete=models.CASCADE,
        verbose_name=_('Secciones de la Pagina'))

    def __str__(self):
        return self.tipo

    class Meta:
        db_table = 'favoritos'
        verbose_name = _('Favorito')
        verbose_name_plural = _('Favoritos')