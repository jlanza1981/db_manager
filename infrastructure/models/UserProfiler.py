from django.db import models

from infrastructure.models.users import Usuarios
from infrastructure.models.baseModel import Modelo


class UserProfiler(Modelo):
    CATEGORY = (
        ('A', 'Muy probable que compre'),
        ('B', 'Probable que compre con condiciones'),
        ('C', 'Poco probable, requiere seguimiento'),
        ('D', 'Muy poco probable o no interesado'),
    )

    user                 = models.OneToOneField(Usuarios, on_delete=models.PROTECT, related_name='profiler')
    personal_score       = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    academic_score       = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    financial_score      = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    total_score          = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    category             = models.CharField(max_length=1, choices=CATEGORY, blank=True, null=True)
    advisor_score        = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    advisor_observations = models.TextField(blank=True, null=True)
    average              = models.DecimalField(max_digits=5, decimal_places=2, default=0)

    def __str__(self):
        return self.total_score

    class Meta:
        db_table = 'usuario_perfilador'
        verbose_name = "Perfilador de Usuario"
        verbose_name_plural = "Perfiladores de Usuario"