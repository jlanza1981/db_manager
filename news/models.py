from django.db import models
from django.utils.translation import gettext_lazy as _
from core.models import SoftDeletionModel, BaseModel
from share.choices.choices import TYPES_PAGES_CHOICES
from share.path_and_rename import path_and_rename

def imagen_upload_to(self, filename):
    return path_and_rename("noticias_crm", filename)

class Newsletter(SoftDeletionModel):
    nombre = models.CharField(max_length=60, verbose_name=_('Nombre'))
    apellido = models.CharField(max_length=60, verbose_name=_('Apellido'))
    correo = models.CharField(max_length=60, verbose_name=_('Correo Electrónico'))
    tipo = models.CharField(max_length=1, choices=TYPES_PAGES_CHOICES)
    paises = models.ManyToManyField('geography.Countries')

    class Meta:
        db_table = 'suscripcion'
        verbose_name = _('Suscripcion')
        verbose_name_plural = _('Suscripciones')

class News(BaseModel):
    nombre = models.CharField(max_length=200, verbose_name=_('Titulo'))
    contenido = models.TextField(verbose_name=_('Detalle'))
    imagen = models.FileField(max_length=200, null=True, blank=True, upload_to=imagen_upload_to)
    estatus = models.BooleanField(default=True)
    hora = models.TimeField(auto_now_add=True, editable=False)

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'noticias'
        verbose_name = _('Noticia')
        verbose_name_plural = _('Noticias')
        ordering = ('-created_at',)
        get_latest_by = 'created_at'