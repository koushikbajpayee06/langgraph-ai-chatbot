# LangGraph AI Chatbot 🤖

A production-ready AI chatbot built with **LangGraph**. This project is being developed incrementally, starting from a simple CLI chatbot and gradually evolving into a production-ready AI assistant with memory, streaming, persistence, Retrieval-Augmented Generation (RAG), and AI agent capabilities.

---

# 🚀 Version

**Current Version:** **v1.5 – Resume Conversation**

---

# ✨ Features

## ✅ Implemented

* CLI-based AI Chatbot
* Streamlit Web UI
* LangGraph State Management
* Multi-turn Conversation
* MemorySaver Checkpointer
* Thread-based Conversation Memory
* Resume Conversation
* Streaming AI Responses
* OpenAI GPT-4o Mini Integration
* Environment Variable Configuration (`.env`)
* Modular Project Structure

## 🚧 Upcoming

* SQLite Persistence
* New Chat
* Conversation Sidebar
* Retrieval-Augmented Generation (RAG)
* Advanced RAG
* Tool Calling
* AI Agent
* Multi-Agent Workflows

---

# 📁 Project Structure

```text
src/
├── __init__.py
├── app.py          # Streamlit Web UI
├── config.py       # Environment Configuration
├── llm.py          # OpenAI Model Initialization
├── state.py        # Chat State Definition
├── nodes.py        # Chat Node Logic
├── graph.py        # LangGraph Workflow
└── main.py         # CLI Application
```

---

# 🛠️ Tech Stack

* Python
* LangGraph
* LangChain
* OpenAI GPT-4o Mini
* Streamlit
* python-dotenv
* uv

---

# 📦 Installation

Clone the repository:

```bash
git clone <repository-url>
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

## CLI Chatbot

```bash
python src/main.py
```

## Streamlit Web UI

```bash
streamlit run src/app.py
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
* LangGraph Workflow
* OpenAI Chat Model
* MemorySaver Checkpointer
* Thread-based Conversation Memory
* Runtime Configuration (`thread_id`)
* Streamlit Integration
* Streaming Responses
* Resume Conversation

---

# 📌 Roadmap

## ✅ Completed

* [x] v1.0 CLI Chatbot
* [x] v1.1 Conversation History
* [x] v1.2 MemorySaver Checkpointer
* [x] v1.3 Streamlit Web UI
* [x] v1.4 Streaming Responses
* [x] v1.5 Resume Conversation

## 🚀 Next Milestones

* [ ] v1.6 SQLite Persistence
* [ ] v1.7 New Chat
* [ ] v1.8 Conversation Sidebar

## 🔥 Advanced Features

* [ ] v2.0 Retrieval-Augmented Generation (RAG)
* [ ] v2.1 Advanced RAG
* [ ] v2.2 Tool Calling
* [ ] v3.0 AI Agent
* [ ] v3.1 Multi-Agent Collaboration

---

# 📸 Demo

Demo videos, GIFs, and screenshots will be added as the project evolves.

---

# 🎯 Learning Goal

The goal of this repository is to learn **LangGraph** by building a real-world AI chatbot from scratch.

Instead of building everything at once, each version introduces one new concept while keeping the codebase clean, modular, and production-ready.

This repository documents the complete learning journey—from a simple CLI chatbot to a production-ready AI assistant powered by LangGraph.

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
