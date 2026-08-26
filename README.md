# LangGraph AI Chatbot 🤖

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)
![LangGraph](https://img.shields.io/badge/LangGraph-Latest-green)
![LangChain](https://img.shields.io/badge/LangChain-Latest-success)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o--mini-orange?logo=openai)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20UI-red?logo=streamlit)
![License](https://img.shields.io/badge/License-MIT-yellow)

A modular AI chatbot built with **LangGraph**, **LangChain**, **OpenAI**, and **Streamlit**. The project is being developed incrementally, starting from a CLI chatbot and evolving into an AI assistant with streaming, conversation management, persistent memory, Retrieval-Augmented Generation (RAG), tool calling, and agentic workflows.

## 🚀 Current Version

**v1.6 – Resume Conversation**

## 📊 Project Status

**Status:** 🚧 Active Development  
**Completed milestone:** ✅ v1.6 – Resume Conversation  
**Next milestone:** 🔜 v1.7 – New Chat and Multiple Threads

### Current capabilities

- CLI chatbot
- Streamlit web interface
- Real-time streaming responses
- Multi-turn conversation
- Thread-based in-memory conversation state
- Resume existing conversations
- Conversation discovery from saved checkpoints
- LangGraph `MemorySaver` checkpointer

> [!NOTE]
> `MemorySaver` stores checkpoints in memory. Conversation data is lost when the application process restarts. Durable persistence will be introduced with the SQLite checkpointer in v1.8.

## ✨ Features

### ✅ Implemented

- CLI-based AI chatbot
- Streamlit chat interface
- LangGraph state management
- Multi-turn conversation
- Thread-based conversation memory
- `MemorySaver` checkpointer
- Resume existing conversations using `thread_id`
- Retrieve available conversation threads from checkpoints
- Real-time response streaming
- OpenAI GPT-4o Mini integration
- Modular project structure
- Environment variable configuration with `.env`

### 🚧 Upcoming

- Create and manage new chat threads
- SQLite-based persistent memory
- Retrieval-Augmented Generation (RAG)
- Advanced RAG pipeline
- Tool calling
- AI agent workflows
- Multi-agent collaboration

## 🔄 Request Flow

```mermaid
flowchart TD
    A[User] --> B[Select existing thread]
    B --> C[Streamlit UI or CLI]
    C --> D[LangGraph StateGraph]
    D --> E[Chat Node]
    E --> F[Load thread checkpoint]
    F --> G[OpenAI GPT-4o Mini]
    G --> H[Stream response chunks]
    H --> I[Save updated checkpoint]
    I --> C
```

## 📁 Project Structure

```text
src/
├── __init__.py
├── app.py          # Streamlit web interface
├── config.py       # Environment configuration
├── llm.py          # OpenAI model initialization
├── state.py        # Chat state definition
├── nodes.py        # Chat node logic
├── graph.py        # LangGraph workflow
└── main.py         # CLI application
```

## 🛠️ Tech Stack

| Category | Technology |
| --- | --- |
| Language | Python 3.12 |
| Orchestration | LangGraph |
| AI framework | LangChain |
| LLM | OpenAI GPT-4o Mini |
| Web UI | Streamlit |
| Configuration | python-dotenv |
| Package manager | uv |

## 📦 Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd <repository-name>
```

### 2. Install dependencies

Using `uv`:

```bash
uv sync
```

Or using `pip`:

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key
```

Never commit the `.env` file or expose your API key publicly.

## ▶️ Run the Project

### Streamlit Web UI

```bash
uv run streamlit run src/app.py
```

If the virtual environment is already active:

```bash
streamlit run src/app.py
```

### CLI Version

```bash
uv run python src/main.py
```

Or:

```bash
python src/main.py
```

## 🧠 Concepts Covered

- LangGraph `StateGraph`
- Chat state and message state
- `BaseMessage`, `HumanMessage`, and `AIMessage`
- `add_messages` reducer
- Nodes and edges
- OpenAI chat model integration
- `MemorySaver` checkpointer
- Runtime configuration with `thread_id`
- Checkpoint discovery with `checkpointer.list()`
- Conversation restoration with `graph.get_state()`
- Multi-turn conversation state
- Streaming with `stream_mode="messages"`
- Streamlit chat components
- Session state and dynamic UI updates

## 📌 Roadmap

### ✅ Completed

- [x] v1.0 – CLI Chatbot
- [x] v1.1 – Conversation History
- [x] v1.2 – MemorySaver Checkpointer
- [x] v1.3 – Streamlit UI
- [x] v1.4 – Streaming Responses
- [x] v1.5 – Streaming UI Stable MVP
- [x] v1.6 – Resume Conversation

### 🚀 Next Milestones

- [ ] v1.7 – New Chat and Multiple Threads
- [ ] v1.8 – SQLite Persistent Memory

### 🔥 Advanced Features

- [ ] v2.0 – Retrieval-Augmented Generation (RAG)
- [ ] v2.1 – Advanced RAG
- [ ] v2.2 – Tool Calling
- [ ] v3.0 – AI Agent
- [ ] v3.1 – Multi-Agent Collaboration

## 🗺️ Development Timeline

| Version | Feature | Status |
| --- | --- | --- |
| v1.0 | CLI Chatbot | ✅ Complete |
| v1.1 | Conversation History | ✅ Complete |
| v1.2 | MemorySaver Checkpointer | ✅ Complete |
| v1.3 | Streamlit UI | ✅ Complete |
| v1.4 | Streaming Responses | ✅ Complete |
| v1.5 | Streaming UI Stable MVP | ✅ Complete |
| v1.6 | Resume Conversation | ✅ Complete |
| v1.7 | New Chat and Multiple Threads | 🔜 Next |
| v1.8 | SQLite Persistent Memory | Planned |
| v2.0 | RAG | Planned |
| v2.1 | Advanced RAG | Planned |
| v2.2 | Tool Calling | Planned |
| v3.0 | AI Agent | Planned |
| v3.1 | Multi-Agent Collaboration | Planned |

## 🧪 Testing

The current version has been manually validated for:

- ✅ CLI interaction
- ✅ Streamlit web interface
- ✅ Multi-turn conversation
- ✅ Real-time streaming responses
- ✅ `MemorySaver` checkpointing
- ✅ Conversation thread discovery
- ✅ Resume existing conversations
- ✅ OpenAI authentication
- ✅ Environment variable configuration
- ✅ GitHub secret protection compliance

## 📸 Demo

### CLI Chatbot

> Demo coming soon.

### Streamlit Web UI

> Demo coming soon.

### Streaming Responses

> Demo coming soon.

## 🎯 Learning Goals

This repository demonstrates LangGraph through the incremental development of a practical AI chatbot. Each version introduces a focused concept while keeping the codebase modular and maintainable.

The final objective is to build an AI assistant capable of:

- Persistent conversation memory
- Retrieval-Augmented Generation
- Advanced retrieval pipelines
- Tool calling
- AI agent workflows
- Multi-agent collaboration

## 🤝 Contributing

Contributions, suggestions, and feedback are welcome. Feel free to open an issue or submit a pull request.

## 📄 License

This project is licensed under the **MIT License**.

## ⭐ Support

If you find this project useful, please consider giving it a ⭐ on GitHub. It helps others discover the project and supports its continued development.
