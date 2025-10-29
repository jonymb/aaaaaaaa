# 🏛️ INAC - Instituto Nova Ágora de Cidadania

Sistema web desenvolvido com **Django 5.2** + **MySQL** + **Bootstrap 5**, implementando autenticação completa para Pessoa Física e Pessoa Jurídica.

---

## 📋 Índice

1. [Sobre o Projeto](#sobre-o-projeto)
2. [Tecnologias Utilizadas](#tecnologias-utilizadas)
3. [Estrutura do Projeto](#estrutura-do-projeto)
4. [Como Funciona](#como-funciona)
5. [Instalação e Configuração](#instalação-e-configuração)
6. [Comandos Básicos](#comandos-básicos)
7. [Como Testar](#como-testar)
8. [Configuração MySQL](#configuração-mysql)

---

## 🎯 Sobre o Projeto

Sistema de autenticação web que permite:
- ✅ Cadastro de usuários (Pessoa Física e Jurídica)
- ✅ Login com validação de credenciais
- ✅ Perfis de usuário personalizados
- ✅ Integração completa Django + MySQL
- ✅ Interface responsiva com Bootstrap 5

---

## 🚀 Tecnologias Utilizadas

- **Backend**: Django 5.2 (Python 3.10)
- **Banco de Dados**: MySQL 8.0
- **Frontend**: Bootstrap 5.3.2
- **Gerenciamento de Configuração**: python-decouple
- **Driver MySQL**: mysqlclient

---

## 📁 Estrutura do Projeto

```
inac-aaaaaaa/
├── accounts/                    # App de autenticação
│   ├── models.py               # Model User customizado
│   ├── views.py                # Controllers (login, cadastro, perfil)
│   ├── forms.py                # Formulários de registro
│   ├── urls.py                 # Rotas do app accounts
│   └── migrations/             # Migrações do banco
├── inac_project/               # Configurações do projeto
│   ├── settings.py             # Configurações Django + MySQL
│   └── urls.py                 # Rotas principais
├── templates/                  # Templates HTML (Bootstrap)
│   ├── base.html               # Template base
│   ├── index.html              # Página inicial
│   ├── login_fisica.html       # Login PF
│   ├── login_juridica.html     # Login PJ
│   ├── cadastro_fisica.html    # Cadastro PF
│   ├── cadastro_juridica.html  # Cadastro PJ
│   ├── perfil.html             # Perfil do usuário
│   └── perfil_empresa.html     # Perfil da empresa
├── static/                     # Arquivos estáticos
│   └── img/                    # Imagens e logos
├── manage.py                   # CLI do Django
├── .env                        # Variáveis de ambiente
└── README.md                   # Este arquivo
```

---

## 🧠 Como Funciona

### 📌 **Rotas (URLs)**

As rotas no Django funcionam como o sistema de rotas do Laravel. Você define URLs que mapeiam para views (controllers).

**Arquivo: `accounts/urls.py`**
```python
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),                          # GET / → index()
    path('login/', views.login_view, name='login'),               # GET /login/
    path('login/fisica/', views.login_fisica, name='login_fisica'), # GET/POST /login/fisica/
    path('cadastro/fisica/', views.cadastro_fisica, name='cadastro_fisica'), # GET/POST
    path('perfil/', views.perfil, name='perfil'),                 # GET /perfil/ (protegida)
    path('logout/', views.logout_view, name='logout'),            # POST /logout/
]
```

**Laravel equivalente:**
```php
Route::get('/', [Controller::class, 'index'])->name('index');
Route::post('/login/fisica', [AuthController::class, 'loginFisica']);
```

---

### 🎛️ **Controllers (Views)**

No Django, as "views" são equivalentes aos **controllers** do Laravel. Elas processam requisições HTTP.

**Arquivo: `accounts/views.py`**
```python
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required

def login_fisica(request):
    """Controller de login para pessoa física"""
    if request.method == 'POST':  # Laravel: if ($request->isMethod('post'))
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)  # Autentica e cria sessão
            return redirect('perfil')
        else:
            messages.error(request, 'Credenciais inválidas')
    
    return render(request, 'login_fisica.html')

@login_required  # Laravel: Route::middleware('auth')
def perfil(request):
    """Rota protegida - apenas usuários logados"""
    return render(request, 'perfil.html')
```

**Laravel equivalente:**
```php
public function loginFisica(Request $request) {
    $credentials = $request->only('username', 'password');
    if (Auth::attempt($credentials)) {
        return redirect()->route('perfil');
    }
    return back()->withErrors(['msg' => 'Credenciais inválidas']);
}
```

---

### 🗄️ **Models**

Models definem a estrutura das tabelas no banco de dados.

**Arquivo: `accounts/models.py`**
```python
from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    """Model customizado de usuário"""
    TIPO_USUARIO = [
        ('fisica', 'Pessoa Física'),
        ('juridica', 'Pessoa Jurídica'),
    ]
    
    tipo_usuario = models.CharField(max_length=10, choices=TIPO_USUARIO, default='fisica')
    cpf = models.CharField(max_length=14, blank=True, null=True, unique=True)
    cnpj = models.CharField(max_length=18, blank=True, null=True, unique=True)
    telefone = models.CharField(max_length=15, blank=True)
```

**Laravel equivalente:**
```php
Schema::create('users', function (Blueprint $table) {
    $table->id();
    $table->string('username')->unique();
    $table->string('tipo_usuario')->default('fisica');
    $table->string('cpf')->nullable()->unique();
    $table->string('cnpj')->nullable()->unique();
    $table->timestamps();
});
```

---

### 📦 **Migrations**

Migrations criam e modificam tabelas no banco de dados.

**Criar migration:**
```bash
python manage.py makemigrations  # Laravel: php artisan make:migration
```

**Aplicar migration:**
```bash
python manage.py migrate  # Laravel: php artisan migrate
```

---

## ⚙️ Instalação e Configuração

### 🐧 **Linux (Ubuntu/Debian)**

#### 1️⃣ Instalar Dependências do Sistema
```bash
sudo apt-get update
sudo apt-get install -y python3 python3-pip python3-venv
sudo apt-get install -y mysql-server libmysqlclient-dev pkg-config
```

#### 2️⃣ Configurar MySQL
```bash
# Iniciar serviço MySQL
sudo systemctl start mysql
sudo systemctl enable mysql

# Acessar MySQL como root
sudo mysql

# Dentro do MySQL, execute:
CREATE DATABASE inac CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'teste'@'localhost' IDENTIFIED BY 'Teste@teste123';
GRANT ALL PRIVILEGES ON inac.* TO 'teste'@'localhost';
FLUSH PRIVILEGES;
EXIT;
```

#### 3️⃣ Clonar e Configurar o Projeto
```bash
cd ~/Documentos/Daniel/faculdade/inac-aaaaaaa

# Criar ambiente virtual
python3 -m venv .venv
source .venv/bin/activate

# Instalar dependências
pip install django mysqlclient python-decouple

# Configurar variáveis de ambiente
cat > .env << EOF
SECRET_KEY=django-insecure-5fst3k1&a%*i@^d$g)gpdy9=o^(ket=0b2sk+*qtkdotjg&h9&
DEBUG=True
DB_NAME=inac
DB_USER=teste
DB_PASSWORD=Teste@teste123
DB_HOST=localhost
DB_PORT=3306
EOF

# Rodar migrations
python manage.py migrate

# Criar superusuário
python manage.py createsuperuser

# Iniciar servidor
python manage.py runserver
```

Acesse: **http://localhost:8000**

---

### 🪟 **Windows**

#### 1️⃣ Instalar Python e MySQL
- Baixe Python 3.10+: https://www.python.org/downloads/
- Baixe MySQL 8.0: https://dev.mysql.com/downloads/installer/

#### 2️⃣ Configurar MySQL
Abra o **MySQL Command Line Client** e execute:
```sql
CREATE DATABASE inac CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'teste'@'localhost' IDENTIFIED BY 'Teste@teste123';
GRANT ALL PRIVILEGES ON inac.* TO 'teste'@'localhost';
FLUSH PRIVILEGES;
```

#### 3️⃣ Configurar Projeto
Abra o **PowerShell** ou **CMD**:
```cmd
cd C:\caminho\para\inac-aaaaaaa

REM Criar ambiente virtual
python -m venv .venv
.venv\Scripts\activate

REM Instalar dependências
pip install django mysqlclient python-decouple

REM Criar arquivo .env (use Notepad)
notepad .env
```

No `.env`, adicione:
```
SECRET_KEY=django-insecure-5fst3k1&a%*i@^d$g)gpdy9=o^(ket=0b2sk+*qtkdotjg&h9&
DEBUG=True
DB_NAME=inac
DB_USER=teste
DB_PASSWORD=Teste@teste123
DB_HOST=localhost
DB_PORT=3306
```

```cmd
REM Rodar migrations
python manage.py migrate

REM Criar superusuário
python manage.py createsuperuser

REM Iniciar servidor
python manage.py runserver
```

Acesse: **http://localhost:8000**

---

## 🛠️ Comandos Básicos

### **Gerenciamento do Projeto**
```bash
# Ativar ambiente virtual (Linux/Mac)
source .venv/bin/activate

# Ativar ambiente virtual (Windows)
.venv\Scripts\activate

# Iniciar servidor de desenvolvimento
python manage.py runserver

# Criar nova migration
python manage.py makemigrations

# Aplicar migrations
python manage.py migrate

# Criar superusuário (admin)
python manage.py createsuperuser

# Acessar shell interativo do Django
python manage.py shell
```

### **Comandos MySQL**
```bash
# Acessar MySQL
mysql -u teste -p'Teste@teste123' inac

# Listar tabelas
SHOW TABLES;

# Consultar usuários
SELECT * FROM accounts_user;

# Limpar banco (CUIDADO!)
DROP DATABASE inac;
CREATE DATABASE inac CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

---

## ✅ Como Testar

### **1. Teste via Interface Web**
```bash
# Inicie o servidor
python manage.py runserver

# Acesse no navegador:
# - Página inicial: http://localhost:8000/
# - Cadastro PF: http://localhost:8000/cadastro/fisica/
# - Login PF: http://localhost:8000/login/fisica/
# - Admin: http://localhost:8000/admin/
```

### **2. Teste via Terminal (Python Shell)**
```bash
python manage.py shell
```

Dentro do shell:
```python
from accounts.models import User
from django.contrib.auth import authenticate

# Criar usuário
user = User.objects.create_user(
    username='teste_user',
    email='teste@example.com',
    password='senha123',
    tipo_usuario='fisica',
    cpf='123.456.789-00'
)
print(f"Usuário criado: {user.username}")

# Testar autenticação
auth_user = authenticate(username='teste_user', password='senha123')
if auth_user:
    print("✅ Autenticação bem-sucedida!")
else:
    print("❌ Falha na autenticação")

# Listar todos os usuários
for u in User.objects.all():
    print(f"{u.username} - {u.email} ({u.get_tipo_usuario_display()})")
```

### **3. Teste via MySQL**
```bash
mysql -u teste -p'Teste@teste123' inac -e "
SELECT id, username, email, tipo_usuario, cpf, cnpj 
FROM accounts_user;
"
```

### **4. Teste de Cadastro Completo**
```bash
# Criar script de teste
python -c "
import os, django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'inac_project.settings')
django.setup()

from accounts.models import User

# Cadastrar Pessoa Física
pf = User.objects.create_user(
    username='maria_silva',
    email='maria@example.com',
    password='senha123',
    first_name='Maria Silva',
    cpf='987.654.321-00',
    telefone='(11) 91234-5678',
    tipo_usuario='fisica'
)
print(f'✅ Pessoa Física: {pf.username}')

# Cadastrar Pessoa Jurídica
pj = User.objects.create_user(
    username='empresa_abc',
    email='contato@empresaabc.com',
    password='senha123',
    first_name='Empresa ABC LTDA',
    cnpj='12.345.678/0001-99',
    telefone='(11) 3456-7890',
    tipo_usuario='juridica'
)
print(f'✅ Pessoa Jurídica: {pj.username}')

# Verificar no banco
print('\n📋 Usuários cadastrados:')
for user in User.objects.all():
    print(f'  {user.username} - {user.get_tipo_usuario_display()}')
"
```

---

## 🔧 Configuração MySQL

### **Verificar Status do MySQL**
```bash
# Linux
sudo systemctl status mysql

# Iniciar MySQL
sudo systemctl start mysql

# Parar MySQL
sudo systemctl stop mysql
```

### **Resetar Senha do Usuário 'teste'**
```sql
ALTER USER 'teste'@'localhost' IDENTIFIED BY 'NovaSenha@123';
FLUSH PRIVILEGES;
```

### **Criar Backup do Banco**
```bash
mysqldump -u teste -p'Teste@teste123' inac > backup_inac.sql
```

### **Restaurar Backup**
```bash
mysql -u teste -p'Teste@teste123' inac < backup_inac.sql
```

---

## 📚 Principais Arquivos e Suas Funções

| Arquivo | Função |
|---------|--------|
| `manage.py` | CLI do Django para executar comandos |
| `inac_project/settings.py` | Configurações do projeto (DB, apps, templates) |
| `inac_project/urls.py` | Rotas principais do projeto |
| `accounts/models.py` | Definição das tabelas do banco (Model User) |
| `accounts/views.py` | Controllers (login, cadastro, perfil) |
| `accounts/urls.py` | Rotas do app accounts |
| `accounts/forms.py` | Formulários de validação |
| `templates/base.html` | Template base (herança de templates) |
| `.env` | Variáveis de ambiente (senhas, configs) |
| `static/` | Arquivos CSS, JS, imagens |

---

## 🎓 Conceitos-Chave

### **Comparação Django vs Laravel**

| Conceito | Django | Laravel |
|----------|--------|---------|
| **Rotas** | `urls.py` → `path('/', views.index)` | `routes/web.php` → `Route::get('/', [Controller::class, 'index'])` |
| **Controllers** | `views.py` → funções Python | `app/Http/Controllers` → classes PHP |
| **Models** | `models.py` → classes que herdam `models.Model` | `app/Models` → classes que herdam `Model` |
| **Migrations** | `python manage.py makemigrations` | `php artisan make:migration` |
| **ORM** | Django ORM: `User.objects.filter()` | Eloquent: `User::where()` |
| **Templates** | Jinja2-like: `{% extends 'base.html' %}` | Blade: `@extends('layouts.app')` |
| **Validação** | Forms + `clean_*()` methods | Form Requests |

---

## 📞 Suporte

Em caso de dúvidas:
1. Verifique os logs: terminal onde o servidor está rodando
2. Acesse o admin: http://localhost:8000/admin/
3. Consulte a documentação oficial: https://docs.djangoproject.com/

---

**Desenvolvido com ❤️ usando Django + MySQL + Bootstrap**
