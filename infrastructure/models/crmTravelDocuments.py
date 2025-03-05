from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.helpers.pathAndRename import path_and_rename
from infrastructure.models.baseModel import Modelo
from infrastructure.models.crmOpportunities import Oportunidades

class CRMDocumentosViaje(Modelo):

    def rename_foto(self, filename):
        return path_and_rename("documentos_viaje", filename)

    oportunidad = models.ForeignKey(Oportunidades, on_delete=models.CASCADE)

    class Meta:
        db_table = 'documentos_viaje_crm'
        verbose_name = _('Documento de Viaje')
        verbose_name_plural = _('Documentos de Viaje')