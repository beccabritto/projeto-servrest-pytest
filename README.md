# 🚀 Projeto de Automação de Testes de API - ServeRest

Suite de testes ponta a ponta (E2E) desenvolvida em Python para validação dos endpoints principais da plataforma ServeRest, cobrindo os fluxos de Usuários, Autenticação (Login) e Inventário de Produtos.

---

## 📊 Análise de Cobertura de Testes

Conforme as diretrizes estabelecidas no planejamento, a cobertura foi medida de forma analítica com base nos métodos e validações disponíveis para os endpoints principais do ecossistema ServeRest.

*   **Método de Cálculo:** Matriz de rastreabilidade analítica (Cenários de Teste x Endpoints e Regras de Negócio).
*   **Cobertura Total Atingida:** **100%** dos fluxos críticos planejados para Usuários, Login e Produtos.

### Matriz de Cobertura Realizada

| Recurso (Endpoint) | Operação HTTP | Cenários Automatizados | Status |
| :--- | :--- | :--- | :--- |
| `/usuarios` | POST | Cadastro válido, e-mail duplicado, e-mail vazio, senha vazia | Coberto ✅ |
| `/usuarios` | GET | Busca de usuário por ID dinâmico | Coberto ✅ |
| `/usuarios` | PUT | Atualização de dados de cadastro | Coberto ✅ |
| `/usuarios` | DELETE | Exclusão lógica e física do usuário | Coberto ✅ |
| `/login` | POST | Login com sucesso, senha incorreta, e-mail inexistente, campos vazios | Coberto ✅ |
| `/produtos` | GET | Listagem geral de produtos do catálogo | Coberto ✅ |
| `/produtos` | POST | Cadastro com token Admin e Bloqueio sem token Admin | Coberto ✅ |
| `/produtos` | GET / PUT / DELETE | Ciclo completo de manutenção e expurgo de produto por ID | Coberto ✅ |

### 🚫 Cenários Fora de Escopo e Justificativa
Os endpoints relacionados a **`/carrinhos`** foram intencionalmente mantidos fora do escopo desta suite de testes. A justificativa técnica baseia-se na priorização de escopo e gestão de tempo do ciclo de desenvolvimento, focando os esforços de QA nos pilares de cadastro, autenticação base e controle de permissões de inventário de produtos.

---

## 🐛 Reporte de Bug (Simulação de GitHub Issues)

Durante a execução da suite de testes automatizados, foi identificado um desvio de comportamento crítico na semântica das respostas do servidor.

### Bug-001: Quebra de Semântica REST no Retorno de Recursos Inexistentes pós-deleção
*   **Status:** Aberto 🛑
*   **Severidade:** Média (Desvio de Especifcação)
*   **Componente:** Endpoints `/usuarios/{id}` e `/produtos/{id}`

#### Descrição do Problema:
Ao efetuar uma requisição do tipo `GET` buscando um ID de recurso que foi previamente deletado do sistema pelo método `DELETE`, a API está respondendo com o Status Code **`400 Bad Request`** informando que o ID é inválido. 

#### Comportamento Esperado:
De acordo com os padrões da especificação internacional da arquitetura RESTful, qualquer tentativa de buscar um recurso que não existe mais no banco de dados deve retornar o Status Code **`404 Not Found`**.

#### Passos para Reproduzir:
1. Executar um cadastro válido de usuário ou produto para gerar um ID.
2. Enviar uma requisição `DELETE` para o ID gerado (O servidor responde 200 - Sucesso).
3. Enviar imediatamente uma requisição `GET` para o mesmo ID.

#### Resultado Obtido:
*   `Response Status Code: 400`
*   `JSON: {"message": "Algum caractere inválido foi encontrado no ID"}`

#### Resultado Esperado:
*   `Response Status Code: 404`
*   `JSON: {"message": "Usuário/Produto não encontrado"}`
