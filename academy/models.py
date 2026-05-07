from django.db import models

class Curso(models.Model):
    TITULOS_CHOICES = [
        ('Civil', 'Engenharia Civil'),
        ('Software', 'Engenharia de Software'),
        ('Eletrica', 'Engenharia Elétrica'),
        ('Mecanica', 'Engenharia Mecânica'),
    ]
    
    nome = models.CharField(max_length=100, choices=TITULOS_CHOICES)
    descricao = models.TextField(max_length=255)
    quantidade_aulas = models.IntegerField(default=0)
    icone = models.CharField(max_length=50, help_text="Nome do ícone (ex: bi-code-slash)")

    def __str__(self):
        return self.get_nome_display()