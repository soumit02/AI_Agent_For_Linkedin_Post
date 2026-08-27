import streamlit as st
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate

# ==========================================
# 1. Load Environment Variables
# ==========================================
# This reads the .env file and loads the variables securely
load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")
BASE_URL = os.getenv("BASE_URL")
MODEL_NAME = os.getenv("MODEL_NAME")

# ==========================================
# 2. Streamlit UI Configuration
# ==========================================
st.set_page_config(page_title="AI LinkedIn Post Generator", page_icon="🚀", layout="centered")

st.title("🚀 AI LinkedIn Post Generator Agent")
st.markdown("Generate professional, engaging, and structured LinkedIn posts in seconds using AI!")

# ==========================================
# 3. User Input Form
# ==========================================
with st.form("post_generator_form"):
    st.markdown("### Enter Post Details")
    
    # Text input for the topic
    user_topic = st.text_input("Post Topic (e.g., AI in Healthcare, Remote Work Productivity):", placeholder="Type your topic here...")
    
    # Dropdown menu for language selection
    user_language = st.selectbox("Select Language:", ["English", "Bengali", "Spanish", "French", "German"])
    
    # Submit button
    submit_button = st.form_submit_button("Generate Post")

# ==========================================
# 4. Processing & Output Generation
# ==========================================
if submit_button:
    if not user_topic:
        st.warning("⚠️ Please enter a topic to generate the post.")
    elif not API_KEY:
        st.error("❌ API Key is missing. Please check your .env file.")
    else:
        with st.spinner("Generating your LinkedIn post... Please wait ⏳"):
            try:
                # Prompt Template
                template = """You are an expert AI social media manager specializing in crafting high-impact LinkedIn posts.

                Task:
                Write a professional, engaging, and structured LinkedIn post based on the given topic and language.

                Guidelines:
                1. Length: Exactly 2 to 4 well-structured paragraphs.
                2. Structure:
                   - Catchy opening hook line to grab attention.
                   - Core insights, practical takeaways, or bullet points.
                   - A concluding thought or question (Call to Action).
                   - 3 to 5 relevant hashtags at the very end.
                3. Language: Strictly generate the entire response in the requested language ({language}). Ensure the grammar and vocabulary are natural and accurate.

                Topic: {topic}
                Language: {language}

                LinkedIn Post:
                """
                
                prompt = PromptTemplate.from_template(template)
                
                # Initialize LLM with Groq configurations
                llm = ChatOpenAI(
                    model=MODEL_NAME,
                    openai_api_key=API_KEY,
                    openai_api_base=BASE_URL
                )
                
                # Create and invoke the chain
                chain = prompt | llm
                response = chain.invoke({
                    "topic": user_topic,
                    "language": user_language
                })
                
                # Display Results
                st.success("✅ Post generated successfully!")
                st.markdown("### 📝 Your Generated LinkedIn Post:")
                st.info(response.content.strip())
                
            except Exception as e:
                st.error(f"❌ An error occurred: {e}")