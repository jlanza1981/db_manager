from django.db import models
from django.utils.translation import gettext_lazy as _
from django.contrib.auth.models import Permission

from infrastructure.models.baseModel import Modelo  # Clase base legacy
from infrastructure.models.system import Sistema  # Wrapper existente hacia sistema real

# NOTA: Modelos migrados desde infrastructure.models (routes.py, menu.py)
# Se marcan managed=False para no generar migraciones sobre tablas existentes todavía.

class Routes(Modelo):
    url = models.CharField(blank=True, max_length=255, verbose_name=_('Url'))

    class Meta:
        db_table = 'rutas'
        verbose_name = _('Rutas del Menu')
        verbose_name_plural = _('Rutas de los Menus')
        managed = False

class Menu(Modelo):
    nombre = models.CharField(max_length=30, verbose_name=_('Titulo del Menu'))
    url = models.CharField(blank=True, max_length=255, verbose_name=_('Url'))
    ruta = models.ForeignKey('menu.Routes', null=True, on_delete=models.SET_NULL)
    icono = models.CharField(blank=True, max_length=50, verbose_name=_('Icono'))
    sistema = models.ForeignKey(Sistema, null=True, on_delete=models.CASCADE)
    posicion = models.PositiveSmallIntegerField(default=0, verbose_name=_('Posicion'))
    permisos = models.ManyToManyField(Permission, blank=True, verbose_name=_('Permisos'))
    visible = models.BooleanField(default=True, verbose_name=_('Es visible en el menu'))
    menus = models.ForeignKey('self', null=True, blank=False, on_delete=models.CASCADE)

    def __str__(self):
        return self.nombre

    def children(self):
        return self.menu_set

    class Meta:
        db_table = 'menu'
        verbose_name = _('Menu del Sistema')
        verbose_name_plural = _('Menus de los sistemas')
        ordering = ('sistema', 'posicion')
        managed = False

__all__ = [
    'Routes', 'Menu'
]
