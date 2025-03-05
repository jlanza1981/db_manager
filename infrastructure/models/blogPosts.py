import datetime

from django.core.validators import URLValidator
from django.db import models
from django.utils.translation import gettext_lazy as _
from django.utils.text import slugify

from infrastructure.models.author import Autor
from infrastructure.models.baseModel import Modelo
from infrastructure.models.blogCategories import BlogCategoria
from infrastructure.models.countries import Paises
from infrastructure.models.multimedia import Multimedia
STATUS_CHOICES = (
    ('', _('Seleccione')),
    (1, _('Borrador')),
    (2, _('Publicado')),
    (3, _('Lista para Edición')),
)

TIPO_CHOICES = (
    ('', _('Seleccione')),
    (1, _('LC')),
    (2, _('EXPO-MUNDO')),
)
class BlogPost(Modelo):
    titulo = models.CharField(
        max_length=200, null=False, blank=False, verbose_name=_('Titulo'))
    titulo_corto = models.CharField(max_length=300, null=True, blank=True, verbose_name=_('Titulo SEO'))
    slug = models.SlugField(_('slug'), max_length=250, unique_for_date='fecha_publicacion')
    sumario = models.TextField(verbose_name=_('Subtitulo'))
    imagen_index = models.ForeignKey(
        Multimedia,
        related_name='imagen_index',
        on_delete=models.PROTECT,
        null=True)
    detalle = models.TextField(verbose_name=_('Cuerpo de la Noticia'))
    estado = models.IntegerField(
        verbose_name=_('Estatus'), choices=STATUS_CHOICES, default=2)
    dueno = models.IntegerField(
        verbose_name=_('Pertenece A'), null=True, blank=True, choices=TIPO_CHOICES, default=2)
    fecha_publicacion = models.DateTimeField(
        verbose_name=_('Fecha de Publicacion'), default=datetime.datetime.now)
    categorias = models.ManyToManyField(BlogCategoria, blank=True)
    multimedia = models.ManyToManyField(Multimedia)
    pais = models.ForeignKey(
        Paises,
        null=True,
        blank=True,
        related_name='post_pais',
        on_delete=models.CASCADE,
        verbose_name=_('Pais'))
    autor = models.ForeignKey(
        Autor,
        null=True,
        blank=True,
        on_delete=models.PROTECT,
        verbose_name=_('Escrito por:'))
    activo = models.BooleanField(
        default=True, null=False, blank=False, verbose_name=_('Activo'))
    visitas = models.IntegerField(
        verbose_name=_('Cantidad de Visitas'), default=0)
    url_video = models.TextField(
        null=True,
        blank=True,
        validators=[URLValidator()],
        verbose_name=_('Video Youtube'), default='')
    titulo_video = models.CharField(max_length=200, null=True, blank=True, default='',
                                    verbose_name=_('Titulo del Video de Youtube'))

    def save(self, *args, **kwargs):
        self.slug = slugify(self.titulo_corto[:250])
        super(BlogPost, self).save(*args, **kwargs)


    def __str__(self):
        return u'%s' % self.titulo

    def get_previous_post(self):
        return self.get_previous_by_publish(estado__gte=2)

    def get_next_post(self):
        return self.get_next_by_publish(estado__gte=2)

    class Meta:
        verbose_name = _('post')
        verbose_name_plural = _('posts')
        db_table = 'blog_posts'
        ordering = ('-fecha_publicacion',)
        get_latest_by = 'fecha_publicacion'