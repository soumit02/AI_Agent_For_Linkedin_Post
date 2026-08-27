# 🚀 AI LinkedIn Post Generator Agent

![UI Demo](image/1.png)

Welcome to the **AI LinkedIn Post Generator Agent**! This is a powerful, AI-driven web application built with Streamlit and LangChain that helps professionals create highly engaging, well-structured, and impactful LinkedIn posts in seconds. 

Whether you need to share industry insights, technical achievements, or career updates, this agent crafts the perfect post tailored to your topic and preferred language.

---


## ✨ Key Features

* **🧠 Advanced AI Engine:** Powered by LangChain and the `openai/gpt-oss-120b` model to ensure high-quality, context-aware content generation.
* **🌍 Multilingual Support:** Generate posts in English, Bengali, Spanish, French, German, and more.
* **🎯 Perfect Structure:** Automatically formats the output with catchy hook lines, bulleted core insights, a strong call-to-action (CTA), and relevant hashtags.
* **⚡ Interactive UI:** A clean, user-friendly, and responsive web interface built with Streamlit.

---

## 📸 Project Demo

Here is a glimpse of the generated output. The AI perfectly understands the context and formatting requirements!

### Output Result
![Generated Post Demo](image/2.png)

---

## 🛠️ Tech Stack

* **Language:** Python
* **Frontend:** Streamlit
* **AI Framework:** LangChain (`langchain-openai`, `langchain-core`)
* **LLM Model:** `openai/gpt-oss-120b` (via API)
* **Environment Management:** `python-dotenv`

---

## 🚀 Getting Started

Follow these steps to run the project on your local machine.

### 1. Clone the Repository
```bash
git clone https://github.com/soumit02/AI_Agent_For_Linkedin_Post.git
cd LinkedIn-AI-Agent
```

### 2. Install Dependencies
Make sure you have Python installed on your system. Then, install the required packages by running the following command in your terminal:
```bash
pip install -r requirements.txt
```

### 3. Set Up Environment Variables
Create a .env file in the root directory of your project and add your API credentials exactly like this:
```bash
API_KEY=your_actual_api_key_here
BASE_URL=your_api_base_url_here
MODEL_NAME=openai/gpt-oss-120b
```
(Note: Ensure your .env file is added to your .gitignore so your API key remains secure and is not uploaded to GitHub.)

### 4. Run the Application
Launch the Streamlit web application by executing:
```bash
streamlit run app.py
```

---

## 💡 How to Use
* Open the provided local URL in your browser (usually http://localhost:8501).

* Enter your desired Post Topic (e.g., "AI in Robotics", "Remote Work Productivity").

* Select your preferred Language from the dropdown menu.

* Click the Generate Post button.

* Copy the generated content and share it directly on your LinkedIn profile!


