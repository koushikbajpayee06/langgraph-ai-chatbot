# LangGraph AI Chatbot 🤖

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)
![LangGraph](https://img.shields.io/badge/LangGraph-Latest-green)
![LangChain](https://img.shields.io/badge/LangChain-Latest-success)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o-orange?logo=openai)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20UI-red?logo=streamlit)
![License](https://img.shields.io/badge/License-MIT-yellow)

A production-ready AI chatbot built with **LangGraph**. This project is being developed incrementally, starting from a simple CLI chatbot and evolving into a production-ready AI assistant with memory, streaming, persistence, Retrieval-Augmented Generation (RAG), and AI agent capabilities.

---

# 🚀 Version

**Current Version:** **v1.5 – Streaming UI (Stable MVP)**

---

# 📊 Project Status

**Status:** 🚧 Active Development

**Completed Milestone:** ✅ v1.5 – Stable MVP

**Current Capabilities**

* CLI Chatbot
* Streamlit Web UI
* Streaming Responses
* Multi-turn Conversation
* MemorySaver Checkpointer

**Next Milestone**

* SQLite Persistence

---

# ✨ Features

## ✅ Implemented

* CLI-based AI Chatbot
* Streamlit Web UI
* LangGraph State Management
* Multi-turn Conversation
* MemorySaver Checkpointer
* Thread-based Conversation Memory
* Streaming AI Responses
* OpenAI GPT-4o Mini Integration
* Modular Project Structure
* Environment Variable Configuration (`.env`)

## 🚧 Upcoming

* Resume Conversation
* New Chat
* SQLite Checkpointer
* Retrieval-Augmented Generation (RAG)
* Advanced RAG
* Tool Calling
* AI Agent
* Multi-Agent Workflows

---

# 🔄 Request Flow

```text
                +----------------------+
                |        User          |
                +----------------------+
                           |
                           v
                +----------------------+
                |  Streamlit UI / CLI  |
                +----------------------+
                           |
                           v
                +----------------------+
                | LangGraph StateGraph |
                +----------------------+
                           |
                           v
                +----------------------+
                |      Chat Node       |
                +----------------------+
                           |
                           v
                +----------------------+
                |     MemorySaver      |
                | (Load Conversation)  |
                +----------------------+
                           |
                           v
                +----------------------+
                |  OpenAI GPT-4o Mini  |
                +----------------------+
                           |
                           v
                +----------------------+
                |  Streaming Response  |
                +----------------------+
                           |
                           v
                +----------------------+
                |     MemorySaver      |
                | (Save Conversation)  |
                +----------------------+
                           |
                           v
                +----------------------+
                |        User          |
                +----------------------+
```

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

| Category        | Technology         |
| --------------- | ------------------ |
| Language        | Python             |
| Framework       | LangGraph          |
| AI Framework    | LangChain          |
| LLM             | OpenAI GPT-4o Mini |
| UI              | Streamlit          |
| Configuration   | python-dotenv      |
| Package Manager | uv                 |

---

# 📦 Installation

Clone the repository

```bash
git clone <repository-url>
cd <repository-name>
```

Install dependencies

```bash
uv sync
```

or

```bash
pip install -r requirements.txt
```

Create a `.env` file

```env
OPENAI_API_KEY=your_openai_api_key
```

---

# ▶️ Run the Project

## CLI Version

```bash
uv run python src/main.py
```

or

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
* Streaming Responses
* Streamlit Integration

---

# 📌 Roadmap

## ✅ Completed

* [x] v1.0 CLI Chatbot
* [x] v1.1 Conversation History
* [x] v1.2 MemorySaver Checkpointer
* [x] v1.3 Streamlit UI
* [x] v1.4 Streaming Responses
* [x] v1.5 Stable MVP

## 🚀 Next Milestones

* [ ] v1.6 Resume Conversation
* [ ] v1.7 New Chat
* [ ] v1.8 SQLite Persistence

## 🔥 Advanced Features

* [ ] v2.0 SQLite Checkpointer
* [ ] v2.1 Retrieval-Augmented Generation (RAG)
* [ ] v2.2 Advanced RAG
* [ ] v2.3 Tool Calling
* [ ] v3.0 AI Agent
* [ ] v3.1 Multi-Agent Collaboration

---

# 🗺️ Development Timeline

| Version | Feature              |
| ------- | -------------------- |
| ✅ v1.0  | CLI Chatbot          |
| ✅ v1.1  | Conversation History |
| ✅ v1.2  | MemorySaver          |
| ✅ v1.3  | Streamlit UI         |
| ✅ v1.4  | Streaming Responses  |
| ✅ v1.5  | Stable MVP           |
| 🔜 v1.6 | Resume Conversation  |
| 🔜 v1.7 | New Chat             |
| 🔜 v1.8 | SQLite Persistence   |
| 🔜 v2.0 | RAG                  |
| 🔜 v2.1 | Advanced RAG         |
| 🔜 v2.2 | Tool Calling         |
| 🔜 v3.0 | AI Agent             |

---

# 🧪 Testing

The application has been manually validated for:

* ✅ CLI Chatbot
* ✅ Streamlit Web UI
* ✅ Multi-turn Conversation
* ✅ Streaming Responses
* ✅ MemorySaver Checkpointer
* ✅ OpenAI Authentication
* ✅ Environment Variable Configuration
* ✅ GitHub Secret Protection Compliance

---

# 📸 Demo

## CLI Chatbot

> Coming Soon

## Streamlit Web UI

> Coming Soon

## Streaming Responses

> Coming Soon

---

# 🎯 Learning Goals

This repository is designed to learn **LangGraph** through hands-on development of a real-world AI chatbot.

Instead of building everything at once, each version introduces one new concept while keeping the codebase modular, maintainable, and production-ready.

The final objective is to build an AI assistant capable of:

* Persistent Memory
* Retrieval-Augmented Generation (RAG)
* Advanced RAG Pipelines
* Tool Calling
* Multi-Agent Collaboration
* AI Agent Workflows

---

# 🚀 Future Improvements

* SQLite Persistent Memory
* Vector Database Integration
* Semantic Search
* Retrieval-Augmented Generation (RAG)
* Advanced RAG
* Tool Calling
* AI Agent
* Multi-Agent Systems
* Conversation Analytics
* Cloud Deployment

---

# 🤝 Contributing

Contributions, suggestions, and feedback are welcome.

Feel free to open an issue or submit a pull request.

---

# 📄 License

This project is licensed under the **MIT License**.

---

# ⭐ Support

If you found this project useful, please consider giving it a ⭐ on GitHub.

It helps others discover the project and motivates future development.
