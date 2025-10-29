from django.test import TestCase, Client
from django.urls import reverse
from accounts.models import User


class AuthenticationTests(TestCase):
    """Testes de autenticação"""
    
    def setUp(self):
        self.client = Client()
        self.user_pf = User.objects.create_user(
            username='teste_pf',
            email='testepf@example.com',
            password='senha123',
            tipo_usuario='fisica',
            cpf='12345678900'
        )
        self.user_pj = User.objects.create_user(
            username='teste_pj',
            email='testepj@example.com',
            password='senha123',
            tipo_usuario='juridica',
            cnpj='12345678000190'
        )
    
    def test_login_pf_username(self):
        response = self.client.post(reverse('login_fisica'), {
            'username': 'teste_pf',
            'password': 'senha123'
        })
        self.assertEqual(response.status_code, 302)
    
    def test_login_pf_cpf(self):
        response = self.client.post(reverse('login_fisica'), {
            'username': '12345678900',
            'password': 'senha123'
        })
        self.assertEqual(response.status_code, 302)


class RotasPublicasTests(TestCase):
    def setUp(self):
        self.client = Client()
    
    def test_homepage(self):
        response = self.client.get(reverse('index'))
        self.assertEqual(response.status_code, 200)
    
    def test_login_fisica(self):
        response = self.client.get(reverse('login_fisica'))
        self.assertEqual(response.status_code, 200)
    
    def test_cadastro_fisica(self):
        response = self.client.get(reverse('cadastro_fisica'))
        self.assertEqual(response.status_code, 200)


class RotasProtegidasTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            username='teste',
            password='senha123',
            tipo_usuario='fisica'
        )
    
    def test_perfil_sem_login(self):
        response = self.client.get(reverse('perfil'))
        self.assertEqual(response.status_code, 302)
    
    def test_perfil_com_login(self):
        self.client.login(username='teste', password='senha123')
        response = self.client.get(reverse('perfil'))
        self.assertEqual(response.status_code, 200)
