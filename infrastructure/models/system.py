from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.typesUser import TiposUsuarios

SISTEMA_TIPOS = (
    ('LC', _('LC ADMINISTRADOR')),
    ('F', _('AFILIADO')),
    ('CR', _('CRM')),
)

class Sistema(Modelo):
    nombre = models.CharField(max_length=20, verbose_name=_('Nombre del Sistema'))
    tipo = models.CharField(
        choices=SISTEMA_TIPOS,
        default='ADM',
        max_length=3,
        null=False,
        verbose_name=_('Tipo de Sistema'))
    tipos_usuario = models.ManyToManyField(TiposUsuarios)

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'sistema'
        verbose_name = _('Sistema')
        verbose_name_plural = _('Sistemas')
        get_latest_by = 'id'
        ordering = ('id',)