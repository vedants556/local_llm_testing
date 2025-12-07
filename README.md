# 🚀 FastAPI Chat Interface with Ollama (Local LLM)

A lightweight, modern ChatGPT-style interface powered by **FastAPI**, **Ollama**, and a clean HTML/CSS/JS frontend.
This project provides:

✔ A real-time chat UI
✔ A backend endpoint that communicates with an Ollama LLM
✔ Persistent session-based chat history
✔ Reset functionality
✔ Fully static frontend served directly from FastAPI

---

## 📌 Features

### 🔧 Backend (FastAPI)

- REST API for sending user messages.
- Maintains full conversation history in memory.
- Communicates with the **Ollama local API** (`/api/chat`).
- Endpoint to reset chat history.
- Serves the frontend through FastAPI’s static files system.
- CORS enabled for full browser compatibility.

### 🧠 Model

- Default model: **gemma3:270m** (customizable).
- Powered by **Ollama**, so everything runs locally and privately.

### 💬 Frontend

- Clean ChatGPT-like interface.
- Auto-expanding textarea.
- Markdown rendering using **marked.js**.
- Avatars for user & assistant.
- Smooth scrolling chat window.
- Reset chat button.
- Fully responsive and mobile-friendly.

---

## 📂 Project Structure

```
project/
├── main.py                # FastAPI server & API routes
├── frontend/              # Static frontend files
│   └── index.html
└── README.md
```

---

## ⚙️ Requirements

### Backend

- Python 3.9+
- FastAPI
- Uvicorn
- Requests
- Ollama installed locally

Install Python dependencies:

```bash
pip install fastapi uvicorn requests
```

### Ollama

Install Ollama (Mac, Linux, or Windows):
👉 [https://ollama.com/download](https://ollama.com/download)

Then pull the model you want:

```bash
ollama pull gemma3:270m
```

---

## ▶️ Running the Project

### 1️⃣ Start Ollama

Ollama runs automatically on install, but to start manually:

```bash
ollama serve
```

### 2️⃣ Start the FastAPI server

```bash
uvicorn main:app --reload --port 8000
```

### 3️⃣ Open the Chat UI

Visit:

```
http://localhost:8000
```

You now have a fully functioning ChatGPT-like UI connected to your local LLM.

---

## 🧠 API Endpoints

### **POST** `/api/chat`

Send a user message and receive the model response.

**Request Body**

```json
{
  "message": "Hello!"
}
```

**Response**

```json
{
  "response": "Hello! How can I help you today?"
}
```

---

### **POST** `/api/reset`

Clears all conversation history.

**Response**

```json
{
  "status": "reset"
}
```

---

## 🛠 Configuration

Modify the model or Ollama API endpoint in `main.py`:

```python
OLLAMA_API = "http://localhost:11434/api/chat"
MODEL = "gemma3:270m"
```

You can switch models easily:

```python
MODEL = "llama3.2:1b"
MODEL = "mistral:7b"
MODEL = "phi3:mini"
```

---

## 🌐 Frontend Notes

- Markdown rendering handled by `marked.js`.
- Includes code block styling, avatars, message bubbles, scroll management.
- JavaScript handles:

  - Sending messages to backend
  - Rendering assistant responses
  - Auto-resizing textarea
  - Reset button logic

All frontend files live inside `/frontend` and are served automatically.

---

## 🧩 Customization Tips

### Modify UI theme

Edit CSS variables at the top of `index.html`:

```css
:root {
  --bg-primary: #343541;
  --bg-secondary: #40414f;
  --text-primary: #fff;
}
```

### Add message streaming (optional)

Switch `stream: false` to `stream: true` in `main.py` and create a streaming parser in JS.

### Persistent history

Replace in-memory storage with:

- Redis
- PostgreSQL
- Local JSON file

---

## 🛡 Security Considerations

This project is intended for **local development**, but if deployed:

- Add authentication (API keys, JWT, etc.).
- Restrict CORS origins.
- Never expose Ollama publicly without protection.
- Use HTTPS.

---

## 🤝 Contributing

PRs and enhancements are welcome!
Feel free to add new UI features, model options, or backend improvements.

---

## 📄 License

MIT License.

---
