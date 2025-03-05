from django.utils import timezone
from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.quotesCoursesHeadquarters import CotizacionCursosSedes
from infrastructure.models.users import Usuarios


class ErroresPagos(Modelo):
	fecha_pago = models.DateTimeField(default=timezone.now)
	tipo = models.CharField(max_length=1, default='P', verbose_name=_('Tipo de Pago'))
	cotizacion_curso = models.ForeignKey(CotizacionCursosSedes, null=True, blank=True, on_delete=models.CASCADE)
	id_paypal = models.TextField(max_length=200, null=False, blank=False, default="",verbose_name=_('numero de orden de pago paypal'))
	monto_pagado = models.DecimalField(max_digits=10,decimal_places=2,null=False,blank=False,default=0,verbose_name=_('Monto Pagado'))
	id_usuario = models.ForeignKey(Usuarios, null=True, blank=True, on_delete=models.CASCADE)

	class Meta:
		db_table = 'pagos_errores'