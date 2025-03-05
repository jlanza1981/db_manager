from django.db import models
from django.utils.translation import gettext_lazy as _
from infrastructure.models.users import Usuarios


class UserToken(models.Model):
    key = models.CharField(verbose_name=_("Key"), max_length=40, primary_key=True)
    usuario = models.OneToOneField(
        Usuarios, related_name='auth_token_afiliados',
        on_delete=models.CASCADE, verbose_name=_("Usuario")
    )
    expired = models.DateTimeField(verbose_name=_("Expired"), null=False)
    created = models.DateTimeField(verbose_name=_("Created"), auto_now_add=True)

    class Meta:
        db_table = 'usuarios_token'
        verbose_name = _("Token")
        verbose_name_plural = _("Tokens")