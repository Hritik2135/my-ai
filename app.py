import streamlit as st
import requests

st.title("Mera Apna AI")
api_key = st.sidebar.text_input("Groq API Key daalo", type="password")
mode = st.sidebar.radio("Mode chuno", ["General Chat", "My Trained AI"])

trained_text = ""
if mode == "My Trained AI":
    file = st.file_uploader("Apni file upload karke train karo", type=["txt"])
    if file:
        trained_text = file.read().decode("utf-8", errors="ignore")
        st.success("Train ho gaya! Ab sawal pucho.")

if "msgs" not in st.session_state:
    st.session_state.msgs = []

for m in st.session_state.msgs:
    st.chat_message(m["role"]).write(m["content"])

q = st.chat_input("Sawal pucho...")
if q:
    st.session_state.msgs.append({"role":"user","content":q})
    st.chat_message("user").write(q)
    
    if mode == "My Trained AI" and trained_text:
        system = f"Sirf is jaankari se jawab do. Agar jawab isme nahi hai to bolo mujhe nahi pata.\n\nJaankari:\n{trained_text[:8000]}"
    else:
        system = "Tum ek helpful AI ho. User ki language me jawab do."
    
    res = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={"Authorization": f"Bearer {api_key}"},
        json={"model":"llama-3.3-70b-versatile","messages":[{"role":"system","content":system},{"role":"user","content":q}]}
    )
    ans = res.json()["choices"][0]["message"]["content"] if res.ok else "API Key galat hai ya khatm ho gayi"
    st.session_state.msgs.append({"role":"assistant","content":ans})
    st.chat_message("assistant").write(ans)
