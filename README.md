# Relatório de IA

Um gerador automatizado de relatórios desenvolvido com LangChain, LangGraph e modelos de linguagem (LLMs via Grok), capaz de transformar uma única pergunta em um relatório completo e estruturado.

O sistema realiza o planejamento, pesquisa e escrita do conteúdo de forma autônoma, simulando um assistente de pesquisa inteligente.

---

# Funcionalidades

- Planejador de pesquisa — divide o tema principal em subtópicos estratégicos.
- Agente pesquisador — coleta e analisa informações relevantes para cada subtópico.
- Agente escritor — gera o relatório final de forma coesa e estruturada.
- Exportação de relatórios — opção de salvar em Word (.docx), PDF (.pdf) ou ambos.
- Modo somente leitura (PDF) — gera relatórios protegidos contra edição.
- Gerenciamento de estado — implementado com graph/state.py, mantém o contexto entre as etapas.

## Tecnologias utilizadas

- [LangChain](https://www.langchain.com/)  
- [LangGraph](https://python.langchain.com/docs/langgraph)  
- [Tavily](https://tavily.com/)  
- [Python 3.10+](https://www.python.org/)  
- [Virtualenv](https://docs.python.org/3/library/venv.html)  

---

## Estrutura do projeto

```
Relatorio-de-IA/
│── config/                # Configurações e modelos
│── src/
│   ├── agents/            # Agentes especializados (planejamento, pesquisa e escrita)
│   ├── graph/             # Fluxo de execução e estado compartilhado
│── venv/                  # Ambiente virtual (não versionado)
│── .env.example           # Exemplo de variáveis de ambiente
│── main.py                # Ponto de entrada da aplicação
│── requirements.txt       # Dependências do projeto
```

---

## Como rodar o projeto

1. Clonar o repositório
git clone https://github.com/Hmachadoo/Relatorio-de-IA.git
cd Relatorio-de-IA

2. Criar e ativar o ambiente virtual
python -m venv venv
source venv/bin/activate   # Linux / Mac
venv\Scripts\activate      # Windows

3. Instalar dependências
pip install -r requirements.txt

4. Configurar variáveis de ambiente

Copie o arquivo .env.example e renomeie para .env, preenchendo com suas credenciais (ex: chave da API Grok).

cp .env.example .env

5. Executar o projeto
python main.py


Durante a execução, o sistema solicitará o tema do relatório e perguntará o formato de saída desejado:

Word (.docx)

PDF (.pdf)

Ambos

O relatório será gerado automaticamente na pasta raiz do projeto.

---

## Autor

Projeto desenvolvido por **Henrique Machado**  — estudante de tecnologia com foco em IA aplicada, Python e agentes inteligentes.

