from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """
    Model de usuário customizado que estende AbstractUser do Django.
    Suporta tanto pessoa física quanto jurídica.
    """
    TIPO_USUARIO = [
        ('fisica', 'Pessoa Física'),
        ('juridica', 'Pessoa Jurídica'),
    ]
    
    tipo_usuario = models.CharField(max_length=10, choices=TIPO_USUARIO, default='fisica')
    cpf = models.CharField(max_length=14, blank=True, null=True, unique=True)
    cnpj = models.CharField(max_length=18, blank=True, null=True, unique=True)
    telefone = models.CharField(max_length=15, blank=True)
    
    def __str__(self):
        return f"{self.username} ({self.get_tipo_usuario_display()})"
