from django.db import models
from django.utils.translation import gettext_lazy as _

from core.models import BaseModel

class CommissionType(BaseModel):
    nombre = models.CharField(max_length=150)

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'tipo_comision'
        verbose_name = _('Tipo Comisión')
        verbose_name_plural = _('Tipos de Comisión')

class Commission(BaseModel):
    instituciones = models.ManyToManyField('institutions.Institution')
    categoria = models.ForeignKey('catalog.Categories', related_name='commission_category', on_delete=models.CASCADE)
    comisiones = models.ManyToManyField('commissions.CommissionType', through='commissions.CommissionTypeCommission')
    terminos = models.TextField(blank=False, null=False)

    class Meta:
        db_table = 'comisiones'
        verbose_name = _('Comisión')
        verbose_name_plural = _('Comisiones')

class CommissionTypeCommission(BaseModel):
    tipo_comision = models.ForeignKey('commissions.CommissionType', on_delete=models.CASCADE)
    comision = models.ForeignKey('commissions.Commission', on_delete=models.CASCADE)
    ganancia = models.DecimalField(max_digits=5, decimal_places=2)

    class Meta:
        db_table = 'comisiones_tipo_comision'
        verbose_name = _('Comisión vs Tipo')
        verbose_name_plural = _('Comisiones vs Tipos')

