from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User


class RegisterFisicaForm(UserCreationForm):
    """Formulário de cadastro para Pessoa Física"""
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=30, required=True, label='Nome Completo')
    cpf = forms.CharField(max_length=14, required=True, label='CPF')
    telefone = forms.CharField(max_length=15, required=True, label='Telefone')
    
    class Meta:
        model = User
        fields = ['username', 'first_name', 'email', 'cpf', 'telefone', 'password1', 'password2']
    
    def clean_cpf(self):
        """Remove formatação do CPF"""
        cpf = self.cleaned_data.get('cpf', '')
        return cpf.replace('.', '').replace('-', '').replace(' ', '')
    
    def clean_telefone(self):
        """Remove formatação do telefone"""
        telefone = self.cleaned_data.get('telefone', '')
        return telefone.replace('(', '').replace(')', '').replace('-', '').replace(' ', '')
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.tipo_usuario = 'fisica'
        user.cpf = self.cleaned_data.get('cpf')
        user.telefone = self.cleaned_data.get('telefone')
        if commit:
            user.save()
        return user


class RegisterJuridicaForm(UserCreationForm):
    """Formulário de cadastro para Pessoa Jurídica"""
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=150, required=True, label='Razão Social')
    cnpj = forms.CharField(max_length=18, required=True, label='CNPJ')
    telefone = forms.CharField(max_length=15, required=True, label='Telefone')
    
    class Meta:
        model = User
        fields = ['username', 'first_name', 'email', 'cnpj', 'telefone', 'password1', 'password2']
    
    def clean_cnpj(self):
        """Remove formatação do CNPJ"""
        cnpj = self.cleaned_data.get('cnpj', '')
        return cnpj.replace('.', '').replace('/', '').replace('-', '').replace(' ', '')
    
    def clean_telefone(self):
        """Remove formatação do telefone"""
        telefone = self.cleaned_data.get('telefone', '')
        return telefone.replace('(', '').replace(')', '').replace('-', '').replace(' ', '')
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.tipo_usuario = 'juridica'
        user.cnpj = self.cleaned_data.get('cnpj')
        user.telefone = self.cleaned_data.get('telefone')
        if commit:
            user.save()
        return user
