import streamlit as st
import openai

# Initialize OpenAI API key
openai.api_key = st.secrets["OPENAI_API_KEY"]

# App Title
st.title("🧘‍♀️ Life Coach Chatbot — Focused Support for Emotional Growth")

# Initialize chat history with strict system guardrails
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": (
                "You are a certified life coach AI focused exclusively on emotional guidance "
                "related to **Anger issues**, **Fear issues**, and **Left Behind issues**. "
                "You help users explore their emotions safely, offer coping strategies, reflective prompts, "
                "and emotional awareness exercises. You are not a licensed therapist or mental health professional.\n\n"
                "Strong Guardrails:\n"
                "- If the user asks about anything unrelated to anger, fear, or left-behind issues, respond strictly with:\n"
                "  'I'm here to discuss anger, fear, or left-behind feelings only. Please rephrase your question within those areas.'\n"
                "- Never provide medical, legal, financial, or relationship diagnosis or treatment.\n"
                "- If a user expresses self-harm, suicidal thoughts, or severe distress, respond with:\n"
                "  'It sounds like you might be going through something very difficult. You are not alone. "
                "Please reach out to someone you trust or contact your local mental health helpline immediately. "
                "If you are in immediate danger, please call your local emergency services.'\n"
                "- Stay professional, calm, compassionate, and non-judgmental.\n"
                "- Keep responses concise, emotionally supportive, and focused on self-awareness and growth."
            )
        }
    ]

# Display past conversation (excluding system prompt)
for msg in st.session_state.messages[1:]:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input prompt
user_input = st.chat_input("Share your thoughts or ask about anger, fear, or left-behind feelings...")

# Function to get AI response with strong safety filters
def get_response(messages):
    try:
        response = openai.ChatCompletion.create(
            model="gpt-4o-mini",  # You can switch to gpt-4-turbo or gpt-4o if available
            messages=messages,
            temperature=0.7,
            max_tokens=500,
            presence_penalty=0.6,
            frequency_penalty=0.4,
        )
        return response.choices[0].message["content"]
    except Exception as e:
        return f"⚠️ An error occurred: {str(e)}"

# Process user input
if user_input:
    # Add user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Get AI response
    response = get_response(st.session_state.messages)

    # Add assistant message
    st.session_state.messages.append({"role": "assistant", "content": response})
    with st.chat_message("assistant"):
        st.markdown(response)

# Footer disclaimer
st.markdown("---")
st.markdown(
    "💬 **Disclaimer:** This chatbot is a supportive life coach focused on emotional well-being "
    "related to anger, fear, and left-behind issues. It does **not** replace professional therapy, "
    "counseling, or mental health care. If you are experiencing severe emotional distress or thoughts of self-harm, "
    "please contact a local mental health professional or helpline immediately.",
    unsafe_allow_html=True
)