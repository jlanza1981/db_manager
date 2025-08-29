from django.db import models
from django.utils.translation import gettext_lazy as _
from django.contrib.auth.models import Permission

from core.models import BaseModel

class Routes(BaseModel):
    url = models.CharField(blank=True, max_length=255, verbose_name=_('Url'))

    class Meta:
        db_table = 'rutas'
        verbose_name = _('Rutas del Menu')
        verbose_name_plural = _('Rutas de los Menus')

class Menu(BaseModel):
    nombre = models.CharField(max_length=30, verbose_name=_('Titulo del Menu'))
    url = models.CharField(blank=True, max_length=255, verbose_name=_('Url'))
    ruta = models.ForeignKey('menu.Routes', null=True, on_delete=models.PROTECT, verbose_name=_('Ruta'), related_name='menu_routes')
    icono = models.CharField(blank=True, max_length=50, verbose_name=_('Icono'))
    sistema = models.ForeignKey('core.System', null=True, on_delete=models.PROTECT, verbose_name=_('Sistema'), related_name='menus_system')
    posicion = models.PositiveSmallIntegerField(default=0, verbose_name=_('Posicion'))
    permisos = models.ManyToManyField(Permission, blank=True, verbose_name=_('Permisos'))
    visible = models.BooleanField(default=True, verbose_name=_('Es visible en el menu'))
    menus = models.ForeignKey('self', null=True, blank=False, on_delete=models.PROTECT, verbose_name=_('Menu Padre'), related_name='menu_set')

    def __str__(self):
        return self.nombre

    def children(self):
        return self.menu_set

    class Meta:
        db_table = 'menu'
        verbose_name = _('Menu del Sistema')
        verbose_name_plural = _('Menus de los sistemas')
        ordering = ('sistema', 'posicion')
