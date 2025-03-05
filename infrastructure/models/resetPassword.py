from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.users import Usuarios


class PasswordRestore(Modelo):
    usuario = models.OneToOneField(Usuarios, on_delete=models.CASCADE)
    codigo = models.CharField(max_length=130, null=False, blank=False)
    expired = models.BooleanField(verbose_name=_('Expiro codigo'), default=False)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'usuarios_password_restore'