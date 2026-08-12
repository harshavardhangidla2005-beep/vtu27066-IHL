import streamlit as st
from agent import run_agent,BASE_URL,MODEL
st.set_page_config(page_title="HankyX AI",page_icon="🤖")
st.title("⚡ HankyX AI")
st.caption("Private • Local • Offline AI Agent powered by LM Studio")
with st.sidebar:
    st.header("Local Server")
    base=st.text_input("LM Studio API URL",BASE_URL)
    model=st.text_input("Model ID",MODEL)
    temp=st.slider("Temperature",0.,1.,.2,.05)
    tokens=st.number_input("Max tokens",100,4000,1000,100)
    if st.button("Clear chat"): st.session_state.messages=[]; st.rerun()
if "messages" not in st.session_state: st.session_state.messages=[]
for m in st.session_state.messages:
    with st.chat_message(m["role"]): st.markdown(m["content"])
q=st.chat_input("Ask HankyX AI...")
if q:
    st.session_state.messages.append({"role":"user","content":q})
    with st.chat_message("user"): st.markdown(q)
    history=[m for m in st.session_state.messages[:-1] if m["role"] in ("user","assistant")]
    with st.chat_message("assistant"):
        try:
            with st.spinner("Thinking locally..."):
                ans,_=run_agent(q,model=model,base_url=base,history=history,temperature=temp,max_tokens=tokens)
            st.markdown(ans); st.session_state.messages.append({"role":"assistant","content":ans})
        except Exception as e:
            st.error(f"Could not connect to LM Studio: {e}")
            st.info("Load a model in LM Studio and start its Local Server.")
