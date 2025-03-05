from django.db import models
from django.utils.translation import gettext_lazy as _
from django.utils.text import slugify

from infrastructure.models.baseModel import Modelo
from infrastructure.models.countries import Paises
from infrastructure.models.multimedia import Multimedia


class PaisesImagenes(Modelo):
    pais = models.ForeignKey(Paises, verbose_name=_('País'),on_delete=models.CASCADE)
    multimedia = models.ForeignKey(Multimedia, verbose_name=_('Imagen'),on_delete=models.CASCADE)

    def save(self, *args, **kwargs):
        id_pais = self.pais.id
        data_pais = Paises.objects.get(id=id_pais)
        self.url = slugify(data_pais.pais)
        super(PaisesImagenes, self).save(*args, **kwargs)

    def __str__(self):
        return self.pais.pais

    class Meta:
        db_table = 'paises_imagen'
        unique_together = (
            ('pais'),
            ('multimedia'),
        )