from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.occupations import Ocupaciones
from infrastructure.models.users import Usuarios

class UsuarioOcupacion(Modelo):
    OCUPACIONES = (('', _('Seleccione')),
                   ('1', _('Estudiante')),
                   ('2', _('Profesional')),
                   ('3', _('Otro'))
                   )

    ocupacion = models.CharField(
        max_length=1,
        null=True,
        blank=True,
        choices=OCUPACIONES,
        verbose_name=_('Ocupación actual'))
    donde = models.CharField(
        max_length=80, null=True, blank=True, verbose_name=_('¿Donde?'))
    usuario = models.ForeignKey(Usuarios, null=True, blank=True,default=0, on_delete=models.PROTECT)
    id_ocupacion = models.ForeignKey(Ocupaciones, null=True, blank=True, on_delete=models.SET_NULL)
    class Meta:
        db_table = 'usuario_ocupacion'