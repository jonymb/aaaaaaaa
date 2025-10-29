from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegisterFisicaForm, RegisterJuridicaForm
from .models import User


def index(request):
    """Página inicial"""
    return render(request, 'index.html')


def login_view(request):
    """View de login - mostra opções para pessoa física e jurídica"""
    return render(request, 'login.html')


def login_fisica(request):
    """View de login para pessoa física"""
    if request.method == 'POST':
        username_or_cpf = request.POST.get('username')
        password = request.POST.get('password')
        
        # Tentar autenticar com username primeiro
        user = authenticate(request, username=username_or_cpf, password=password)
        
        # Se falhou, tentar buscar por CPF (removendo formatação)
        if user is None:
            cpf_limpo = username_or_cpf.replace('.', '').replace('-', '')
            try:
                user_by_cpf = User.objects.get(cpf=cpf_limpo, tipo_usuario='fisica')
                user = authenticate(request, username=user_by_cpf.username, password=password)
            except User.DoesNotExist:
                user = None
        
        if user is not None and user.tipo_usuario == 'fisica':
            login(request, user)
            messages.success(request, 'Login realizado com sucesso!')
            return redirect('perfil')
        else:
            messages.error(request, 'CPF ou senha inválidos.')
    
    return render(request, 'login_fisica.html')


def login_juridica(request):
    """View de login para pessoa jurídica"""
    if request.method == 'POST':
        username_or_cnpj = request.POST.get('username')
        password = request.POST.get('password')
        
        # Tentar autenticar com username primeiro
        user = authenticate(request, username=username_or_cnpj, password=password)
        
        # Se falhou, tentar buscar por CNPJ (removendo formatação)
        if user is None:
            cnpj_limpo = username_or_cnpj.replace('.', '').replace('/', '').replace('-', '')
            try:
                user_by_cnpj = User.objects.get(cnpj=cnpj_limpo, tipo_usuario='juridica')
                user = authenticate(request, username=user_by_cnpj.username, password=password)
            except User.DoesNotExist:
                user = None
        
        if user is not None and user.tipo_usuario == 'juridica':
            login(request, user)
            messages.success(request, 'Login realizado com sucesso!')
            return redirect('perfil_empresa')
        else:
            messages.error(request, 'CNPJ ou senha inválidos.')
    
    return render(request, 'login_juridica.html')


def cadastro_view(request):
    """View de cadastro - mostra opções para pessoa física e jurídica"""
    return render(request, 'cadastro.html')


def cadastro_fisica(request):
    """View de cadastro para pessoa física"""
    if request.method == 'POST':
        form = RegisterFisicaForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Cadastro realizado com sucesso!')
            return redirect('perfil')
        else:
            for error in form.errors.values():
                messages.error(request, error)
    else:
        form = RegisterFisicaForm()
    
    return render(request, 'cadastro_fisica.html', {'form': form})


def cadastro_juridica(request):
    """View de cadastro para pessoa jurídica"""
    if request.method == 'POST':
        form = RegisterJuridicaForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Cadastro realizado com sucesso!')
            return redirect('perfil_empresa')
        else:
            for error in form.errors.values():
                messages.error(request, error)
    else:
        form = RegisterJuridicaForm()
    
    return render(request, 'cadastro_juridica.html', {'form': form})


@login_required
def perfil(request):
    """Perfil do usuário (pessoa física)"""
    return render(request, 'perfil.html')


@login_required
def perfil_empresa(request):
    """Perfil da empresa (pessoa jurídica)"""
    return render(request, 'perfil_empresa.html')


@login_required
def editar_perfil(request):
    """Editar perfil do usuário (pessoa física)"""
    if request.method == 'POST':
        user = request.user
        user.first_name = request.POST.get('first_name', user.first_name)
        user.email = request.POST.get('email', user.email)
        user.telefone = request.POST.get('telefone', user.telefone)
        user.cpf = request.POST.get('cpf', user.cpf)
        user.save()
        messages.success(request, 'Perfil atualizado com sucesso!')
        return redirect('perfil')
    return render(request, 'editar_perfil.html')


@login_required
def editar_perfil_empresa(request):
    """Editar perfil da empresa (pessoa jurídica)"""
    if request.method == 'POST':
        user = request.user
        user.first_name = request.POST.get('first_name', user.first_name)
        user.email = request.POST.get('email', user.email)
        user.telefone = request.POST.get('telefone', user.telefone)
        user.cnpj = request.POST.get('cnpj', user.cnpj)
        user.save()
        messages.success(request, 'Perfil atualizado com sucesso!')
        return redirect('perfil_empresa')
    return render(request, 'editar_perfil_empresa.html')


@login_required
def alterar_senha_usuario(request):
    """Alterar senha do usuário (pessoa física)"""
    if request.method == 'POST':
        senha_atual = request.POST.get('senha_atual')
        nova_senha = request.POST.get('nova_senha')
        confirma_senha = request.POST.get('confirma_senha')
        
        if not request.user.check_password(senha_atual):
            messages.error(request, 'Senha atual incorreta.')
        elif nova_senha != confirma_senha:
            messages.error(request, 'As senhas não coincidem.')
        elif len(nova_senha) < 8:
            messages.error(request, 'A senha deve ter pelo menos 8 caracteres.')
        else:
            request.user.set_password(nova_senha)
            request.user.save()
            messages.success(request, 'Senha alterada com sucesso! Faça login novamente.')
            return redirect('login_fisica')
    return render(request, 'alterar_senha_usuario.html')


@login_required
def alterar_senha_empresa(request):
    """Alterar senha da empresa (pessoa jurídica)"""
    if request.method == 'POST':
        senha_atual = request.POST.get('senha_atual')
        nova_senha = request.POST.get('nova_senha')
        confirma_senha = request.POST.get('confirma_senha')
        
        if not request.user.check_password(senha_atual):
            messages.error(request, 'Senha atual incorreta.')
        elif nova_senha != confirma_senha:
            messages.error(request, 'As senhas não coincidem.')
        elif len(nova_senha) < 8:
            messages.error(request, 'A senha deve ter pelo menos 8 caracteres.')
        else:
            request.user.set_password(nova_senha)
            request.user.save()
            messages.success(request, 'Senha alterada com sucesso! Faça login novamente.')
            return redirect('login_juridica')
    return render(request, 'alterar_senha_empresa.html')


@login_required
def notificacoes(request):
    """Página de notificações"""
    return render(request, 'notificacoes.html')


@login_required
def pontos_coleta(request):
    """Página de pontos de coleta"""
    return render(request, 'pontos_coleta.html')


@login_required
def historico_descartes(request):
    """Página de histórico de descartes"""
    return render(request, 'historico_descartes.html')


@login_required
def painel_admin(request):
    """Painel administrativo"""
    if not request.user.is_staff:
        messages.error(request, 'Acesso negado. Você não tem permissão para acessar esta página.')
        return redirect('index')
    return render(request, 'painel_admin.html')


def logout_view(request):
    """Logout do usuário"""
    logout(request)
    messages.success(request, 'Logout realizado com sucesso!')
    return redirect('index')
