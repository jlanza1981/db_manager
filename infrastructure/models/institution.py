from django.core.validators import URLValidator
from django.db import models
from django.utils.translation import gettext_lazy as _
from django.utils.text import slugify

from infrastructure.models.baseModel import Modelo
from infrastructure.models.multimedia import Multimedia

ESTADO = (
    ('G', _('Datos Generales')),
    ('S', _('Cargó sedes')),
    ('A', _('Asoció cursos a las sedes')),
    ('F', _('Fin'))
)

ESTATUS = (
    ('A', _('Activo')),
    ('P', _('Pendiente')),
    ('I', _('Inactivo')),
    ('C', _('Comfirmado'))
)

class Institucion(Modelo):
    nombre = models.CharField(
        max_length=200,
        null=False,
        blank=False,
        verbose_name=_('Nombre de la Institución'))
    url = models.SlugField(max_length=250, default='', null=False, blank=False)
    logo = models.ForeignKey(Multimedia, on_delete=models.CASCADE, verbose_name=_('Logo'))
    video = models.ForeignKey(
        Multimedia,
        null=True,
        related_name='archivo_video',
        on_delete=models.SET_NULL,
        verbose_name=_('Video'))
    url_video = models.TextField(
        null=True,
        blank=True,
        validators=[URLValidator()],
        verbose_name=_('url youtube'))
    catalogo = models.ForeignKey(
        Multimedia,
        null=True,
        related_name='archivo_catalogo',
        on_delete=models.SET_NULL,
        verbose_name=_('Catalogo'))
    descripcion = models.TextField(
        null=False, blank=False, verbose_name=_('Descripción'))
    terminos = models.TextField(
        null=False, blank=False, verbose_name=_('Terminos'))
    privado = models.BooleanField(default=True, verbose_name=_('Privado'))
    estado_carga = models.CharField(
        max_length=1,
        choices=ESTADO,
        default='G',
        verbose_name=_('Estado Carga'))
    estatus = models.CharField(
        max_length=1, choices=ESTATUS, default='A', verbose_name=_('Estatus'))
    publicado = models.BooleanField(
        null=False, blank=False, default=0, verbose_name=_('Publicado'))

    def save(self, *args, **kwargs):
        self.url = slugify(self.nombre[:250])
        super(Institucion, self).save(*args, **kwargs)

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'institucion'
        verbose_name = _('Institución')
        verbose_name_plural = _('Instituciones')
        get_latest_by = 'created_at'