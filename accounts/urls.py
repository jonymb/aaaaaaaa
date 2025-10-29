from django.urls import path
from . import views

urlpatterns = [
    # Página inicial
    path('', views.index, name='index'),
    
    # Rotas de autenticação
    path('login/', views.login_view, name='login'),
    path('login/fisica/', views.login_fisica, name='login_fisica'),
    path('login/juridica/', views.login_juridica, name='login_juridica'),
    path('logout/', views.logout_view, name='logout'),
    
    # Rotas de cadastro
    path('cadastro/', views.cadastro_view, name='cadastro'),
    path('cadastro/fisica/', views.cadastro_fisica, name='cadastro_fisica'),
    path('cadastro/juridica/', views.cadastro_juridica, name='cadastro_juridica'),
    
    # Rotas de perfil
    path('perfil/', views.perfil, name='perfil'),
    path('perfil/empresa/', views.perfil_empresa, name='perfil_empresa'),
    path('perfil/editar/', views.editar_perfil, name='editar_perfil'),
    path('perfil/empresa/editar/', views.editar_perfil_empresa, name='editar_perfil_empresa'),
    
    # Rotas de alteração de senha
    path('perfil/alterar-senha/', views.alterar_senha_usuario, name='alterar_senha_usuario'),
    path('perfil/empresa/alterar-senha/', views.alterar_senha_empresa, name='alterar_senha_empresa'),
    
    # Rotas de funcionalidades
    path('notificacoes/', views.notificacoes, name='notificacoes'),
    path('pontos-coleta/', views.pontos_coleta, name='pontos_coleta'),
    path('historico-descartes/', views.historico_descartes, name='historico_descartes'),
    path('admin/painel/', views.painel_admin, name='painel_admin'),
]
