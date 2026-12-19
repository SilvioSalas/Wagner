import streamlit as st
from pathlib import Path
from google import genai
from google.genai import types

BASE_DIR = Path(__file__).resolve().parent
SYSTEM_PROMPT = (BASE_DIR / "system_prompt.txt").read_text(encoding="utf-8")
MODEL = "gemini-2.5-flash"

st.set_page_config(page_title="Assistente Grounded — Microrrede", page_icon="⚡")
st.title("⚡ Assistente técnico — Microrrede FV + BESS")
st.caption("Domínio fechado • fonte documental única • grounding estrito")

api_key = st.secrets.get("GEMINI_API_KEY", "")
if not api_key:
    st.error("A chave GEMINI_API_KEY não foi configurada nos Secrets do Streamlit.")
    st.info("Consulte o arquivo PUBLICAR_STREAMLIT.md para configurar a aplicação.")
    st.stop()

client = genai.Client(api_key=api_key)

with st.sidebar:
    st.subheader("Configuração")
    st.write(f"Modelo: `{MODEL}`")
    st.write("Base: `docs/base_referencia.md`")
    st.write("Sem banco vetorial e sem consulta a fontes externas.")
    if st.button("Limpar conversa"):
        st.session_state.messages = []
        st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("Faça uma pergunta sobre o manual...")
if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Consultando exclusivamente o manual..."):
            try:
                response = client.models.generate_content(
                    model=MODEL,
                    contents=question,
                    config=types.GenerateContentConfig(
                        system_instruction=SYSTEM_PROMPT,
                        temperature=0,
                    ),
                )
                answer = (response.text or "").strip()
                if not answer:
                    answer = "Não foi possível obter uma resposta do modelo. Tente novamente."
            except Exception as e:
                st.error("Falha na consulta ao Gemini.")
                st.write("Tipo do erro:", type(e).__name__)
                st.code(str(e))
    
            st.markdown(answer)
    st.session_state.messages.append({"role": "assistant", "content": answer})
