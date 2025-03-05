from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.helpers.pathAndRename import path_and_rename
from infrastructure.models.afldoAffiliatesMultimedia import MultimediaAffiliate


class BannersAffiliate(models.Model):
    def rename_archivo(self, filename):
        return path_and_rename("banners", filename)


    multimedia = models.ManyToManyField(MultimediaAffiliate, through='BannersMultimediaAffiliate')
    multimedia_movil = models.ManyToManyField(MultimediaAffiliate, through='BannersMultimediaMovilAffiliate', related_name='movil')

    created_at = models.DateTimeField(
        auto_now_add=True, editable=False, verbose_name=_('Fecha de Creación'))
    updated_at = models.DateTimeField(
        auto_now=True,
        editable=False,
        verbose_name=_('Fecha de Actualización'))

    def __str__(self):
        return self.titulo

    class Meta:
        db_table = 'afldo_banners'
        verbose_name = _('Afiliado Banner')
        verbose_name_plural = _('Afiliado Banners')
        permissions = [
            ("add_afldo_banners", "Can add afiliado Banners"),
            ("change_afldo_banners", "Can change afiliado Banners"),
            ("delete_afldo_banners", "Can delete afiliado Banners"),
            ("view_afldo_banners", "Can view afiliado Banners"),
        ]