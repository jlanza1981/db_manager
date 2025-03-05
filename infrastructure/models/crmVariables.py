from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo


class Variables(Modelo):
    name = models.CharField(max_length=255)
    codename = models.CharField(max_length=100)

    class Meta:
        db_table = 'variables'
        verbose_name = _('Variable')
        verbose_name_plural = _('Variables')