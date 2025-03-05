from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.helpers.pathAndRename import path_and_rename
from infrastructure.models.baseModel import Modelo
from infrastructure.models.crmTravelDocuments import CRMDocumentosViaje as DocumentosViaje

ESTATUS_CHOICE = (
    ('A', 'Aprobado'),
    ('P', 'Pendiente'),
    ('E', 'Eliminado')
)
TIPO_CHOICE = (
    ('E', 'Enviado'),
    ('R', 'Recibido'),
)
class DetalleDocumentosViaje(Modelo):

    def rename_foto(self, filename):
        return path_and_rename("documentos_viaje", filename)

    documento_viaje = models.ForeignKey(DocumentosViaje, related_name='detalle_documento_viaje',  on_delete=models.CASCADE)
    nombre = models.CharField(max_length=50, default='', null=False, blank=False)
    archivo = models.FileField(
        max_length=200,
        null=False,
        blank=False,
        upload_to=rename_foto,
        verbose_name=_('Documentos')
    )
    estatus = models.CharField(max_length=1, choices=ESTATUS_CHOICE, default='')
    tipo = models.CharField(max_length=1, choices=TIPO_CHOICE, default='E')

    class Meta:
        db_table = 'documentos_viaje_detalle_crm'