from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import streamlit as st
from langchain_core.prompts import PromptTemplate,load_prompt
load_dotenv()
model = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
st.header("Gmail Generator")

receiver_name = st.text_input("Receiver Name")
receiver_designation = st.selectbox("Receiver Designation", ["Manager", "Director", "CEO", "CTO", "CFO"])
company_name = st.text_input("Company Name")
purpose = st.selectbox("Purpose of Email", ["Request for Meeting", "Follow-up on Previous Discussion", "Introduction of New Product/Service", "Feedback Request", "Job Application"])
tone = st.selectbox("Tone of Email", ["Formal", "Informal", "Persuasive", "Friendly"])
length = st.selectbox("Length of Email", ["Short (1-2 paragraphs)", "Medium (3-5 paragraphs)", "Long (detailed explanation)"])

sender_name = st.text_input("Sender Name")
extra_instructions = st.text_area("Extra Instructions (Optional)")
template = load_prompt('email_template.json')

if st.button("Generate Email"):
    chain = template | model
    result = chain.invoke({
        "receiver": receiver_name,
        "designation": receiver_designation,
        "company": company_name,
        "purpose": purpose,
        "tone": tone,
        "length": length,
        "sender": sender_name,
        "extra": extra_instructions
    })
    st.write(result.content)

