
# 🦊 FoxiBot

### Your AI-powered conversational assistant.

Built during my internship at **Foximize Technologies**.

<p align="center">
  <a href="https://foxibot.vercel.app" target="_blank">
  <img src="screenshots/foxibot-preview.png" alt="FoxiBot Preview" width="100%">
</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white">
  <img src="https://img.shields.io/badge/Groq_AI-F55036?style=for-the-badge&logo=groq&logoColor=white">
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black">
  <img src="https://img.shields.io/badge/Vercel-000000?style=for-the-badge&logo=vercel&logoColor=white">
</p>

---

## ✨ About the Project

**FoxiBot** is an AI-powered chatbot developed during my internship at **Foximize Technologies**.

Designed to make customer interactions smarter and faster, FoxiBot helps users explore company services, get answers to their queries, and connect with the business through an interactive conversational experience.

The project combines Django's backend capabilities with Groq's fast AI inference and a custom-designed, notebook-inspired interface.

## 🚀 Features

- 🤖 **AI Conversations** — Intelligent responses powered by Groq.
- ⚡ **Fast Responses** — Fast AI inference.
- 💬 **Streaming Chat** — Responses delivered progressively.
- 🧠 **Conversation Context** — Maintains recent conversation history.
- 📋 **Lead Collection** — Extracts and stores customer details.
- 🎨 **Custom UI** — Minimal, notebook-inspired design.
- 📱 **Responsive Layout** — Works across desktop and mobile.
- 🔐 **Environment Security** — API keys managed through environment variables.

## 🛠️ Tech Stack

| Technology | Usage |
|:---|:---|
| 🐍 Python | Core programming |
| 🌐 Django | Backend framework |
| ⚡ Groq API | AI inference |
| 🎨 HTML & CSS | Frontend design |
| ⚙️ JavaScript | Chat interactions |
| 🗄️ SQLite / PostgreSQL | Database |
| ▲ Vercel | Deployment |

## 📸 Screenshots

### 🏠 Chat Interface

![FoxiBot Homepage](screenshots/chat-preview.png)


## ⚙️ Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/aadithyancodes/Foxibot.git
cd Foxibot
```


### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**🐧 Linux / macOS**

```bash
source venv/bin/activate
```

**🪟 Windows (Command Prompt)**

```cmd
venv\Scripts\activate.bat
```

**🪟 Windows (PowerShell)**

```powershell
.\venv\Scripts\Activate.ps1
```

> 💡 If PowerShell blocks script execution, run:
>
> ```powershell
> Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
> ```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
SECRET_KEY=your_secret_key
DEBUG=True
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b
```

### 5. Apply migrations

```bash
python manage.py migrate
```

### 6. Run the development server

```bash
python manage.py runserver
```

Open your browser at:

`http://127.0.0.1:8000/`

## 🔮 What's Next?

- [ ] ✨ Rich Markdown response rendering.
- [ ] 💭 Animated typing indicators.
- [ ] 🗂️ Chat history management.
- [ ] 📋 Improved lead management dashboard.
- [ ] 💡 Suggested questions and prompts.

## 👨‍💻 Developer

**Aadithyan**

🎓 Internship Project — **Foximize Technologies**


🌐 [Foximize Technologies](https://www.foximize.com)

---

<p align="center">
  Made with ❤️, Python and a little AI magic.
  <br><br>
  <b>© 2026 Aadithyan</b>
</p>
