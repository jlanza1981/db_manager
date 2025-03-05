from django.db import models
from django.utils.text import slugify
from django.utils.translation import gettext_lazy as _

from infrastructure.models.softDeletionModel import SoftDeletionModel
from infrastructure.models.categories import Categorias
from infrastructure.models.intensity import Intensidad
from infrastructure.models.typesCredentials import TiposCredenciales


class Cursos(SoftDeletionModel):
    ESTATUS = (('A', _('Activo')), ('I', _('Inactivo')))

    nombre = models.CharField(
        max_length=60, verbose_name=_('Nombre del curso Español'))
    nombre_ingles = models.CharField(max_length=60, null=True, blank=True, default='', verbose_name=_('Nombre del curso en Inglés'))
    url = models.SlugField(max_length=250, default='', null=False, blank=False)
    ruta_escuela = models.CharField(
        max_length=300,
        null=True,
        blank=True,
        verbose_name=_('URL de la escuela'))
    descripcion = models.TextField(
        null=False, blank=False, verbose_name=_('Descripción'))
    titulo = models.CharField(max_length=60, verbose_name=_('Titulo'))
    # activo = models.BooleanField(default=False, verbose_name=_('Activo'))
    categoria = models.ForeignKey(
        Categorias, on_delete=models.CASCADE, verbose_name=_('Curso'))
    intensidad = models.ManyToManyField(
        Intensidad,
        verbose_name=_('Intensidades'),
        related_name='curso_intensidad')
    semestres = models.IntegerField(
        default=0, null=False, blank=False, verbose_name=_('Semestres'))
    requerimiento = models.IntegerField(
        default=0,
        null=False,
        blank=False,
        verbose_name=_('Requerimiento minimo'))
    credencial = models.ForeignKey(
        TiposCredenciales,
        null=True,
        blank=True,
        default=None,
        on_delete=models.CASCADE,
        verbose_name=_('Tipo de Credencial'))
    estatus = models.CharField(
        max_length=1, choices=ESTATUS, default='A', verbose_name=_('Estatus'))
    preferencial = models.BooleanField(
        default=False, verbose_name=_('Preferencial'))
    publicado = models.BooleanField(default=True, verbose_name=_('Publicado'))

    def save(self, *args, **kwargs):
        self.url = slugify(self.nombre[:250])
        super(Cursos, self).save(*args, **kwargs)

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'cursos'
        verbose_name = _('Curso')
        verbose_name_plural = _('Cursos')
        get_latest_by = 'created_at'