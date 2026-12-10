# 🤖 ORION – AI-Powered Voice Assistant

ORION is an AI-powered voice assistant developed using Python and Google's Gemini AI. It allows users to interact with an AI assistant through text or voice and receive intelligent responses with audio output.

## 🌟 Project Overview

ORION combines Artificial Intelligence, Speech Recognition, and Text-to-Speech technology to create an interactive assistant.

Users can ask questions by typing or recording their voice. ORION processes the input using Gemini AI and generates a response that can also be played as audio.

## ✨ Features

- AI-powered responses using Google Gemini.
- Voice input through the browser.
- Text-based interaction.
- Speech-to-text conversion.
- Text-to-speech audio responses.
- Interactive web interface.
- Secure API key configuration.

## 🛠️ Technologies Used

- Python
- Google Gemini API
- Streamlit
- SpeechRecognition
- gTTS
- PyAudio
- pyttsx3
- Python-dotenv

## ⚙️ Project Workflow

1. User enters a question or records their voice.
2. Speech Recognition converts voice into text.
3. The question is sent to Gemini AI.
4. Gemini generates an intelligent response.
5. ORION displays the answer.
6. Text-to-Speech converts the answer into audio.

## 📂 Project Structure

```text
ORION-AI-VOICE-ASSISTANT/
│
├── app.py
├── assistant.py
├── ai_engine.py
├── voice_input.py
├── voice_output.py
├── config.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## 🚀 Run the Project Locally

### 1. Clone the repository

```bash
git clone https://github.com/sandesh0898/ORION-AI-VOICE-ASSISTANT.git
```

### 2. Open the project folder

```bash
cd ORION-AI-VOICE-ASSISTANT
```

### 3. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure your Gemini API key

Create a `.env` file in the project folder:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Never upload your actual API key to GitHub.

### 6. Run the web application

```bash
streamlit run app.py
```

## 🌐 Live Application

Try ORION through the deployed Streamlit application:

**Live Demo:** Add your Streamlit app URL here.

## 🎯 Project Objective

The objective of ORION is to explore the practical implementation of Artificial Intelligence, voice interaction, API integration, and Python-based application development.

## 👨‍💻 Developer

**Sandesh Bhandari**

GitHub: https://github.com/sandesh0898

---

