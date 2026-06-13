import requests
from faker import Faker

# Inicializa o Faker para gerar dados aleatórios em cada execução
fake = Faker()

def test_cadastrar_usuario_com_dados_validos_retorna_201():
    """
    Cenário: Cadastro de novo usuário com sucesso
    Objetivo: Validar se a API aceita um usuário válido e retorna código 201.
    Responsável: Rebeca - Equipe QA
    """
    base_url = "https://serverest.dev"
    payload = {
        "nome": fake.name(),
        "email": fake.email(),
        "password": "senha_segura_123",
        "administrador": "true"
    }
    
    response = requests.post(f"{base_url}/usuarios", json=payload)
    response_data = response.json()
    
    assert response.status_code == 201, f"Erro! Status: {response.status_code}"
    assert response_data["message"] == "Cadastro realizado com sucesso"
    assert "_id" in response_data, "ID do usuário não foi gerado pela API"


def test_cadastrar_usuario_com_email_em_uso_retorna_400():
    """
    Cenário: Cadastro com e-mail já existente
    Objetivo: Garantir que a API bloqueia e-mails duplicados com código 400.
    Responsável: Rebeca - Equipe QA
    """
    base_url = "https://serverest.dev"
    email_repetido = fake.email()
    
    payload_primeiro_cadastro = {
        "nome": fake.name(),
        "email": email_repetido,
        "password": "senha_qualquer",
        "administrador": "true"
    }
    
    payload_segundo_cadastro = {
        "nome": fake.name(),
        "email": email_repetido,  # Mesmo e-mail para forçar o erro
        "password": "outra_senha",
        "administrador": "true"
    }
    
    # Executamos o primeiro cadastro de forma colada para registrar o e-mail
    requests.post(f"{base_url}/usuarios", json=payload_primeiro_cadastro)
    
    # ACT: Tentamos imediatamente o segundo cadastro com o mesmo e-mail
    response = requests.post(f"{base_url}/usuarios", json=payload_segundo_cadastro)
    response_data = response.json()
    
    # ASSERT: Validamos o bloqueio por duplicidade
    assert response.status_code == 400, f"Esperava erro 400, mas veio {response.status_code}"
    assert response_data["message"] == "Este email já está sendo usado"


def test_cadastrar_usuario_com_email_em_branco_retorna_400():
    """
    Cenário: Cadastro com campo e-mail vazio
    Objetivo: Garantir que a API barra o cadastro e valida o campo obrigatório.
    Responsável: Rebeca - Equipe QA
    """
    base_url = "https://serverest.dev"
    payload = {
        "nome": fake.name(),
        "email": "",
        "password": "senha_segura_123",
        "administrador": "true"
    }
    
    response = requests.post(f"{base_url}/usuarios", json=payload)
    response_data = response.json()
    
    assert response.status_code == 400, f"Esperava erro 400, mas veio {response.status_code}"
    assert response_data["email"] == "email não pode ficar em branco", f"Mensagem inesperada: {response_data}"


def test_cadastrar_usuario_com_senha_em_branco_retorna_400():
    """
    Cenário: Cadastro com campo senha vazio
    Objetivo: Garantir que a API exige a senha para o cadastro.
    Responsável: Rebeca - Equipe QA
    """
    base_url = "https://serverest.dev"
    payload = {
        "nome": fake.name(),
        "email": fake.email(),
        "password": "",
        "administrador": "true"
    }
    
    response = requests.post(f"{base_url}/usuarios", json=payload)
    response_data = response.json()
    
    assert response.status_code == 400, f"Esperava erro 400, mas veio {response.status_code}"
    assert response_data["password"] == "password não pode ficar em branco", f"Mensagem inesperada: {response_data}"


def test_buscar_usuario_por_id_retorna_200():
    """
    Cenário: Busca de usuário pelo ID
    Objetivo: Validar se a API localiza corretamente um usuário existente.
    Responsável: Rebeca - Equipe QA
    """
    base_url = "https://serverest.dev"
    payload_criacao = {
        "nome": fake.name(),
        "email": fake.email(),
        "password": "senha_teste_123",
        "administrador": "true"
    }
    resposta_criacao = requests.post(f"{base_url}/usuarios", json=payload_criacao)
    usuario_id = resposta_criacao.json()["_id"]
    
    response = requests.get(f"{base_url}/usuarios/{usuario_id}")
    response_data = response.json()
    
    assert response.status_code == 200, f"Esperava 200, veio {response.status_code}"
    assert response_data["nome"] == payload_criacao["nome"]
    assert response_data["email"] == payload_criacao["email"]


def test_atualizar_usuario_existente_retorna_200():
    """
    Cenário: Atualização de dados do usuário (PUT)
    Objetivo: Garantir que a API altera os dados corretamente e retorna sucesso.
    Responsável: Rebeca - Equipe QA
    """
    base_url = "https://serverest.dev"
    payload_original = {
        "nome": fake.name(),
        "email": fake.email(),
        "password": "senha_original",
        "administrador": "true"
    }
    resposta_criacao = requests.post(f"{base_url}/usuarios", json=payload_original)
    usuario_id = resposta_criacao.json()["_id"]
    
    payload_atualizado = {
        "nome": f"{fake.name()} Atualizado",
        "email": payload_original["email"],
        "password": "nova_senha_123",
        "administrador": "true"
    }
    
    response = requests.put(f"{base_url}/usuarios/{usuario_id}", json=payload_atualizado)
    response_data = response.json()
    
    assert response.status_code == 200, f"Esperava 200, veio {response.status_code}"
    assert response_data["message"] == "Registro alterado com sucesso"


def test_excluir_usuario_existente_retorna_200():
    """
    Cenário: Exclusão de usuário (DELETE)
    Objetivo: Validar se a API deleta o usuário e não deixa rastros.
    Responsável: Rebeca - Equipe QA
    """
    base_url = "https://serverest.dev"
    payload = {
        "nome": fake.name(),
        "email": fake.email(),
        "password": "senha_deletar",
        "administrador": "true"
    }
    resposta_criacao = requests.post(f"{base_url}/usuarios", json=payload)
    usuario_id = resposta_criacao.json()["_id"]
    
    response = requests.delete(f"{base_url}/usuarios/{usuario_id}")
    response_data = response.json()
    
    assert response.status_code == 200, f"Esperava 200, veio {response.status_code}"
    assert response_data["message"] == "Registro excluído com sucesso"
    
    # Comportamento real da ServeRest: retorna 400 para buscas pós-deleção
    resposta_busca = requests.get(f"{base_url}/usuarios/{usuario_id}")
    assert resposta_busca.status_code == 400, "O usuário deletado ainda foi encontrado no sistema!"
