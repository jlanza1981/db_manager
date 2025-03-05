from django.db import models
from django.utils.translation import gettext_lazy as _
from django.utils.text import slugify

from infrastructure.models.baseModel import Modelo

class BlogCategoria(Modelo):
    TIPO = (('', _('Seleccione')),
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
        super(BlogCategoria, self).save(*args, **kwargs)

    class Meta:
        verbose_name = _('categoria del blog')
        verbose_name_plural = _('categorias del blog')
        db_table = 'blog_categoria'
        ordering = ('titulo', )