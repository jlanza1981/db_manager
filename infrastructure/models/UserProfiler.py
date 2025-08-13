from django.db import models

from infrastructure.models import Modelo, Usuarios


class UserProfiler(Modelo):
    CATEGORY = (
        ('A', 'Muy apto'),
        ('B', 'Apto con observaciones'),
        ('C', 'Requiere preparación'),
        ('D', 'No apto'),
    )

    user                 = models.OneToOneField(Usuarios, on_delete=models.PROTECT, related_name='profiler')
    personal_score       = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    academic_score       = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    financial_score      = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    total_score          = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    category             = models.CharField(max_length=1, choices=CATEGORY, blank=True, null=True)
    advisor_score        = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    advisor_observations = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.total_score

    class Meta:
        db_table = 'usuario_perfilador'
        verbose_name = "Perfilador de Usuario"
        verbose_name_plural = "Perfiladores de Usuario"