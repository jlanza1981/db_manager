from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.afldoBaseModel import Modelo
from infrastructure.models.afldoQuestions import Preguntas
from infrastructure.models.afldoQuestionsOptions import Opciones
from infrastructure.models.afldoTrafficMonetization import TraficosMonetizacion
from infrastructure.models.users import Usuarios

ESTATUS = (
    ('P', _('Postulado')),
    ('A', _('Aprobado')),
    ('R', _('Rechazado')),
)


class Afiliados(models.Model):
    usuario = models.OneToOneField(
        Usuarios, null=True, blank=True,
        on_delete=models.CASCADE,
        related_name='afiliado'
    )
    codigo = models.CharField(
        max_length=100,
        default='',
        null=False,
        blank=False,
        unique=True,
        verbose_name=_('Código del Afiliado'))
    traficos = models.ManyToManyField(TraficosMonetizacion)
    respuestas = models.ManyToManyField(Opciones)
    activo = models.BooleanField(default=True)
    plataforma = models.BooleanField(default=False, verbose_name=_('Tiene Plataforma web'))
    organizacion = models.CharField(
        max_length=150,
        default='',
        null=True,
        blank=False,
        verbose_name=_('¿Organización que representa?'))
    descripcion_plataforma = models.CharField(
        max_length=200,
        default='',
        null=True,
        blank=False,
        verbose_name=_('¿De que trata la plataforma?'))
    estatus = models.CharField(max_length=1, choices=ESTATUS, default='P', verbose_name=_('Estatus'))

    def __str__(self):
        return '%s, email: %s' % (self.codigo, self.usuario.email)

    class Meta:
        db_table = 'afldo_usuarios_afiliados'
        verbose_name = _('Afiliado')
        verbose_name_plural = _('Afiliados')
        ordering = ('usuario',)
        permissions = [
            ("add_afldo_usuarios_afiliados", "Can add afiliado usuarios"),
            ("change_afldo_usuarios_afiliados", "Can change afiliado usuarios"),
            ("delete_afldo_usuarios_afiliados", "Can delete afiliado usuarios"),
            ("view_afldo_usuarios_afiliados", "Can view afiliado usuarios"),
        ]