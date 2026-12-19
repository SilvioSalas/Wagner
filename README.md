# Assistente Grounded — Gemini + Streamlit Cloud

Assistente Python de domínio fechado. O documento técnico é inserido no System Prompt; não utiliza embeddings, banco vetorial ou recuperação externa. O modelo é acessado pela Gemini API e a interface pode ser publicada no Streamlit Community Cloud.

## Arquitetura
`Navegador → Streamlit Cloud → app.py → Gemini API`
O System Prompt inclui o documento de referência e regras de grounding/abstenção. A chave fica nos Secrets do Streamlit.

## Arquivos
- `app.py`: aplicação web.
- `system_prompt.txt`: contexto documental e regras.
- `docs/base_referencia.md`: manual fictício.
- `casos_teste.json`: cinco casos de validação e respostas esperadas.
- `requirements.txt`: dependências.
- `PUBLICAR_STREAMLIT.md`: tutorial completo de publicação.
- `.streamlit/secrets.toml.example`: exemplo local de configuração, sem chave real.

## Publicação
Siga `PUBLICAR_STREAMLIT.md`. Não faça commit de chaves de API. Configure `GEMINI_API_KEY` nos Secrets da aplicação Streamlit.

## Execução local opcional
```bash
pip install -r requirements.txt
streamlit run app.py
```
Crie `.streamlit/secrets.toml` com:
```toml
GEMINI_API_KEY = "SUA_CHAVE"
```

## Observação
A disponibilidade e as quotas gratuitas do Gemini e do Streamlit podem mudar. Verifique os termos atuais antes da demonstração. Prompt engineering não garante ausência absoluta de alucinações.
