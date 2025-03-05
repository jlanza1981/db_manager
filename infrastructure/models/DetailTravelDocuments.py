from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.travelDocuments import DocumentosViaje

class DetalleDocumentosViaje(Modelo):
	documento_viaje = models.ForeignKey(DocumentosViaje,on_delete=models.CASCADE)
	archivo = models.CharField(null=False, blank=False, max_length=150)
	nombre_archivo = models.CharField(null=False, blank=False, max_length=150)

	class Meta:
		db_table = 'documentos_viaje_documentos'
        verbose_name = _('Detalle Documento de Viaje')
        verbose_name_plural = _('Detalles Documentos de Viaje')