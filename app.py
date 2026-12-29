import streamlit as st
from groq import Groq
import os
from dotenv import load_dotenv
import wikipedia

load_dotenv()
API_KEY = os.getenv("GROQ_API_KEY")
if not API_KEY:
    st.error("Chave da API do Groq não encontrada.")
    st.stop()

client = Groq(api_key=API_KEY)

st.set_page_config(page_title="Tutor IA em Etapas", page_icon="📚")
st.title("📚 Tutor IA: Aprendizado Detalhado em Etapas")
st.markdown(
    "Peça qualquer assunto e receba uma explicação profunda, dividida em partes.")

# --- Sidebar para Configurações ---
with st.sidebar:
    st.header("⚙️ Configurações do Modelo")
    available_models = [
        "openai/gpt-oss-120b",   # ✅ Ativo - primeira escolha
        "openai/gpt-oss-20b",    # ✅ Ativo - mais rápido
        "qwen/qwen3.8-27b",      # ✅ Ativo - alternativa
    ]
    selected_model = st.selectbox(
        "Escolha o modelo de IA:", available_models, index=0)
    st.caption(
        "Dica: 'llama-3.3-70b' é ótimo para instruções complexas. 'mixtral' é muito bom para raciocínio lógico.")

# --- Interface Principal ---
tema = st.text_input("Qual assunto você quer estudar?",
                     placeholder="Ex: Teoria da Relatividade, Revolução Industrial, Funções Trigonométricas...")
nivel = st.selectbox("Nível de escolaridade:", [
                     "Iniciante", "Intermediário", "Avançado"])
formato = st.radio("Formato de estudo:", [
                   "Resumo Explicativo Detalhado", "Questões de Múltipla Escolha"])

if st.button("Gerar Material de Estudo"):
    if not tema:
        st.warning("Por favor, digite um tema.")
    else:
        with st.spinner(f"Tutor está preparando o material sobre '{tema}'..."):
            try:
                # ========== NOVO: Busca na Wikipedia ==========
                contexto_wiki = ""
                try:
                    busca_wiki = wikipedia.summary(
                        tema, sentences=10)  # 10 frases
                    contexto_wiki = f"\n\n**Informações da Wikipedia para enriquecer sua resposta:**\n{busca_wiki}\n\n"
                except wikipedia.exceptions.DisambiguationError as e:
                    contexto_wiki = f"\n\n**A Wikipedia sugeriu múltiplos títulos para '{tema}':** {e.options[:5]}. Use essas palavras-chave como base.\n\n"
                except wikipedia.exceptions.PageError:
                    contexto_wiki = f"\n\n**Nenhuma página da Wikipedia foi encontrada para '{tema}'.**\n\n"
                except Exception as e:
                    contexto_wiki = f"\n\n**Erro ao acessar Wikipedia:** {str(e)}\n\n"
                # =============================================

                # --- ETAPA 1: Criar o Plano de Estudo ---
                st.info("📝 **Etapa 1/2: Organizando o plano de estudo...**")
                plan_prompt = f"""
                Você é um professor especialista. Um aluno de nível {nivel} quer aprender sobre '{tema}'.
                Crie um **plano de estudo** para ensinar este assunto de forma completa.
                O plano deve ser uma lista de **5 a 7 seções principais** que cubram do básico ao avançado.
                Use títulos claros e diretos para cada seção.
                Retorne APENAS a lista numerada de seções.
                {contexto_wiki}
                """

                plan_response = client.chat.completions.create(
                    messages=[{"role": "system", "content": "Você é um criador de planos de estudo."}, {
                        "role": "user", "content": plan_prompt}],
                    model=selected_model,
                    temperature=0.5,
                    max_tokens=500,
                )
                plano_secoes = plan_response.choices[0].message.content
                st.success(
                    "✅ Plano de estudo gerado! Agora, desenvolvendo cada seção...")

                # --- ETAPA 2: Desenvolver o Conteúdo Completo ---
                st.info("✍️ **Etapa 2/2: Escrevendo o material de estudo...**")
                secoes = [linha.split('. ', 1)[-1] for linha in plano_secoes.split(
                    '\n') if linha.strip() and linha[0].isdigit()]

                if not secoes:
                    secoes = plano_secoes.split('\n')

                resposta_final = ""
                for i, secao in enumerate(secoes):
                    st.info(
                        f"   Processando seção {i+1} de {len(secoes)}: **{secao[:50]}...** ")
                    secao_prompt = f"""
Você é um professor especialista. Um aluno de nível {nivel} está estudando '{tema}'.
Desenvolva a seção com o título: '{secao}'.

**Instruções:**
- Use um tom didático e acessível.
- Se o formato escolhido for 'Questões de Múltipla Escolha', crie 3 questões com gabarito para esta seção.
- Forneça **exemplos práticos** e analogias sempre que possível.
- Termine com um pequeno parágrafo de conclusão para esta seção.
{contexto_wiki}
"""
                    secao_response = client.chat.completions.create(
                        messages=[{"role": "system", "content": f"Você é um professor paciente e detalhista, escrevendo para alunos de nível {nivel}."}, {
                            "role": "user", "content": secao_prompt}],
                        model=selected_model,
                        temperature=0.7,
                        max_tokens=1500,
                    )
                    resposta_final += f"\n\n## {secao}\n\n"
                    resposta_final += secao_response.choices[0].message.content

                st.success("🎉 Material de estudo gerado com sucesso!")
                st.markdown(resposta_final)

                # Exibir totais de tokens da última chamada como referência
                usage = secao_response.usage
                st.caption(
                    f"Tokens totais (última seção): {usage.completion_tokens} de saída. Assim você pode gerenciar sua cota diária!")

            except Exception as e:
                st.error(f"Erro durante a geração: {e}")
