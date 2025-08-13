from django.core.validators import URLValidator
from django.db import models
from django.utils.translation import gettext_lazy as _
from django.utils.text import slugify

from infrastructure.models.baseModel import Modelo
from infrastructure.models.categories import Categorias
from infrastructure.models.citys import Ciudades
from infrastructure.models.countries import Paises
from infrastructure.models.courses import Cursos
from infrastructure.models.hostingServices import ServiciosAlojamiento
from infrastructure.models.institution import Institucion
from infrastructure.models.multimedia import Multimedia


class Sedes(Modelo):
    ESTADO = (('C', _('Completo')), ('I', _('Incompleto')))

    ESTATUS = (('A', _('Activo')), ('I', _('Inactivo')))

    nombre = models.CharField(
        max_length=200, verbose_name=_('Nombre de la Sede'))
    url = models.SlugField(max_length=250, default='', null=False, blank=False)
    descripcion = models.TextField(
        null=False, blank=False, verbose_name=_('Descripción'))
    direccion = models.TextField(verbose_name=_('Dirección'))
    edad_minima = models.IntegerField(verbose_name=_('Edad Minima'))
    principal = models.BooleanField(default=False, verbose_name=_('Principal'))
    cantidad_salon = models.IntegerField(verbose_name=_('Cantidad de Aulas'))
    alumno_salon = models.IntegerField(verbose_name=_('Cantidad de Alumnos'))
    capacidad_alumnos = models.IntegerField(
        verbose_name=_('Cantidad de Alumnos por Aula'))
    url_video = models.TextField(
        null=True,
        blank=True,
        validators=[URLValidator()],
        verbose_name=_('url youtube'))
    celular = models.CharField(
        max_length=50,
        null=True,
        blank=True,
        verbose_name=_('Teléfono Celular'))
    telefono = models.CharField(
        max_length=50, null=True, blank=True, verbose_name=_('Teléfono Fijo'))
    correo = models.EmailField(
        max_length=80, null=True, blank=True, verbose_name=_('Correo'))
    iframe_ubicacion = models.CharField(
        max_length=300,
        null=False,
        blank=False,
        verbose_name=_('Ubicación Google Maps'))
    alojamiento = models.BooleanField(
        default=False, verbose_name=_('¿Ofrece alojamiento?'))
    servicios = models.ManyToManyField(ServiciosAlojamiento, verbose_name=_('Servicios'))
    categoria = models.ManyToManyField(
        Categorias, verbose_name=_('Categorías'))
    multimedia = models.ManyToManyField(Multimedia)
    banner = models.ForeignKey(
        Multimedia,
        related_name='sedes_banner',
        on_delete=models.PROTECT,
        verbose_name=_('Banner'))
    catalogo = models.ForeignKey(
        Multimedia,
        null=True,
        blank=True,
        related_name='sedes_catalogo',
        on_delete=models.SET_NULL,
        verbose_name=_('Catalogo'))
    portada_catalogo = models.ForeignKey(
        Multimedia,
        null=True,
        blank=True,
        related_name='sedes_portada',
        on_delete=models.SET_NULL,
        verbose_name=_('Portada Catálogo'))
    video = models.ForeignKey(
        Multimedia,
        null=True,
        blank=True,
        related_name='sedes_video',
        on_delete=models.SET_NULL,
        verbose_name=_('Video'))
    premios = models.ManyToManyField(Multimedia, related_name='sedes_premios')
    pais = models.ForeignKey(Paises, on_delete=models.PROTECT, related_name='sedes_paises', verbose_name=_('Pais'))
    ciudad = models.ForeignKey(Ciudades, on_delete=models.PROTECT, verbose_name=_('Ciudad'))
    institucion = models.ForeignKey(Institucion, on_delete=models.PROTECT, verbose_name=_('Institución'))

    estado_carga = models.CharField(
        max_length=1,
        choices=ESTADO,
        default='G',
        verbose_name=_('Estado Carga'))

    estatus = models.CharField(
        max_length=1, choices=ESTATUS, default='A', verbose_name=_('Estatus'))
    publicado_sede = models.BooleanField(
        null=False, blank=False, default=0, verbose_name=_('Publicado'))
    cursos = models.ManyToManyField(
        Cursos, related_name='cursos', through='CursosSedes')
    is_featured = models.BooleanField(
        "Mostrar en carga inicial", default=False)
    campus = models.BooleanField(
        null=False, blank=False, default=False, verbose_name=_('Es Campus'))
    created_at = models.DateTimeField(
        auto_now_add=True, editable=False, verbose_name=_('Fecha de Creación'))
    update_at = models.DateTimeField(
        auto_now=True,
        editable=False,
        verbose_name=_('Fecha de Actualización'))
    precios_iguales = models.ForeignKey("Sedes", null=True, blank=True,on_delete=models.PROTECT)
    clonado_alojamiento = models.BooleanField(default=False, verbose_name=_('Clon de precios en Alojamientos'))
    clonado_recargos = models.BooleanField(default=False, verbose_name=_('Clon de precios en Recargos'))
    clonado_fijos = models.BooleanField(default=False, verbose_name=_('Clon de precios en Costos Fijos'))
    clonado_servicios = models.BooleanField(default=False, verbose_name=_('Clon de precios en Servicios'))
    programas_disponibles= models.TextField(null=True, blank=True, default='', verbose_name=_('Programas Disponibles'))
    costo_aproximado = models.CharField(max_length=255, null=True, blank=True, default='', verbose_name=_('Estado Carga'))

    def save(self, *args, **kwargs):
        self.url = slugify(self.institucion.nombre[:50] + self.nombre[:200])
        super(Sedes, self).save(*args, **kwargs)

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'sedes'
        verbose_name = _('Sede')
        verbose_name_plural = _('Sedes')
        get_latest_by = 'created_at'