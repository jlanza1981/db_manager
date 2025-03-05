from django.db import models
from django.utils.translation import gettext_lazy as _
from django.utils.text import slugify

from infrastructure.models.softDeletionModel import SoftDeletionModel
from infrastructure.models.multimedia import Multimedia


class InmueblesTipo(SoftDeletionModel):
    url = models.SlugField(max_length=250, null=False, blank=False)
    descripcion = models.CharField(
        max_length=60, null=False, blank=False, verbose_name=_('Descripción'))
    sintesis = models.TextField(
        null=True,
        blank=True,
        default='',
        verbose_name=_('Descripción adicional del tipo de alojamiento'))
    multimedia = models.ForeignKey(
        Multimedia, blank=True, default=True, on_delete=models.PROTECT)
    galeria = models.ManyToManyField(
        Multimedia, blank=True, related_name='galeria', default=True)


    def __str__(self):
        return self.descripcion

    def save(self, *args, **kwargs):
        self.url = slugify(self.descripcion[:250])
        super(InmueblesTipo, self).save(*args, **kwargs)