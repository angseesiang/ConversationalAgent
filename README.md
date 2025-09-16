# 🤖 Conversational Agent

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue)](#)
[![Flask](https://img.shields.io/badge/Flask-lightgrey)](#)
[![Transformers](https://img.shields.io/badge/HuggingFace-Transformers-green)](#)
[![PyTorch](https://img.shields.io/badge/PyTorch-red)](#)

This project implements a **conversational AI chatbot** powered by GPT-2, with support for basic text preprocessing, evaluation metrics, and a Flask API for interaction.  
Unit tests are provided to ensure functionality.

---

## 📖 Contents

- `chatbot.py` – Flask application serving GPT-2 chatbot responses  
- `data_preprocessor.py` – Utility for loading and cleaning text data  
- `evaluator.py` – Computes accuracy, precision, recall, and F1-score  
- `test_chatbot.py` – Unit tests for the chatbot API  
- `requirements.txt` – Project dependencies  
- `url.txt` – Repository reference  

---

## 🚀 How to Use

### 1) Clone this repository

```bash
git clone https://github.com/angseesiang/ConversationalAgent.git
cd ConversationalAgent
```

### 2) Create and activate a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate   # On Linux / macOS
venv\Scripts\activate      # On Windows
```

### 3) Install dependencies

```bash
pip install -r requirements.txt
```

### 4) Start the chatbot server

```bash
python chatbot.py
```

Visit [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser and chat with the bot.  
You can also send requests to the `/chat` endpoint using **JSON** or query parameters.

### 5) Run unit tests

```bash
python -m unittest test_chatbot.py
```

This will validate the `/chat` endpoint and ensure the chatbot responds correctly.

---

## 🛠️ Requirements

- Python 3.9+  
- Flask  
- Pandas  
- Scikit-learn  
- NLTK  
- PyTorch  
- Hugging Face Transformers  

All dependencies are listed in `requirements.txt`.

---

## 📌 Notes

- The chatbot uses GPT-2 (`gpt2`) for generating responses.  
- API supports both **POST JSON** (`{"message": "Hello"}`) and **GET** (`/chat?message=Hello`).  
- Preprocessing and evaluation modules can be extended for downstream tasks.  

---

## 📜 License

This project is for **educational purposes only**.
