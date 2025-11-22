from openai import OpenAI
import streamlit as st

API_KEY = ""
ROLE = "Sei un medico." # Definisce il ruolo

client = OpenAI(api_key=API_KEY)

st.title("VitalAI: Prevention made simple")
prompt = st.text_area("Ciao, aiutami ad aiutarti:")

if st.button("Invia"):
    res = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    st.write("### Risposta:")
    st.write(res.choices[0].message.content)