# Plano de Testes Inicial - Evolução da Suíte ServeRest

## 1. Objetivo da Suíte
Garantir a confiabilidade, resiliência e integridade das regras de negócio dos principais endpoints da API ServeRest (Usuários, Login e Produtos), assegurando que tanto os fluxos de sucesso quanto as validações de erro estejam se comportando conforme a especificação.

## 2. Estratégia de Testes
*   **Tipo de Teste:** Testes de API funcionais e de caixa-preta.
*   **Camada:** Camada de Integração/Serviço (REST).
*   **Ferramentas:** 
    *   **Python** como linguagem base.
    *   **Pytest** como framework de execução de testes.
    *   **Requests** para comunicação HTTP.
    *   **Faker** para geração dinâmica de massa de dados.

## 3. Escopo
*   **O que está coberto:**
    *   CRUD completo de gerenciamento de Usuários (`/usuarios`).
    *   Fluxos de autenticação e geração de token de acesso (`/login`).
    *   CRUD completo de gerenciamento de Produtos (`/produtos`), incluindo validações de permissão por tipo de usuário.
*   **O que ficou fora:** Endpoints de `/carrinhos`, testes de performance/carga e testes de segurança de infraestrutura.

## 4. Cenários a Implementar (Mapeamento por Endpoint)

### Endpoint: /usuarios (Concluído)
*   Cadastro válido com retorno 201.
*   Bloqueio de e-mail duplicado com retorno 400.
*   Validação de e-mail em branco com retorno 400.
*   Validação de senha em branco com retorno 400.
*   Busca de usuário por ID com retorno 200.
*   Atualização de dados com retorno 200.
*   Exclusão de usuário com retorno 200.

### Endpoint: /login (A Implementar)
*   Login com credenciais corretas (sucesso e geração de Token).
*   Login com senha errada (retorno 401).
*   Login com e-mail inexistente (retorno 401).
*   Validação de campos de e-mail e senha vazios (retorno 400).

### Endpoint: /produtos (A Implementar)
*   Listar produtos cadastrados (retorno 200).
*   Cadastrar produto com token de administrador (retorno 201).
*   Barrar cadastro de produto se o usuário não for administrador (retorno 403/401).
*   Buscar produto por ID (retorno 200).
*   Atualizar dados de um produto (retorno 200).
*   Excluir produto do sistema (retorno 200).

## 5. Critérios de Qualidade (Definition of Done - DoD)
Um cenário de teste é considerado "pronto" quando preenche os seguintes critérios:
1.  Segue o padrão estrutural AAA (Arrange, Act, Assert).
2.  É completamente independente (não depende do sucesso de outros testes para rodar).
3.  Utiliza massa de dados dinâmica (`Faker`) sempre que aplicável.
4.  Valida tanto o *Status Code* HTTP quanto a mensagem de retorno no corpo do JSON.
5.  Passa de forma consistente em execuções repetidas (sem comportamento Flaky).