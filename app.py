import streamlit as st
import google.generativeai as genai

st.set_page_config(page_title="Study Buddy Agent", page_icon="📚")
st.title("📚 Study Buddy Agent")
st.write("1st Year Students ku - Topic kudutha, Agent thanaave Notes + MCQ ready pannum!")

API_KEY = "UNGA_GEMINI_API_KEY_INGA_PODU"
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

topic = st.text_input("Enna Topic? Ex: Python Loops")
lang = st.selectbox("Language?", ["Tamil + English (Tanglish)", "Full English"])

if st.button("Agent ah Start Pannu 🚀"):
    if topic == "":
        st.warning("Dai topic podu da!")
    else:
        with st.spinner("Agent research pannitu irukku..."):
            prompt = f"You are Study Buddy Agent for 1st year students. Topic: {topic}, Language: {lang}. Give: 1. SIMPLE NOTES - 5 points with 1 real life example. 2. 3 Important Exam Questions. 3. 5 MCQ with options and answer. Make it very simple for beginners."
            response = model.generate_content(prompt)
            st.success("Mudichachu da!")
            st.markdown(response.text)
            st.balloons()

st.markdown("---")
st.write("Made by CSE 1st Year | Agentware Hackathon 2026 | Track 3 - Research & Study")
