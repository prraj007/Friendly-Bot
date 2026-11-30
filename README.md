# 🤖 Friendly Bot – Your Friendly AI Companion

**Friendly Bot** is an AI-powered chatbot web application developed using Python Flask and Google's Gemini API. It provides an interactive conversational experience through a simple and user-friendly interface.

The project demonstrates the integration of Artificial Intelligence with full-stack web development.

## 🚀 Features

- AI-powered conversations using Google Gemini.
- Interactive chatbot interface.
- Real-time communication between frontend and backend.
- Conversation management.
- New Chat functionality.
- Chat history management (planned).
- Responsive user interface.
- Modular project architecture.

## 🛠️ Technologies Used

### Frontend
- HTML5
- CSS3
- JavaScript

### Backend
- Python
- Flask
- REST API

### Database
- SQLite
- SQLAlchemy (planned)

### Artificial Intelligence
- Google Gemini API
- Google Gen AI SDK

### Development Tools
- Visual Studio Code
- Git
- GitHub

## 📁 Project Structure

```text
FRIENDLY-BOT/
│
├── frontend/
│   ├── index.html
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── script.js
│   └── assets/
│
├── backend/
│   ├── app.py
│   ├── routes/
│   ├── services/
│   ├── config/
│   └── requirements.txt
│
├── database/
│   ├── db.py
│   ├── models.py
│   └── chat_history.db
│
├── .env
├── .gitignore
└── README.md
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd FRIENDLY-BOT
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows:

```bash
.venv\Scripts\activate
```

Linux / macOS:

```bash
source .venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r backend/requirements.txt
```

## 🔑 Environment Configuration

Create a `.env` file in the root directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key
FLASK_SECRET_KEY=your_secret_key
```

**Important:** Never upload your actual API key or `.env` file to GitHub.

## ▶️ Run the Application

Start the Flask backend:

```bash
python backend/app.py
```

Open the application in your browser using the local address configured in Flask.

Example:

```text
http://127.0.0.1:5000/
```

## 🧠 System Architecture

```text
       USER
         |
         v
      FRONTEND
    HTML / CSS / JS
         |
         v
      FLASK API
         |
    +----+-----+
    |          |
    v          v
  SQLITE    GEMINI API
 DATABASE       |
    |           |
    +-----+-----+
          |
          v
      AI RESPONSE
          |
          v
       FRONTEND
```

## 🔮 Future Enhancements

- Persistent chat history.
- Multiple conversation management.
- User authentication.
- AI personalities.
- Voice input and output.
- PDF document analysis.
- Image understanding.
- Dark and light themes.
- AI-powered study assistant.

## 👨‍💻 Developer

**B. Praveen Raj**

Project: Friendly Bot  
Domain: Artificial Intelligence & Full-Stack Development

---

*Built with Python, Flask, JavaScript and Google Gemini.*
