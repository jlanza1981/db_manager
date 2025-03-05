from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.softDeletionModel import SoftDeletionModel
from infrastructure.models.users import Usuarios


class UsuariosAsesores(SoftDeletionModel):
    usuario = models.OneToOneField(Usuarios, null=True, blank=True,  on_delete=models.CASCADE,  related_name='asesores')

    def __str__(self):
        return '%s - %s %s' % (self.usuario.id, self.usuario.nombre, self.usuario.apellido)

    class Meta:
        db_table = 'asesores_crm'
        verbose_name = _('Asesor del crm')
        verbose_name_plural = _('Asesores del crm')
        ordering = ('usuario',)