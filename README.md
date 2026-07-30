# LangGraph AI Chatbot 🤖

A production-ready AI chatbot built with **LangGraph**. This project is being developed incrementally, starting from a simple CLI chatbot and gradually evolving into a production-ready AI assistant with memory, streaming, RAG, and AI agent capabilities.

---

# 🚀 Version

**Current Version:** **v1.2 – MemorySaver**

---

# ✨ Features

### ✅ Implemented

* CLI-based AI Chatbot
* LangGraph State Management
* Multi-turn Conversation
* MemorySaver Checkpointer
* Thread-based Conversation Memory
* OpenAI Chat Model Integration
* Modular Project Structure

### 🚧 Upcoming

* Persistence
* Streamlit UI
* Streaming Responses
* Resume Conversation
* New Chat
* SQLite Checkpointer
* Retrieval-Augmented Generation (RAG)
* Advanced RAG
* AI Agent

---

# 📁 Project Structure

```text
src/
├── __init__.py
├── config.py      # Environment configuration
├── llm.py         # OpenAI model initialization
├── state.py       # Chat state definition
├── nodes.py       # Chat node logic
├── graph.py       # LangGraph workflow
└── main.py        # CLI application
```

---

# 🛠️ Tech Stack

* Python
* LangGraph
* LangChain
* OpenAI
* python-dotenv
* uv

---

# 📦 Installation

Clone the repository:

```bash
git clone <your-repository-url>
cd <repository-name>
```

Install dependencies:

```bash
uv sync
```

or

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
OPENAI_API_KEY=your_openai_api_key
```

---

# ▶️ Run the Project

```bash
uv run python src/main.py
```

or

```bash
python src/main.py
```

---

# 🧠 Concepts Covered

This project currently demonstrates:

* LangGraph StateGraph
* ChatState
* BaseMessage
* HumanMessage
* AIMessage
* `add_messages` Reducer
* OpenAI Chat Model
* MemorySaver Checkpointer
* Thread-based Conversation Memory
* Runtime Configuration (`thread_id`)

---

# 📌 Roadmap

## ✅ Completed

* [x] v1.0 CLI Chatbot
* [x] v1.1 Conversation History
* [x] v1.2 MemorySaver Checkpointer

## 🚀 Next Milestones

* [ ] v1.3 Persistence
* [ ] v1.4 Streamlit UI
* [ ] v1.5 Streaming Responses
* [ ] v1.6 Resume Conversation
* [ ] v1.7 New Chat

## 🔥 Advanced Features

* [ ] v2.0 SQLite Checkpointer
* [ ] v2.1 Retrieval-Augmented Generation (RAG)
* [ ] v2.2 Advanced RAG
* [ ] v3.0 AI Agent

---

# 📸 Demo

> Demo GIFs and screenshots will be added as the project evolves.

---

# 🎯 Learning Goal

The goal of this repository is to learn **LangGraph** by building a real-world AI chatbot from scratch.

Instead of building everything at once, every version introduces one new concept while keeping the codebase clean, modular, and production-ready.

This repository is intended to document the complete learning journey—from a simple CLI chatbot to an AI Agent powered by LangGraph.

---

# 🤝 Contributing

Contributions, suggestions, and feedback are welcome.

Feel free to open an issue or submit a pull request if you'd like to improve the project.

---

# 📄 License

This project is licensed under the **MIT License**.

---

# ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.

It motivates future development and helps others discover the project.
