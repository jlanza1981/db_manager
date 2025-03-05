from django.db import models
from django.utils.translation import gettext_lazy as _
from django.utils.text import slugify

from infrastructure.models.softDeletionModel import SoftDeletionModel
from infrastructure.models.countries import Paises
from infrastructure.models.multimedia import Multimedia


class EstudiaTrabajaPais(SoftDeletionModel):
    url = models.SlugField(max_length=255, null=False, blank=False)
    imagen = models.ForeignKey(Multimedia, on_delete=models.CASCADE)
    descripcion_pais = models.TextField(
        null=False, blank=False, verbose_name=_('Descripción'))
    pais = models.ForeignKey(
        Paises, related_name='pais_pais', on_delete=models.CASCADE)


    def save(self, *args, **kwargs):
        self.url = '{0}-{1}'.format(
            slugify(self.descripcion_pais[:250]), self.pk)
        super(EstudiaTrabajaPais, self).save(*args, **kwargs)

    def __str__(self):
        return self.descripcion_pais

    class Meta:
        db_table = 'estudia_trabaja_paises'
        verbose_name = _('Estudia Trabaja Pais')
        verbose_name_plural = _('Estudia Trabaja Pais')