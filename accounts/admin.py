from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ['username', 'email', 'tipo_usuario', 'cpf', 'cnpj', 'is_staff']
    list_filter = ['tipo_usuario', 'is_staff', 'is_superuser']
    fieldsets = UserAdmin.fieldsets + (
        ('Informações Adicionais', {'fields': ('tipo_usuario', 'cpf', 'cnpj', 'telefone')}),
    )
