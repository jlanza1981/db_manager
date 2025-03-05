from django.db import models
from django.utils.translation import gettext_lazy as _
from django.utils.text import slugify

from infrastructure.models.softDeletionModel import SoftDeletionModel
from infrastructure.models.citys import Ciudades
from infrastructure.models.countries import Paises
from infrastructure.models.furniture import Mobiliarios
from infrastructure.models.headquarters import Sedes
from infrastructure.models.hobbies import Hobbies
from infrastructure.models.hostingServices import ServiciosAlojamiento
from infrastructure.models.multimedia import Multimedia
from infrastructure.models.paymentPlan import PlanPago
from infrastructure.models.pets import Mascotas
from infrastructure.models.immovablesType import InmueblesTipo
from infrastructure.models.users import Usuarios


class Inmuebles(SoftDeletionModel):
    ESTATUS_CHOICES = (('P', _('Pendiente')), ('A', _('Aprobado')),
                       ('R', _('Reprobado')), ('I', _('Inactivo')),
                       ('C', _('Comfirmado')))

    url = models.SlugField(max_length=250, null=False, blank=False)
    nombre_inmueble = models.TextField(
        null=False, blank=False, verbose_name=_('Nombre del alojamiento'))
    descripcion = models.TextField(
        null=False, blank=False, verbose_name=_('Descripción del alojamiento'))
    disponible = models.BooleanField(
        null=False,
        blank=False,
        default=True,
        verbose_name=_('disponibilidad del alojamiento'))
    estatus = models.CharField(
        choices=ESTATUS_CHOICES,
        default='P',
        max_length=1,
        null=True,
        blank=True,
        verbose_name=_('Estatus'))
    tipo_inmuebles = models.ForeignKey(
        InmueblesTipo,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        verbose_name=_('tipo de alojamiento'))
    pais = models.ForeignKey(
        Paises,
        on_delete=models.PROTECT,
        null=False,
        blank=False,
        verbose_name=_('país'))
    ciudad = models.ForeignKey(
        Ciudades,
        on_delete=models.PROTECT,
        null=False,
        blank=False,
        verbose_name=_('ciudad'))
    banner = models.ForeignKey(
        Multimedia,
        related_name='banner',
        null=True,
        blank=True,
        on_delete=models.PROTECT,
        verbose_name=_('Banner'))
    banner_video = models.ForeignKey(
        Multimedia,
        related_name='banner_video',
        null=True,
        blank=True,
        on_delete=models.PROTECT,
        verbose_name=_('Banner Video'))
    idioma = models.TextField(null=False, blank=False)
    capacidad_personas = models.IntegerField(
        default=0, null=False, blank=False)
    ##ubicacion = models.TextField(null=False, blank=False, default='')
    ubicacion = models.URLField(
        max_length=300,
        null=False,
        blank=False,
        verbose_name=_('Ubicación Google Maps Embed'))
    mobiliario = models.ManyToManyField(
        Mobiliarios, through='InmueblesMobiliario')
    servicios = models.ManyToManyField(ServiciosAlojamiento)
    hobbies = models.ManyToManyField(Hobbies)
    mascotas = models.ManyToManyField(Mascotas, blank=True)
    direccion = models.TextField(verbose_name=_('dirección del alojamiento'))
    normas = models.TextField(
        null=True, blank=True, verbose_name=_('normas del alojamiento'))
    planes = models.ManyToManyField(PlanPago)
    respondido = models.BooleanField(
        null=False, blank=False, default=True, verbose_name=_('respondido'))
    arrendatario = models.ForeignKey(Usuarios, on_delete=models.PROTECT)
    multimedia = models.ManyToManyField(Multimedia)
    instituciones = models.ManyToManyField(
        Sedes, through='InmueblesInstituciones')


    def __str__(self):
        return self.nombre_inmueble

    def save(self, *args, **kwargs):
        self.url = "{0}-{1}".format(
            slugify(self.nombre_inmueble[:250]), self.pk)
        super(Inmuebles, self).save(*args, **kwargs)

    def get_absolute_url(self):
        from django.urls import reverse_lazy
        return reverse_lazy(
            'website:alojamientos-detail', args=[str(self.url)])

    class Meta:
        db_table = 'inmuebles'
        verbose_name = _('Inmueble')
        verbose_name_plural = _('Inmuebles')