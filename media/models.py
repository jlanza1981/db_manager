from django.db import models
from django.utils.translation import gettext_lazy as _

from core.models import BaseModel

class MediaFile(BaseModel):
    archivo = models.CharField(null=False, blank=False, max_length=50)
    nombre_archivo = models.CharField(null=False, blank=False, max_length=200)
    sm = models.CharField(null=False, blank=False, max_length=50)
    md = models.CharField(null=False, blank=False, max_length=50)
    lg = models.CharField(null=False, blank=False, max_length=50)
    tipo_archivo = models.CharField(null=False, blank=False, max_length=1)
    titulo = models.CharField(null=False, blank=False, max_length=500)
    texto_alternativo = models.CharField(null=False, blank=False, max_length=500)
    path = models.CharField(null=False, blank=False, max_length=100, verbose_name=_('Nombre directorio'))

    def __str__(self):
        return self.nombre_archivo

    class Meta:
        db_table = 'multimedia'
        verbose_name = _('Multimedia')
        verbose_name_plural = _('Multimedias')
        managed = False  # Tabla legacy reutilizada

# Proxy con el nombre legacy ampliamente usado
class Multimedia(MediaFile):
    class Meta:
        proxy = True
        verbose_name = _('Multimedia')
        verbose_name_plural = _('Multimedias')

class TravelDocument(BaseModel):
    usuario = models.ForeignKey('core.User', on_delete=models.CASCADE)
    institucion = models.ForeignKey('institutions.Institution', on_delete=models.CASCADE)
    cerrada = models.BooleanField(default=False)

    class Meta:
        db_table = 'documentos_viaje'
        verbose_name = _('Documento de Viaje')
        verbose_name_plural = _('Documentos de Viaje')
        managed = False

class TravelDocumentDetail(BaseModel):
    documento_viaje = models.ForeignKey(TravelDocument, on_delete=models.CASCADE)
    archivo = models.CharField(null=False, blank=False, max_length=150)
    nombre_archivo = models.CharField(null=False, blank=False, max_length=150)

    class Meta:
        db_table = 'documentos_viaje_documentos'
        verbose_name = _('Detalle Documento de Viaje')
        verbose_name_plural = _('Detalles Documentos de Viaje')
        managed = False

# Proxies legacy en español para compatibilidad
class DocumentosViaje(TravelDocument):
    class Meta:
        proxy = True
        verbose_name = _('Documento de Viaje (legacy)')
        verbose_name_plural = _('Documentos de Viaje (legacy)')

class DetalleDocumentosViaje(TravelDocumentDetail):
    class Meta:
        proxy = True
        verbose_name = _('Detalle Documento de Viaje (legacy)')
        verbose_name_plural = _('Detalles Documentos de Viaje (legacy)')
