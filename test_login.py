import requests
from faker import Faker

# Inicializa o Faker para gerar dados dinâmicos
fake = Faker()

def test_login_com_sucesso_retorna_200_e_token():
    """
    Cenário: Autenticação com credenciais corretas
    Objetivo: Garantir que um usuário válido consegue logar e receber um Token de acesso.
    Responsável: Rebeca - Equipe QA
    """
    base_url = "https://serverest.dev"
    email_teste = fake.email()
    senha_teste = "senha_login_123"
    
    # ARRANGE: Criamos um usuário primeiro para garantir que ele existe no banco
    payload_cadastro = {
        "nome": fake.name(),
        "email": email_teste,
        "password": senha_teste,
        "administrador": "true"
    }
    requests.post(f"{base_url}/usuarios", json=payload_cadastro)
    
    # ACT: Tentamos realizar o login com as credenciais que acabamos de criar
    payload_login = {
        "email": email_teste,
        "password": senha_teste
    }
    response = requests.post(f"{base_url}/login", json=payload_login)
    response_data = response.json()
    
    # ASSERT: Validamos o sucesso e se o Token foi gerado
    assert response.status_code == 200, f"Esperava 200, veio {response.status_code}"
    assert response_data["message"] == "Login realizado com sucesso"
    assert "authorization" in response_data, "Token de autorização não foi gerado!"


def test_login_com_senha_errada_retorna_401():
    """
    Cenário: Login com senha incorreta
    Objetivo: Validar o bloqueio de segurança para senhas inválidas.
    Responsável: Rebeca - Equipe QA
    """
    base_url = "https://serverest.dev"
    email_teste = fake.email()
    
    # ARRANGE: Criamos o usuário com uma senha
    payload_cadastro = {
        "nome": fake.name(),
        "email": email_teste,
        "password": "senha_correta",
        "administrador": "true"
    }
    requests.post(f"{base_url}/usuarios", json=payload_cadastro)
    
    # ACT: Tentamos logar usando uma senha totalmente errada
    payload_login = {
        "email": email_teste,
        "password": "senha_totalmente_errada"
    }
    response = requests.post(f"{base_url}/login", json=payload_login)
    response_data = response.json()
    
    # ASSERT: Validamos o erro de não autorizado (401)
    assert response.status_code == 401, f"Esperava 401, veio {response.status_code}"
    assert response_data["message"] == "Email e/ou senha inválidos"


def test_login_com_email_inexistente_retorna_401():
    """
    Cenário: Login com e-mail não cadastrado
    Objetivo: Garantir que a API barra e-mails desconhecidos.
    Responsável: Rebeca - Equipe QA
    """
    base_url = "https://serverest.dev"
    
    # ACT: Manda um e-mail aleatório que nunca foi cadastrado no sistema
    payload_login = {
        "email": f"inexistente_{fake.email()}",
        "password": "qualquer_senha"
    }
    response = requests.post(f"{base_url}/login", json=payload_login)
    response_data = response.json()
    
    # ASSERT: Deve barrar com 401
    assert response.status_code == 401, f"Esperava 401, veio {response.status_code}"
    assert response_data["message"] == "Email e/ou senha inválidos"


def test_login_com_campos_vazios_retorna_400():
    """
    Cenário: Login com dados em branco
    Objetivo: Validar a obrigatoriedade dos campos de login na API.
    Responsável: Rebeca - Equipe QA
    """
    base_url = "https://serverest.dev"
    
    # ACT: Enviamos os campos de e-mail e senha completamente vazios
    payload_login = {
        "email": "",
        "password": ""
    }
    response = requests.post(f"{base_url}/login", json=payload_login)
    response_data = response.json()
    
    # ASSERT: Valida o retorno de Bad Request (400) e as mensagens da ServeRest
    assert response.status_code == 400, f"Esperava 400, veio {response.status_code}"
    assert response_data["email"] == "email não pode ficar em branco"
    assert response_data["password"] == "password não pode ficar em branco"