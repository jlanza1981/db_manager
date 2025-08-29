from django.db import models
from django.utils.translation import gettext_lazy as _
from django.utils.text import slugify
from core.models import BaseModel, SoftDeletionModel  # usar soft delete central
from share.choices.choices import ACCOMMODATION_STATUS_CHOICES
from share.pathAndRename import path_and_rename

def furniture_archive_upload_to(instance, filename):
    return path_and_rename('servicios', filename)

class PropertyType(SoftDeletionModel):
    url = models.SlugField(max_length=250)
    descripcion = models.CharField(max_length=60, verbose_name=_('Descripción'))
    sintesis = models.TextField(null=True, blank=True, default='', verbose_name=_('Descripcion adicional'))
    multimedia = models.ForeignKey('media.Multimedia', blank=True, null=True, on_delete=models.PROTECT, verbose_name=_('Multimedia'), related_name='property_type_multimedia')
    galeria = models.ManyToManyField('media.Multimedia', blank=True, related_name='galeria', default=True)

    def __str__(self):
        return self.descripcion

    def save(self, *args, **kwargs):
        self.url = slugify(self.descripcion[:250])
        super().save(*args, **kwargs)

    class Meta:
        db_table = 'alojamiento_inmuebles_tipo'
        managed = False
        verbose_name = _('Property Type')
        verbose_name_plural = _('Property Types')

class Property(SoftDeletionModel):
    url = models.SlugField(max_length=250)
    nombre_inmueble = models.TextField(verbose_name=_('Nombre del Alojamiento'))
    descripcion = models.TextField(verbose_name=_('Descripción del Alojamiento'))
    disponible = models.BooleanField(default=True, verbose_name=_('Disponibilidad'))
    estatus = models.CharField(choices=ACCOMMODATION_STATUS_CHOICES , default='P', max_length=1, null=True, blank=True, verbose_name=_('Estatus'))
    tipo_inmuebles = models.ForeignKey('housing.PropertyType', null=True, blank=True, on_delete=models.PROTECT, verbose_name=_('Tipo de Inmueble'), related_name='property_type_property')
    pais = models.ForeignKey('geography.Countries', on_delete=models.PROTECT, verbose_name=_('País'), related_name='property_country')
    ciudad = models.ForeignKey('geography.Cities', on_delete=models.PROTECT, verbose_name=_('Ciudad'), related_name='property_city')
    banner = models.ForeignKey('media.Multimedia', related_name='property_banner', null=True, blank=True, on_delete=models.PROTECT, verbose_name=_('Banner'))
    banner_video = models.ForeignKey('media.Multimedia', related_name='property_banner_video', null=True, blank=True, on_delete=models.PROTECT, verbose_name=_('Banner Video'))
    idioma = models.TextField(verbose_name=_('Idioma'))
    capacidad_personas = models.IntegerField(default=0, verbose_name=_('Capacidad'))
    ubicacion = models.URLField(max_length=300, verbose_name=_('Ubicación Google Maps'))
    mobiliario = models.ManyToManyField('housing.Furniture', through='housing.PropertyFurniture', verbose_name=_('Mobiliario'))
    servicios = models.ManyToManyField('services.FacilityBenefits', verbose_name=_('Servicios'))
    hobbies = models.ManyToManyField('housing.Hobbies', verbose_name=_('Hobbies'))
    mascotas = models.ManyToManyField('housing.Pets', blank=True, verbose_name=_('Mascotas'))
    direccion = models.TextField(verbose_name=_('Dirección'))
    normas = models.TextField(null=True, blank=True, verbose_name=_('Reglas'))
    planes = models.ManyToManyField('finance.HostingPaymentPlan', verbose_name=_('Planes de Pago'))
    respondido = models.BooleanField(default=True, verbose_name=_('Respondido'))
    arrendatario = models.ForeignKey('core.User', on_delete=models.PROTECT, verbose_name=_('Arrendador'))
    multimedia = models.ManyToManyField('media.Multimedia', verbose_name=_('Multimedia'))
    instituciones = models.ManyToManyField('institutions.Campus', through='housing.PropertyInstitutionLink', verbose_name=_('Instituciones'))

    def __str__(self):
        return self.nombre_inmueble

    def save(self, *args, **kwargs):
        self.url = f"{slugify(self.nombre_inmueble[:250])}-{self.pk}"
        super().save(*args, **kwargs)

    class Meta:
        db_table = 'inmuebles'
        verbose_name = _('Property')
        verbose_name_plural = _('Properties')

class PropertyInstitutionLink(BaseModel):
    mapa_guia = models.ForeignKey('media.Multimedia', on_delete=models.PROTECT, verbose_name=_('Mapa Guía'), related_name='property_institution_link_map_guide')
    mapa_metro = models.ForeignKey('media.Multimedia',on_delete=models.PROTECT, verbose_name=_('Mapa Metro'), related_name='property_institution_link_map_metro')
    pasos_pasos = models.URLField(max_length=300, verbose_name=_('Cómo llegar a la institución'))
    distancia_aprox = models.TextField(max_length=300, verbose_name=_('Distancia Aproximada a la Institución'))
    institucion = models.ForeignKey('institutions.Campus', on_delete=models.PROTECT, verbose_name=_('Institución'), related_name='property_institution_link_campus')
    alojamiento = models.ForeignKey('housing.Property', on_delete=models.PROTECT, verbose_name=_('Inmueble'), related_name='property_institution_link_property')

    class Meta:
        db_table = 'inmuebles_instituciones'
        verbose_name = _('Enlace Institución Propiedad')
        verbose_name_plural = _('Enlace Institución Propiedad')

class PropertyFurniture(BaseModel):
    cantidad = models.IntegerField(default=0, verbose_name=_('Cantidad'))
    mobiliario = models.ForeignKey('housing.Furniture', on_delete=models.PROTECT, verbose_name=_('Mobiliario'), related_name='property_furniture_furniture')
    inmueble = models.ForeignKey('housing.Property', on_delete=models.PROTECT, verbose_name=_('Inmueble'), related_name='property_furniture_property')

    class Meta:
        db_table = 'inmuebles_mobiliario'
        verbose_name = _('Mobiliario de la propiedad')
        verbose_name_plural = _('Mobiliarios de la propiedad')

class Hobbies(BaseModel):
    descripcion = models.TextField(null=False, blank=False, verbose_name=_('Descripción del hobbie'))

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
    descripcion = models.TextField(max_length=80, verbose_name=_('Descripción'))
    archivo = models.FileField(null=True, blank=True, upload_to=furniture_archive_upload_to, verbose_name=_('Archivo'))

    def __str__(self):
        return self.descripcion

    class Meta:
        db_table = 'mobiliarios'
        verbose_name = _('Mobiliario')
        verbose_name_plural = _('Mobiliarios')

class RatingAccommodation(BaseModel):
    usuarios = models.ManyToManyField('core.User', related_name='rating_accommodation_users', verbose_name=_('Usuarios'))
    user_rating = models.DecimalField(max_digits=2, decimal_places=1)
    rating = models.DecimalField(max_digits=2, decimal_places=1)
    inmueble = models.ForeignKey('housing.Property', on_delete=models.PROTECT, verbose_name=_('Inmueble'), related_name='rating_accommodation_property')

    class Meta:
        db_table = 'rating_alojamiento'
        verbose_name = _('Calificación del Alojamiento')
        verbose_name_plural = _('Calificaciones del Alojamiento')