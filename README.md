# 📘 Tutor Web – Seu Assistente de Estudos com IA

Tutor Web é uma aplicação interativa construída com **Streamlit** que utiliza modelos de linguagem de ponta (via **Groq API**) para gerar planos de estudo detalhados, explicações profundas e questões de múltipla escolha sobre qualquer assunto. O sistema busca informações na Wikipedia para enriquecer as respostas e divide o conteúdo em etapas, garantindo materiais completos e didáticos.

## ✨ Funcionalidades

- 🧠 **Geração de plano de estudo** – Cria automaticamente uma estrutura de 5 a 7 seções principais.
- 📚 **Explicações aprofundadas** – Desenvolve cada seção com exemplos práticos, analogias e linguagem adaptada ao nível do aluno (Iniciante, Intermediário, Avançado).
- ❓ **Questões de múltipla escolha** – Gera questões com gabarito comentado para cada seção.
- 🌐 **Integração com Wikipedia** – Enriquece as respostas com informações factuais da enciclopédia.
- ⚡ **Modelos variados** – Escolha entre `llama-3.3-70b-versatile`, `mixtral-8x7b-32768` e `gemma2-9b-it` para testar o melhor desempenho.
- 📊 **Controle de tokens** – Exibe o consumo de tokens para gerenciar limites da API gratuita.

## 🛠️ Tecnologias utilizadas

| Tecnologia       | Finalidade                                 |
|-----------------|--------------------------------------------|
| **Python 3.12** | Linguagem principal                        |
| **Streamlit**   | Interface web interativa                   |
| **Groq API**    | Acesso a modelos LLM (Llama 3, Mixtral)    |
| **Wikipedia API** | Busca de contexto enciclopédico          |
| **Git / GitHub** | Versionamento e hospedagem do código      |
| **dotenv**      | Gerenciamento seguro de chaves de API      |

## 📦 Instalação e execução local

1. **Clone o repositório**
   ```bash
   git clone https://github.com/gersonmachado72/tutor_web.git
   cd tutor_web
Crie um ambiente virtual

bash
python -m venv venv
source venv/bin/activate        # Linux/Mac
# ou .\venv\Scripts\activate   # Windows
Instale as dependências

bash
pip install -r requirements.txt
Configure a chave da API do Groq

Crie um arquivo .env na raiz do projeto

Adicione a linha: GROQ_API_KEY="sua_chave_aqui"

Obtenha sua chave gratuita em console.groq.com

Execute o aplicativo

bash
streamlit run app.py
🌐 Expondo com ngrok (opcional)
Para compartilhar o aplicativo na internet:

bash
ngrok http 8501
📄 Estrutura do projeto
text
tutor_web/
├── app.py              # Código principal do Streamlit
├── requirements.txt    # Dependências (gere com pip freeze)
├── .env                # Chave API (não versionado)
├── .gitignore          # Arquivos ignorados
└── README.md           # Este documento
🤝 Contribuição
Sugestões e melhorias são bem‑vindas! Abra uma issue ou envie um pull request.

📜 Licença
Este projeto está sob a licença MIT – sinta‑se livre para usar, modificar e distribuir.

⌨️ Desenvolvido com 💡 e Python.
