from django.db import models


class Planeta(models.Model):
    TIPOS = [
        ('rochoso', '🪨 Rochoso'),
        ('gasoso', '🎈 Gasoso'),
        ('anao', '🔹 Planeta anão'),
    ]

    nome = models.CharField(max_length=50)
    tipo = models.CharField(max_length=20, choices=TIPOS)
    distancia = models.DecimalField(
        max_digits=9, decimal_places=1, default=1,
        help_text='Distância média até o Sol, em milhões de km',
    )
    luas = models.PositiveIntegerField(default=0)
    gravidade = models.DecimalField(
        max_digits=5, decimal_places=2, default=9.81,
        help_text='Gravidade na superfície, em m/s²',
    )
    descricao = models.TextField(blank=True)
    exploracoes = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['id']

    def __str__(self):
        return self.nome
