from django.contrib.auth.models import Permission
from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.routes import Rutas
from infrastructure.models.system import Sistema


class Menu(Modelo):
    nombre = models.CharField(max_length=30, verbose_name=_('Titulo del Menu'))
    url = models.CharField(blank=True, max_length=255, verbose_name=_('Url'))
    ruta = models.ForeignKey(Rutas, null=True, on_delete=models.SET_NULL)
    icono = models.CharField(blank=True, max_length=50, verbose_name=_('Icono'))
    sistema = models.ForeignKey(Sistema, null=True, on_delete=models.CASCADE)
    posicion = models.PositiveSmallIntegerField(default=0, verbose_name=_('Posicion'))
    permisos = models.ManyToManyField(Permission, blank=True, verbose_name=_('Permisos'))
    visible = models.BooleanField(default=True, verbose_name=_("Es visible en el menu"))
    menus = models.ForeignKey(
        "self", null=True, blank=False, on_delete=models.CASCADE)

    def __str__(self):
        return self.nombre

    def children(self):
        return self.menu_set

    class Meta:
        db_table = 'menu'
        verbose_name = _('Menu del Sistema')
        verbose_name_plural = _('Menus de los sistemas')
        ordering = ('sistema', 'posicion')