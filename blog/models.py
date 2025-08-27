from django.db import models
from django.utils.translation import gettext_lazy as _
from django.utils.text import slugify
from django.core.validators import URLValidator
import datetime

from core.models import BaseModel
from geography.models import Paises
from media.models import Multimedia  # actualizado a la nueva app central

class Author(BaseModel):
    nombre = models.CharField(max_length=200, null=False, blank=False, verbose_name=_('Nombre'))
    apellido = models.CharField(max_length=200, null=False, blank=False, verbose_name=_('Apellido'))
    cedula = models.CharField(
        max_length=15,
        null=True,
        blank=True,
        db_index=True,
        unique=True,
        verbose_name=_('Documento de Identidad'))
    telefono = models.CharField(max_length=20, null=True, blank=True, verbose_name=_('Teléfono'))
    correo = models.EmailField(
        max_length=80,
        null=False,
        blank=False,
        db_index=True,
        unique=True,
        verbose_name=_('Correo Electronico'))
    activo = models.BooleanField(default=True, verbose_name=_('Activo'))
    pais = models.ForeignKey(
        Paises,
        null=True,
        blank=True,
        on_delete=models.PROTECT,
        verbose_name=_('Pais de Origen'))

    def __str__(self):
        return f"{self.nombre}{self.apellido}"  # Conserva comportamiento previo

    class Meta:
        verbose_name = _('Autor')
        verbose_name_plural = _('Autores')
        db_table = 'blog_autor'
        managed = False  # Tabla ya existente

class BlogCategory(BaseModel):
    TIPO = (
        ('', _('Seleccione')),
        ('A', _('Alojamientos')),
        ('C', _('Conferencias')),
        ('E', _('Educación')),
        ('D', _('Educación a Distancia')),
        ('O', _('Opinión')),
        ('R', _('Recreación')),
        ('S', _('Salud'))
    )

    titulo = models.CharField(verbose_name=_('titulo'), max_length=100)
    slug = models.SlugField(verbose_name=_('slug'), unique=True)
    tipo = models.CharField(max_length=1, default='', null=False, blank=False, db_index=True, choices=TIPO)

    def save(self, *args, **kwargs):
        self.slug = slugify(self.titulo)
        super().save(*args, **kwargs)

    class Meta:
        verbose_name = _('categoria del blog')
        verbose_name_plural = _('categorias del blog')
        db_table = 'blog_categoria'
        ordering = ('titulo', )
        managed = False  # Tabla ya existente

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

class BlogPost(BaseModel):
    titulo = models.CharField(max_length=200, null=False, blank=False, verbose_name=_('Titulo'))
    titulo_corto = models.CharField(max_length=300, null=True, blank=True, verbose_name=_('Titulo SEO'))
    slug = models.SlugField(_('slug'), max_length=250, unique_for_date='fecha_publicacion')
    sumario = models.TextField(verbose_name=_('Subtitulo'))
    imagen_index = models.ForeignKey(
        'media.Multimedia',
        related_name='imagen_index',
        on_delete=models.PROTECT,
        null=True)
    detalle = models.TextField(verbose_name=_('Cuerpo de la Noticia'))
    estado = models.IntegerField(verbose_name=_('Estatus'), choices=STATUS_CHOICES, default=2)
    dueno = models.IntegerField(verbose_name=_('Pertenece A'), null=True, blank=True, choices=TIPO_CHOICES, default=2)
    fecha_publicacion = models.DateTimeField(verbose_name=_('Fecha de Publicacion'), default=datetime.datetime.now)
    categorias = models.ManyToManyField(BlogCategory, blank=True)
    multimedia = models.ManyToManyField(Multimedia)
    pais = models.ForeignKey(
        Paises,
        null=True,
        blank=True,
        related_name='post_pais',
        on_delete=models.CASCADE,
        verbose_name=_('Pais'))
    autor = models.ForeignKey(
        Author,
        null=True,
        blank=True,
        on_delete=models.PROTECT,
        verbose_name=_('Escrito por:'))
    activo = models.BooleanField(default=True, null=False, blank=False, verbose_name=_('Activo'))
    visitas = models.IntegerField(verbose_name=_('Cantidad de Visitas'), default=0)
    url_video = models.TextField(
        null=True,
        blank=True,
        validators=[URLValidator()],
        verbose_name=_('Video Youtube'), default='')
    titulo_video = models.CharField(max_length=200, null=True, blank=True, default='', verbose_name=_('Titulo del Video de Youtube'))

    def save(self, *args, **kwargs):
        if self.titulo_corto:
            self.slug = slugify(self.titulo_corto[:250])
        else:
            self.slug = slugify(self.titulo[:250])
        super().save(*args, **kwargs)

    def get_previous_post(self):
        try:
            return self.get_previous_by_fecha_publicacion(estado__gte=2)
        except Exception:
            return None

    def get_next_post(self):
        try:
            return self.get_next_by_fecha_publicacion(estado__gte=2)
        except Exception:
            return None

    def __str__(self):
        return f"{self.titulo}"

    class Meta:
        verbose_name = _('post')
        verbose_name_plural = _('posts')
        db_table = 'blog_posts'
        ordering = ('-fecha_publicacion',)
        get_latest_by = 'fecha_publicacion'
        managed = False  # Tabla ya existente
