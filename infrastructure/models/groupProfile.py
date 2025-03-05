from django.core.exceptions import ValidationError
from django.db import models
from django.contrib.auth.models import Group
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.system import Sistema


class GroupProfile(Modelo):
    group = models.OneToOneField(Group, unique=True, on_delete=models.CASCADE)
    sistema = models.ForeignKey(Sistema, null=True, on_delete=models.CASCADE)

    def validate_unique(self, exclude=None):
        qs = GroupProfile.objects.filter(sistema=self.sistema)
        if self.pk is None:
            if qs.filter(group__name__exact=self.group.name).exists():
                raise ValidationError("item already exists")

    def save(self, *args, **kwargs):
        super(GroupProfile, self).save(*args, **kwargs)

    class Meta:
        db_table = 'auth_group_profiles'
        verbose_name = _('Perfil')
        verbose_name_plural = _('Perfiles')
        ordering = ('group',)