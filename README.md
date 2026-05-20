# CMAE Management System (Synapse EduCare)

Um protótipo de sistema Django para gestão de pacientes, consultas, gravações, chat de suporte com IA e fila de espera escolar.

## Visão Geral

Este projeto foi desenvolvido como uma plataforma de apoio para escolas e serviços de saúde educacional, com foco em:

- Gestão de pacientes e alunos em acompanhamento.
- Registro de consultas e gravações de atendimentos.
- Extração de resumos e avaliação de humor via IA.
- Resposta a perguntas usando RAG (Retrieval-Augmented Generation) com contexto de transcrições.
- Controle de fila de espera por especialidade, prioridade e status.
- Envio de mensagens externas via API Evolution.

## Aplicações Django

O projeto está organizado em três apps principais:

- `usuarios`
  - Cadastro e login de usuários.
  - Gerenciamento de pacientes.
  - Dashboard com métricas de fila e sessões.

- `consultas`
  - Cadastro de gravações de atendimento.
  - Exibição de consultas e histórico de pacientes.
  - Chat e streaming de respostas com suporte a IA.
  - Revisão de conteúdo gerado pela IA.
  - Visualização de referências e contexto de treinamento.

- `fila`
  - Lista de espera de alunos por especialidade.
  - Inclusão de novos pedidos de atendimento.
  - Atualização de status de atendimento.

## Tecnologias Utilizadas

- Python 3.x
- Django 5.2.7
- SQLite (banco de dados local padrão)
- LangChain
- OpenAI (`gpt-4.1-mini`)
- FAISS para vetorização local
- Django-Q para processamento assíncrono
- Whitenoise para servir arquivos estáticos
- Requests para integração externa com API Evolution
- `python-decouple` / `python-dotenv` para variáveis de ambiente

## Requisitos

- Python 3.11+ recomendado
- `pip` instalado
- Conta e chave de API OpenAI
- Dependências do projeto instaladas a partir de `requirements.txt`

## Instalação e Setup Local

1. Crie e ative um ambiente virtual:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. Instale as dependências:

   ```powershell
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

3. Configure variáveis de ambiente:

   - `OPENAI_API_KEY`: chave de API da OpenAI.
   - `DEBUG`: `True` ou `False`.

   Exemplo de arquivo `.env`:

   ```text
   DEBUG=True
   OPENAI_API_KEY=your_openai_api_key_here
   ```

4. Crie o banco e aplique migrações:

   ```powershell
   python manage.py migrate
   ```

5. (Opcional) Crie um usuário administrador Django:

   ```powershell
   python manage.py createsuperuser
   ```

6. Execute o servidor de desenvolvimento:

   ```powershell
   python manage.py runserver
   ```

7. Acesse a aplicação:

   - Interface principal: `http://127.0.0.1:8000/`
   - Admin Django: `http://127.0.0.1:8000/admin/`

## Arquitetura de Rotas

### Rotas principais

- `http://localhost:8000/admin/`
- `http://localhost:8000/usuarios/cadastro/`
- `http://localhost:8000/usuarios/login/`
- `http://localhost:8000/usuarios/pacientes/`
- `http://localhost:8000/dashboard/`
- `http://localhost:8000/consultas/<id>/`
- `http://localhost:8000/consultas/chat/<id>`
- `http://localhost:8000/consultas/chat-cmae/<id>/`
- `http://localhost:8000/consultas/gravacao/<id>`
- `http://localhost:8000/fila/`
- `http://localhost:8000/fila/adicionar/`

## Funcionalidades Principais

### Usuários e Pacientes

- Cadastro seguro de novos usuários.
- Login com autenticação Django.
- Área de listagem de pacientes.
- Criação de paciente com informações básicas e campos específicos para escola, CPF, responsável e etapa de ensino.

### Consultas e Gravações

- Upload de gravações associadas a pacientes.
- Campos de metadados para especialidade, tipo de atendimento, indicador de progresso, objetivos, atividades e respostas do aluno.
- Marcações de revisão quando a IA gerar conteúdo para conferência profissional.
- Histórico de consultas com gráficos de humor e datas.

### Chat e RAG

- Chat padrão e chat CMAE com prompt adaptado.
- Streaming de respostas via `StreamingHttpResponse` para entregar interações em tempo real.
- Construção de vetor DB local por paciente em `faiss_banco/faiss_<id>`.
- Recuperação de documentos relevantes e geração de respostas baseadas em contexto de transcrições.

### IA e Agentes

- `consultas/agents.py` define agentes de IA para:
  - Resumo de transcrições (`SummaryAgent`, `SummaryCMAEAgent`).
  - Avaliação de humor (`EvaluationAgent`).
  - Contexto de busca e resposta RAG (`RAGContext`).
- Usa prompts customizados em `prompts/prompts.py`.
- Suporte a pré-processamento e chunking de texto.

### Fila de Espera

- Registro de solicitação de atendimento com prioridade e status.
- Opção de marcar vulnerabilidade social.
- Cálculo automático de protocolo e dias na fila.
- Atualização de status para acompanhar o fluxo de atendimento.

### Integração Externa

- Envio de mensagens via API Evolution com `consultas/wrapper_evolutionapi.py`.
- Método `SendMessage.send_message` envia texto para instância externa usando token de API embutido.

## Modelos de Dados

### `usuarios.Pacientes`

- `nome`, `descricao`, `foto`, `ativo`, `telefone`
- `cpf`, `data_nascimento`, `escola_origem`, `responsavel_legal`, `etapa_ensino`

### `consultas.Gravacoes`

- `video`, `data`, `transcrever`, `paciente`, `humor`, `transcricao`
- `resumo`, `segmentos`
- Campos CMAE: `especialidade`, `tipo_atendimento`, `indicador_progresso`, `objetivos_sessao`, `atividades_realizadas`, `resposta_do_aluno`, `objetivos_proxima_sessao`, `ia_revisada_pelo_profissional`

### `consultas.DataTreinamento`

- `recording` (FK para `Gravacoes`)
- `text`

### `consultas.Pergunta`

- `data_treinamento` (M2M com `DataTreinamento`)
- `pergunta`

### `fila.FilaEspera`

- `aluno`, `especialidade`, `data_entrada_fila`, `data_saida_fila`, `status`, `prioridade`
- `justificativa_prioridade`, `eh_vulnerabilidade`, `escola_origem`, `observacoes`, `numero_protocolo`

## Configuração de Arquivos Estáticos e Mídia

- `STATIC_URL = 'static/'`
- `STATICFILES_DIRS` inclui `templates/static`
- `STATIC_ROOT` é `staticfiles`
- `MEDIA_ROOT` é `media`
- `MEDIA_URL` é `/media/`

## Notas de Produção

- `DEBUG` deve ser `False` em produção.
- `SECRET_KEY` não deve ficar exposto em repositórios públicos.
- `ALLOWED_HOSTS` deve ser configurado adequadamente.
- Considere migrar de SQLite para PostgreSQL ou outra DB robusta em produção.
- Evaluate secure handling of uploads, auth, CSRF and rate limiting.

## Melhorias Recomendadas

- Adicionar proteção de acesso a todas as views de pacientes e consultas.
- Melhorar validação de formulários e tratamento de erros.
- Documentar `Dockerfile` e scripts de produção se o deploy for necessário.
- Implementar testes automatizados para `usuarios`, `consultas` e `fila`.
- Separar as credenciais externas da API Evolution em variáveis de ambiente.
- Adicionar controle de permissões de usuário e grupos.
