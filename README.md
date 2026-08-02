# 🚀 AI Text Transformer Microservice

Transform one piece of text into platform-optimized content for multiple social media platforms using **FastAPI**, **LangChain**, and **Google Gemini**.

Instead of rewriting your content six different times, this microservice generates optimized versions for:

* 📷 Instagram
* 💼 LinkedIn
* 📘 Facebook
* 👽 Reddit
* 🐦 X (Twitter)
* 🧵 Threads

Simply enter your text, click **Transform**, and choose the version you like best.

---

# ✨ Features

* Generate content for **6 platforms simultaneously**
* Platform-aware character and word-limit rules
* Separate Reddit title/body output with copy controls
* FastAPI backend with LangChain and Gemini integration
* Responsive HTML/CSS/JavaScript frontend
* Skeleton loading states and copy-to-clipboard UX
* REST API and lightweight service architecture
* Docker support
* Beginner-friendly codebase
* 100% Open Source

---

# 🖥️ Demo

```
Original Text
        │
        ▼
AI Text Transformer
        │
        ├── Instagram
        ├── LinkedIn
        ├── Facebook
        ├── Reddit
        ├── X
        └── Threads
```

---

# 📂 Project Structure

```
text-transformer/

app/
├── api/
├── core/
├── schemas/
├── services/
├── static/
├── templates/
├── utils/
└── main.py

tests/

.env.example
requirements.txt
Dockerfile
README.md
```

---

# ⚙️ Tech Stack

* FastAPI
* Python 3.13+
* LangChain
* LangChain Google GenAI
* Google Gemini API
* HTML
* CSS
* JavaScript
* Uvicorn

---

# 🚀 Getting Started

## 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/text-transformer.git

cd text-transformer
```

---

## 2. Create Virtual Environment

Windows

```bash
py -m venv .venv
```

Linux / macOS

```bash
python3 -m venv .venv
```

Activate it.

Windows

```bash
.venv\Scripts\activate
```

Linux/macOS

```bash
source .venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure Environment Variables

Create a `.env` file in the project root.

```
GEMINI_API_KEY=your_api_key_here
```

> **Never commit your real API key to GitHub.** The backend reads it from the environment so it isn't exposed to website visitors.

---

## 5. Start the Server

```bash
uvicorn app.main:app --reload
```

Visit

```
http://127.0.0.1:8000
```

---

# 🌐 API

## POST /transform

### Request

```json
{
  "message": "Artificial Intelligence is changing software development.",
  "key": "your_gemini_api_key"
}
```

### Response

```json
{
  "instagram": "...",
  "linkedin": "...",
  "facebook": "...",
  "reddit": "...",
  "reddit_title": "...",
  "x": "...",
  "threads": "..."
}
```

---

# 💡 Why This Project?

Writing for every social media platform is repetitive.

Each platform has its own style:

* Instagram prefers engaging captions.
* LinkedIn values professionalism.
* Reddit rewards authentic discussion.
* X favors concise, impactful posts.
* Threads encourages conversational content.
* Facebook supports broader community engagement.

This project automates those adaptations while keeping your original message intact.

---

# 🤝 Contributing

Contributions are welcome.

You can help by:

* Improving prompts
* Fixing bugs
* Improving the UI
* Optimizing performance
* Adding tests
* Improving documentation
* Suggesting new features

Before opening a large pull request, please create an issue so we can discuss the idea.

---

# 📌 Roadmap

* [x] Copy button
* [x] Character counter
* [x] Platform-specific limits
* [x] Skeleton loading state
* [ ] Dark mode
* [ ] Multiple writing tones
* [ ] Hashtag generation
* [ ] SEO caption generation
* [ ] Export to Markdown
* [ ] Prompt templates
* [ ] Docker Compose
* [ ] CI/CD with GitHub Actions

---

# 🔒 Security

This application keeps the Gemini API key on the backend. The frontend never communicates directly with Gemini, preventing accidental exposure of your credentials.

If you discover a security issue, please open a private issue or contact the maintainers before publicly disclosing it.

---

# 📜 License

This project is licensed under the MIT License.

You are free to:

* Use it
* Modify it
* Learn from it
* Share it
* Build commercial projects with it

Please retain the original license notice.

---

# ⭐ Support the Project

If this repository helped you learn FastAPI, AI integrations, or backend architecture:

⭐ Star the repository

🍴 Fork it

🛠️ Build something amazing with it

Every contribution—whether code, documentation, or feedback—helps make this project better for everyone.
