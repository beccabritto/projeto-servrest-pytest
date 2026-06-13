import requests
from faker import Faker

# Inicializa o Faker para gerar dados dos produtos
fake = Faker()

def obter_token_admin_valido():
    """Função auxiliar para cadastrar um admin e logar, retornando o Token"""
    base_url = "https://serverest.dev"
    email = fake.email()
    senha = "senha_admin_123"
    
    # 1. Cadastra um usuário Administrador
    payload_cadastro = {
        "nome": fake.name(),
        "email": email,
        "password": senha,
        "administrador": "true"
    }
    requests.post(f"{base_url}/usuarios", json=payload_cadastro)
    
    # 2. Faz o login para capturar o token
    payload_login = {"email": email, "password": senha}
    response = requests.post(f"{base_url}/login", json=payload_login)
    return response.json()["authorization"]


def test_listar_produtos_retorna_200():
    """
    Cenário: Listagem de produtos cadastrados
    Objetivo: Validar se a API retorna a lista de produtos corretamente com status 200.
    Responsável: Rebeca - Equipe QA
    """
    base_url = "https://serverest.dev"
    
    # ACT: Envia o GET para listar os produtos (não exige token)
    response = requests.get(f"{base_url}/produtos")
    
    # ASSERT: Valida o sucesso da requisição
    assert response.status_code == 200, f"Esperava 200, veio {response.status_code}"
    assert "produtos" in response.json(), "Lista de produtos não encontrada na resposta"


def test_cadastrar_produto_com_sucesso_retorna_201():
    """
    Cenário: Cadastro de produto por um Administrador
    Objetivo: Garantir que um usuário com token de admin consegue cadastrar produtos.
    Responsável: Rebeca - Equipe QA
    """
    base_url = "https://serverest.dev"
    
    # ARRANGE: Obtemos o token de admin dinamicamente
    token = obter_token_admin_valido()
    headers = {"Authorization": token}
    
    payload_produto = {
        "nome": f"Produto {fake.word()} {fake.random_int(min=1000, max=9999)}",
        "preco": fake.random_int(min=10, max=500),
        "descricao": "Item de Teste Automatizado",
        "quantidade": fake.random_int(min=1, max=100)
    }
    
    # ACT: Envia o POST passando os headers com o Token de autorização
    response = requests.post(f"{base_url}/produtos", json=payload_produto, headers=headers)
    response_data = response.json()
    
    # ASSERT: Valida se o produto foi criado
    assert response.status_code == 201, f"Esperava 201, veio {response.status_code}"
    assert response_data["message"] == "Cadastro realizado com sucesso"
    assert "_id" in response_data, "ID do produto não foi gerado"


def test_cadastrar_produto_sem_token_de_admin_retorna_403_ou_401():
    """
    Cenário: Cadastro de produto sem permissão de Administrador
    Objetivo: Validar o bloqueio de segurança ao tentar criar um produto sem token válido.
    Responsável: Rebeca - Equipe QA
    """
    base_url = "https://serverest.dev"
    
    # ARRANGE: Enviamos um header vazio ou inválido para simular a quebra de segurança
    headers = {"Authorization": "TokenInvalido123"}
    payload_produto = {
        "nome": f"Produto Fake {fake.word()}",
        "preco": 100,
        "descricao": "Tentativa de Fraude",
        "quantidade": 10
    }
    
    # ACT: Envia a requisição sem permissão real
    response = requests.post(f"{base_url}/produtos", json=payload_produto, headers=headers)
    
    # ASSERT: Deve barrar com erro de autorização (401 ou 403)
    assert response.status_code in [401, 403], f"Esperava bloqueio de segurança, veio {response.status_code}"


def test_ciclo_completo_produto_get_put_delete():
    """
    Cenário: CRUD Completo de Produto (Buscar por ID, Atualizar e Excluir)
    Objetivo: Validar a manutenção e deleção de produtos existentes usando o token correto.
    Responsável: Rebeca - Equipe QA
    """
    base_url = "https://serverest.dev"
    token = obter_token_admin_valido()
    headers = {"Authorization": token}
    
    # 1. ARRANGE: Cria um produto base para o teste
    payload_inicial = {
        "nome": f"Produto CRUD {fake.word()} {fake.random_int(min=1000, max=9999)}",
        "preco": 50,
        "descricao": "Original",
        "quantidade": 5
    }
    criacao = requests.post(f"{base_url}/produtos", json=payload_inicial, headers=headers)
    produto_id = criacao.json()["_id"]
    
    # 2. ACT & ASSERT (GET): Busca por ID
    busca = requests.get(f"{base_url}/produtos/{produto_id}")
    assert busca.status_code == 200, "Erro ao buscar o produto criado"
    
    # 3. ACT & ASSERT (PUT): Atualização do Produto
    payload_alterado = {
        "nome": payload_inicial["nome"],
        "preco": 99,  # Mudando o preço
        "descricao": "Descrição Atualizada Sênior",
        "quantidade": 20
    }
    atualizacao = requests.put(f"{base_url}/produtos/{produto_id}", json=payload_alterado, headers=headers)
    assert atualizacao.status_code == 200, "Erro ao atualizar os dados do produto"
    assert atualizacao.json()["message"] == "Registro alterado com sucesso"
    
    # 4. ACT & ASSERT (DELETE): Exclusão do Produto
    exclusao = requests.delete(f"{base_url}/produtos/{produto_id}", headers=headers)
    assert exclusao.status_code == 200, "Erro ao tentar deletar o produto"
    assert exclusao.json()["message"] == "Registro excluído com sucesso"