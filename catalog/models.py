from django.db import models
from django.utils.translation import gettext_lazy as _
from django.utils.text import slugify

from core.models import SoftDeletionModel
from share.choices.choices import MODALITY_TYPE_CHOICES


class Categories(SoftDeletionModel):
    nombre = models.CharField(max_length=100, null=False, blank=False, verbose_name=_('Nombre'))
    categoria = models.ForeignKey('self', null=True, blank=False, db_index=True, on_delete=models.PROTECT)
    tipo = models.CharField(max_length=1, null=False, blank=False, db_index=True, choices=MODALITY_TYPE_CHOICES)
    url = models.SlugField(max_length=255, null=False, blank=False)
    imagen = models.ForeignKey('media.Multimedia', null=True, blank=True, on_delete=models.PROTECT, verbose_name=_('Imagen'))

    def __str__(self):
        return self.nombre

    def save(self, *args, **kwargs):
        self.url = slugify(self.nombre)
        super().save(*args, **kwargs)

    class Meta:
        db_table = 'categorias'
        verbose_name = _('Categoria')
        verbose_name_plural = _('Categorias')