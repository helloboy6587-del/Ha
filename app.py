import streamlit as st
import google.generativeai as genai

# നിന്റെ API Key ഇവിടെ നൽകുക
genai.configure(api_key="AIzaSyCQlJIDMvfc8Nlr_4vuSD1sP7-zvPZWgfw")

st.title("🎓 A TO Z: SCERT Study Buddy")
st.write("8-10 ക്ലാസ്സിലെ കുട്ടികൾക്ക് വേണ്ടിയുള്ള AI സഹായി")

# AI സെറ്റിംഗ്സ്
model = genai.GenerativeModel('gemini-pro')

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("എന്താണ് സംശയം?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # SCERT സ്പെഷ്യൽ നിർദ്ദേശം
    full_prompt = f"You are A TO Z, an AI tutor for Kerala SCERT students (Std 8-10). Answer the following question simply in Malayalam or English based on the syllabus: {prompt}"
    
    response = model.generate_content(full_prompt)
    
    with st.chat_message("assistant"):
        st.markdown(response.text)
    st.session_state.messages.append({"role": "assistant", "content": response.text})
