🤖 Local AI Assistant

AI-Powered Chatbot & CRUD Application

A personal AI assistant built using Python, FastAPI, Ollama, and SQLite. This project combines a locally running AI chatbot with a Notes Management System supporting Create, Read, Update, and Delete (CRUD) operations.

The application provides an API backend, a chatbot interface, and database integration.

---

✨ Features

🤖 AI Chatbot

- Ask questions and receive AI-generated responses.
- Uses Ollama for local AI inference.
- Configured with the "qwen2.5:0.5b" model.
- Stores question-and-answer history in SQLite.

📝 Notes Management (CRUD)

- Create: Add new notes.
- Read: Retrieve all notes or a particular note.
- Update: Modify existing notes.
- Delete: Remove notes from the database.

⚙️ API Features

- REST API built using FastAPI.
- Interactive API documentation with Swagger UI.
- SQLite database integration.
- SQLAlchemy ORM for database operations.
- Error handling for AI service requests.

---

🛠️ Technologies Used

Technology| Purpose

Python| Backend programming

FastAPI| REST API development

Ollama| Local AI inference

Qwen 2.5 (0.5B)| Language model

SQLite| Database

SQLAlchemy| Database ORM

HTML, CSS, JavaScript| Chat interface

Uvicorn| ASGI server

---

📸 Project Screenshots

1. AI Chatbot Interface

The chatbot allows users to ask questions and receive responses from the locally running AI model.

"AI Chatbot Screenshot" (screenshots/chatbot.png)

2. CRUD Operations

The Notes Management API supports creating, reading, updating, and deleting notes.

"CRUD Operations Screenshot" (screenshots/crud.png)

---

📂 Project Structure

local-ai-assistant/
│

├── static/
   └── index.html

├── main.py

├── database.py

├── models.py

├── schemas.py

├── requirements.txt

├── .gitignore


├── README.md
│
└── screenshots/
    ├── chatbot.png
    └── crud.png

---

🚀 Installation & Setup

1. Clone the repository

git clone https://github.com/ashutoshparwat30-prog/local-ai-assistant.git

2. Enter the project directory

cd local-ai-assistant

3. Create a virtual environment

python3 -m venv venv

4. Activate the environment

source venv/bin/activate

5. Install dependencies

pip install -r requirements.txt

6. Install and start Ollama

Install Ollama for your operating system, then download the configured model:

ollama pull qwen2.5:0.5b

Start the Ollama service:

ollama serve

Keep the Ollama service running.

7. Start FastAPI

Open another terminal in the project directory, activate the virtual environment, and run:

uvicorn main:app --reload

---

🌐 Access the Application

Interface| URL

API Home| http://127.0.0.1:8000/

Chatbot| http://127.0.0.1:8000/chat

Swagger API Docs| http://127.0.0.1:8000/docs

---

🔗 API Endpoints

Method| Endpoint| Description

GET| "/"| Check API status

POST| "/notes/"| Create a note

GET| "/notes/"| Get all notes

GET| "/notes/{note_id}"| Get a specific note

PUT| "/notes/{note_id}"| Update a note

DELETE| "/notes/{note_id}"| Delete a note

POST| "/ai/ask"| Ask the AI chatbot

GET| "/history/"| Retrieve AI chat history

GET| "/chat"| Open chatbot interface

---

## Project Screenshots

### AI Chatbot
![AI Chatbot](screenshots/chatbot.png)

### CRUD API
![CRUD API](screenshots/crud.png)

### AI Ask Endpoint
![AI Ask](screenshots/post_ai_ask.png)


🔮 Future Improvements

- User authentication and authorization.

- Better chatbot conversation management.

- Improved responsive user interface.

- Support for multiple local AI models.

- Chat history management.

- Cloud deployment and remote access.

---

👨‍💻 Author

Ashutosh Kumar Parwat

AI & Machine Learning Engineering Student

GitHub: "@ashutoshparwat30-prog" (https://github.com/ashutoshparwat30-prog)

Project Repository: "Local AI Assistant" (https://github.com/ashutoshparwat30-prog/local-ai-assistant)

---

⭐ Support

If you find this project interesting, consider giving the repository a star!

Built with Python, AI, and continuous learning.
