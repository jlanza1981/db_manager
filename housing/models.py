from django.db import models
from django.utils.translation import gettext_lazy as _
from django.utils.text import slugify
from core.models import BaseModel, SoftDeletionModel  # usar soft delete central
from share.pathAndRename import path_and_rename
import warnings


# ===== English canonical models (managed False: tablas existentes) =====
class PropertyType(SoftDeletionModel):
    url = models.SlugField(max_length=250)
    descripcion = models.CharField(max_length=60, verbose_name=_('Descripción'))
    resumen = models.TextField(null=True, blank=True, default='', verbose_name=_('Descripci��n adicional'))
    multimedia = models.ForeignKey('media.Multimedia', related_name='multimedia_inmuebles_tipo', blank=True, null=True, on_delete=models.PROTECT)
    galeria = models.ManyToManyField('media.Multimedia', blank=True, related_name='galeria', default=True)

    class Meta:
        db_table = 'alojamiento_inmuebles_tipo'
        managed = False
        verbose_name = _('Property Type')
        verbose_name_plural = _('Property Types')
    def __str__(self):
        return self.descripcion
    def save(self, *args, **kwargs):
        self.url = slugify(self.descripcion[:250])
        super().save(*args, **kwargs)

class Property(SoftDeletionModel):
    STATUS = (
        ('P', _('Pendiente')),
        ('A', _('Aprobado')),
        ('R', _('Rechazado')),
        ('I', _('Inactivo')),
        ('C', _('Confirmado'))
    )
    url = models.SlugField(max_length=250)
    nombre = models.TextField(verbose_name=_('Nombre del Alojamiento'))
    descripcion = models.TextField(verbose_name=_('Descripción del Alojamiento'))
    disponible = models.BooleanField(default=True, verbose_name=_('Disponibilidad'))
    estatus = models.CharField(choices=STATUS, default='P', max_length=1, null=True, blank=True, verbose_name=_('Estatus'))
    tipo_inmueble = models.ForeignKey('housing.PropertyType', null=True, blank=True, on_delete=models.PROTECT, verbose_name=_('Tipo de Inmueble'))
    pais = models.ForeignKey('geography.Country', on_delete=models.PROTECT, verbose_name=_('País'))
    ciudad = models.ForeignKey('geography.City', on_delete=models.PROTECT, verbose_name=_('Ciudad'))
    banner = models.ForeignKey('media.Multimedia', related_name='banner', null=True, blank=True, on_delete=models.PROTECT, verbose_name=_('Banner'))
    banner_video = models.ForeignKey('media.Multimedia', related_name='banner_video', null=True, blank=True, on_delete=models.PROTECT, verbose_name=_('Banner Video'))
    idioma = models.TextField(verbose_name=_('Idioma'))
    capacidad = models.IntegerField(default=0, verbose_name=_('Capacidad'))
    ubicacion = models.URLField(max_length=300, verbose_name=_('Ubicación Google Maps'))
    mobiliario = models.ManyToManyField('housing.Furniture', through='housing.PropertyFurniture', verbose_name=_('Mobiliario'))
    servicios = models.ManyToManyField('services.FacilityBenefits', verbose_name=_('Servicios'))
    hobbies = models.ManyToManyField('housing.Hobbies', verbose_name=_('Hobbies'))
    mascotas = models.ManyToManyField('housing.Pets', blank=True, verbose_name=_('Mascotas'))
    direccion = models.TextField(verbose_name=_('Dirección'))
    reglas = models.TextField(null=True, blank=True, verbose_name=_('Reglas'))
    planes_pago = models.ManyToManyField('finance.HostingPaymentPlan', verbose_name=_('Planes de Pago'))
    respondido = models.BooleanField(default=True, verbose_name=_('Respondido'))
    arrendador = models.ForeignKey('core.User', on_delete=models.PROTECT, verbose_name=_('Arrendador'))
    multimedia = models.ManyToManyField('media.Multimedia', verbose_name=_('Multimedia'))
    instituciones = models.ManyToManyField('infrastructure.Sedes', through='housing.PropertyInstitutionLink', verbose_name=_('Instituciones'))

    class Meta:
        db_table = 'inmuebles'
        managed = False
        verbose_name = _('Property')
        verbose_name_plural = _('Properties')
    def __str__(self):
        return self.nombre
    def save(self, *args, **kwargs):
        self.url = f"{slugify(self.nombre[:250])}-{self.pk}"
        super().save(*args, **kwargs)

class PropertyInstitutionLink(BaseModel):
    mapa_guia = models.ForeignKey('media.Multimedia', related_name='distancia_institucion', on_delete=models.PROTECT, verbose_name=_('Mapa Guía'))
    mapa_metro = models.ForeignKey('media.Multimedia', related_name='pasos_llegar', on_delete=models.PROTECT, verbose_name=_('Mapa Metro'))
    pasos = models.URLField(max_length=300, verbose_name=_('Cómo llegar a la institución'))
    distancia_aproximada = models.TextField(max_length=300, verbose_name=_('Distancia Aproximada a la Institución'))
    institucion = models.ForeignKey('institutions.Campus', on_delete=models.PROTECT, verbose_name=_('Institución'))
    inmueble = models.ForeignKey('housing.Property', on_delete=models.PROTECT, verbose_name=_('Inmueble'))

    class Meta:
        db_table = 'inmuebles_instituciones'
        managed = False
        verbose_name = _('Property Institution Link')
        verbose_name_plural = _('Property Institution Links')

class PropertyFurniture(BaseModel):
    cantidad = models.IntegerField(default=0, verbose_name=_('Cantidad'))
    mobiliario = models.ForeignKey('housing.Furniture', on_delete=models.PROTECT, verbose_name=_('Mobiliario'))
    inmueble = models.ForeignKey('housing.Property', on_delete=models.PROTECT, verbose_name=_('Inmueble'))

    class Meta:
        db_table = 'inmuebles_mobiliario'
        managed = False
        verbose_name = _('Property Furniture')
        verbose_name_plural = _('Property Furniture Items')

class Hobbies(BaseModel):
    descripcion = models.TextField(
        null=False, blank=False, verbose_name=_('Descripción del hobbie'))
    def __str__(self):
        return self.descripcion
    class Meta:
        db_table = 'alojamiento_hobbies'
        verbose_name = _('hobby')
        verbose_name_plural = _('hobbies')

class Pets(BaseModel):
    descripcion = models.TextField(null=False, blank=False, verbose_name=_('Nombre de Macosta'))
    def __str__(self):
        return self.descripcion
    class Meta:
        db_table = 'alojamiento_mascota'
        verbose_name = _('mascota')
        verbose_name_plural = _('mascotas')

class Furniture(BaseModel):
    def rename_archivo(self, filename):
        return path_and_rename("servicios", filename)
    descripcion = models.TextField(max_length=80, verbose_name=_('Descripción'))
    archivo = models.FileField(null=True, blank=True, upload_to=rename_archivo, verbose_name=_('Archivo'))
    def __str__(self):
        return self.descripcion
    class Meta:
        db_table = 'mobiliarios'
        verbose_name = _('Mobiliario')
        verbose_name_plural = _('Mobiliarios')

class RatingAccommodation(BaseModel):
    usuarios = models.ManyToManyField('core.User', related_name='rating_alojamiento_usuarios')
    calificacion_usuario = models.DecimalField(max_digits=2, decimal_places=1)
    calificacion = models.DecimalField(max_digits=2, decimal_places=1)
    inmueble = models.ForeignKey('housing.Property', on_delete=models.CASCADE)

    class Meta:
        db_table = 'rating_alojamiento'
        verbose_name = _('Calificación del Alojamiento')
        verbose_name_plural = _('Calificaciones del Alojamiento')

# ===== Legacy Spanish proxy names (se mantienen) =====
class RatingAlojamiento(RatingAccommodation):
    class Meta:
        proxy = True
        verbose_name = _('Calificación del Alojamiento (legacy)')
        verbose_name_plural = _('Calificaciones del Alojamiento (legacy)')

class InmueblesTipo(PropertyType):
    class Meta:
        proxy = True
        verbose_name = _('Tipo de Inmueble (legacy)')
        verbose_name_plural = _('Tipos de Inmueble (legacy)')
class Inmuebles(Property):
    class Meta:
        proxy = True
        verbose_name = _('Inmueble (legacy)')
        verbose_name_plural = _('Inmuebles (legacy)')
class InmueblesInstituciones(PropertyInstitutionLink):
    class Meta:
        proxy = True
        verbose_name = _('Inmueble Institución (legacy)')
        verbose_name_plural = _('Inmuebles Instituciones (legacy)')
class InmueblesMobiliario(PropertyFurniture):
    class Meta:
        proxy = True
        verbose_name = _('Inmueble Mobiliario (legacy)')
        verbose_name_plural = _('Inmuebles Mobiliario (legacy)')
