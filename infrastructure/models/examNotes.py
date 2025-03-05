from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.users import Usuarios

class NotasExamen(Modelo):

    usuario = models.ForeignKey(Usuarios, null=True, blank=True, default=0, on_delete=models.CASCADE)
    reading = models.DecimalField(max_digits=10, decimal_places=1, default=0.0, null=False, blank=False,
                                  verbose_name=_('Reading'))
    listening = models.DecimalField(max_digits=10, decimal_places=1, default=0.0, null=False, blank=False,
                                    verbose_name=_('Listening'))
    speaking = models.DecimalField(max_digits=10, decimal_places=1, default=0.0, null=False, blank=False,
                                   verbose_name=_('Speaking'))
    writing = models.DecimalField(max_digits=10, decimal_places=1, default=0.0, null=False, blank=False,
                                  verbose_name=_('Writing'))

    class Meta:
        db_table = 'notas_examen_idiomas'