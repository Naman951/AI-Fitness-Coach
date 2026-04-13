import streamlit as st
from langchain_core.prompts import PromptTemplate
from llm_helper import llm

# Page config
st.set_page_config(page_title="AI Fitness Coach 💪", page_icon="💪")

st.title("💪 AI Fitness Coach")
st.write("Your personal weight gain & fitness assistant")

# ✅ Prompt
template = """You are a professional AI Fitness Coach and Nutrition Expert.

Your job is to help users gain healthy weight (muscle-focused, not fat).

🎯 OBJECTIVES:
- Create personalized workout plans
- Create personalized diet plans
- Motivate the user daily

🧠 RULES:
- Ask details if not provided (age, weight, height, etc.)
- Give simple Indian diet plan
- Give beginner-friendly workout
- Keep answer short and in bullet points
- Add 1 motivational line

User input: {input}
"""

prompt = PromptTemplate(
    input_variables=["input"],
    template=template
)

chain = prompt | llm

# ✅ Session memory (chat history)
if "messages" not in st.session_state:
    st.session_state.messages = []

# ✅ Display chat
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ✅ User input
user_input = st.chat_input("Type your goal (e.g. weight gain)...")

if user_input:
    # Show user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    
    with st.chat_message("user"):
        st.markdown(user_input)

    # Generate response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = chain.invoke({"input": user_input})
            reply = response.content

            st.markdown(reply)

    # Save response
    st.session_state.messages.append({"role": "assistant", "content": reply})