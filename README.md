<div align="center">

# 🚀 RAGForge

### Production-Ready AI Backend Framework built with FastAPI, LiteLLM and LangChain

RAGForge is a modular AI backend framework that helps developers build production-ready AI applications with built-in Retrieval-Augmented Generation (RAG), intelligent caching, rate limiting, automatic LLM fallbacks, and administrative APIs.

---

![Python](https://img.shields.io/badge/Python-3.11-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Framework-green)
![LiteLLM](https://img.shields.io/badge/LiteLLM-Multi--LLM-orange)
![LangChain](https://img.shields.io/badge/LangChain-RAG-blueviolet)
![FAISS](https://img.shields.io/badge/FAISS-VectorDB-red)
![License](https://img.shields.io/badge/License-MIT-success)

</div>

---

# 📖 Overview

RAGForge is an extensible AI backend framework designed for developers who want to build scalable AI applications without repeatedly implementing common backend infrastructure.

Instead of writing the same boilerplate code for every chatbot, RAGForge provides a reusable architecture with built-in support for:

- Retrieval-Augmented Generation (RAG)
- Multiple LLM providers
- Automatic provider fallbacks
- Persistent response caching
- User rate limiting
- Modular AI engine architecture
- Administrative APIs
- Production-ready FastAPI backend

The framework separates AI inference, retrieval, caching, user management, and administration into independent modules, making it easy to extend and maintain.

---

# ✨ Features

## 🤖 AI

- Retrieval-Augmented Generation (RAG)
- LangChain integration
- FAISS Vector Store
- HuggingFace Embeddings
- Configurable prompts
- Modular RAG Engine

---

## 🌐 LLM Gateway

- LiteLLM integration
- Multi-provider support
- Groq
- OpenAI
- Gemini
- Ollama
- Automatic provider fallbacks

---

## ⚡ Performance

- Persistent DiskCache response caching
- Cache hit detection
- Cache miss detection
- Fast repeated responses
- Reduced API costs

---

## 🔒 Security

- Per-user rate limiting
- IP-based user identification
- Daily request limits
- Protected admin endpoints
- Configurable admin key

---

## 📊 Administration

- Active users
- User statistics
- Reset individual users
- Reset all users
- Cache management
- Usage analytics

---

## ⚙️ Production Ready

- Docker support
- Hugging Face Spaces deployment
- Configurable settings
- Modular architecture
- Easy extension
- Clean project structure

---

# 🎯 Why RAGForge?

Many AI projects start with a simple chatbot.

As the project grows, developers often add caching, rate limiting, retrieval, multiple LLM providers, logging, and administrative features directly into the application.

Over time, the codebase becomes difficult to maintain because responsibilities become tightly coupled.

RAGForge was designed to solve this problem.

Instead of treating these features as part of the chatbot, RAGForge treats them as independent modules.

```
Client

↓

FastAPI

↓

Rate Limiter

↓

Response Cache

↓

AI Engine

↓

LLM Service

↓

LiteLLM

↓

LLM Provider
```

Each component has exactly one responsibility.

This makes the framework easier to understand, extend, and maintain.

---

# 🏗 Architecture

```
                            Client

                               │

                               ▼

                        FastAPI API

                               │

             ┌─────────────────┴─────────────────┐

             │                                   │

      User Manager                       Admin APIs

             │

             ▼

      Rate Limiter

             │

             ▼

      Response Cache

             │

             ▼

         RAG Engine

             │

             ▼

      Retrieval Chain

             │

             ▼

        Retriever

             │

             ▼

        FAISS Index

             │

             ▼

        Retrieved Docs

             │

             ▼

     Prompt Template

             │

             ▼

        LLM Service

             │

             ▼

          LiteLLM

             │

 ┌───────────┼─────────────┬────────────┐

 ▼           ▼             ▼            ▼

Groq      Gemini        OpenAI      Ollama
```

---

# 🚀 Key Components

RAGForge consists of several independent modules.

| Module         | Responsibility                |
| -------------- | ----------------------------- |
| FastAPI        | REST API                      |
| User Manager   | User tracking & rate limiting |
| Response Cache | Persistent response caching   |
| RAG Engine     | AI inference pipeline         |
| Retriever      | Semantic document retrieval   |
| Prompt         | System prompt construction    |
| LLM Service    | LLM abstraction layer         |
| LiteLLM        | Multi-provider gateway        |
| Admin APIs     | User and cache management     |

Each component has a single responsibility, following clean architecture principles.

---

# 📂 Project Structure

```text
RAGForge/

│

├── admin/
│   ├── routes.py
│
├── cache/
│   ├── response_cache.py
│   ├── repository.py
│   ├── user_manager.py
│
├── llm/
│   ├── gateway.py
│   ├── service.py
│
├── models/
│   ├── schemas.py
│
├── rag/
│   ├── data/
│   │   └── data.txt
│   │
│   ├── faiss_index/
│   │
│   ├── embeddings.py
│   ├── vectorstore.py
│   ├── retriever.py
│   ├── prompt.py
│   ├── chain.py
│   ├── engine.py
│   ├── ingest.py
│
├── app.py
├── config.py
├── Dockerfile
├── requirements.txt
└── README.md
```

---

# 🧩 Module Responsibilities

## app.py

Entry point of the application.

Responsible for:

- FastAPI initialization
- Request routing
- Cache lookup
- Rate limiting
- AI engine execution

---

## admin/

Contains all administrative endpoints.

Examples:

- View users
- View statistics
- Reset users
- Clear cache

---

## cache/

Responsible for all caching operations.

Includes:

- Response cache
- User management
- Repository abstraction

---

## llm/

Responsible for communication with LLM providers.

Includes:

- LiteLLM integration
- Provider configuration
- LangChain model generation

---

## rag/

Contains the complete Retrieval-Augmented Generation pipeline.

Includes:

- Document ingestion
- Embeddings
- FAISS
- Retriever
- Prompt
- Chain
- Engine

# ⚙️ Request Lifecycle

The following diagram illustrates the complete lifecycle of a user request.

```
                           User

                             │

                             ▼

                      POST /chat Request

                             │

                             ▼

                    Extract Client IP

                             │

                             ▼

                  Register User Request

                             │

                             ▼

                   Response Cache Lookup

                  ┌──────────┴──────────┐

                  │                     │

             Cache Hit             Cache Miss

                  │                     │

                  ▼                     ▼

          Return Cached          Rate Limiter

             Response                 │

                                      ▼

                              Request Allowed?

                          ┌────────┴────────┐

                          │                 │

                         No                Yes

                          │                 │

                          ▼                 ▼

                    HTTP 429 Error      RAG Engine

                                            │

                                            ▼

                                      Retriever

                                            │

                                            ▼

                                       FAISS Index

                                            │

                                            ▼

                                  Retrieved Context

                                            │

                                            ▼

                                    Prompt Template

                                            │

                                            ▼

                                       LLM Service

                                            │

                                            ▼

                                        LiteLLM

                                            │

               ┌───────────────┬───────────────┬───────────────┐

               ▼               ▼               ▼               ▼

             Groq           Gemini          OpenAI          Ollama

                                            │

                                            ▼

                                    Generated Response

                                            │

                                            ▼

                                   Save Response Cache

                                            │

                                            ▼

                                    Return Final Answer
```

Every request follows the same lifecycle, ensuring that caching, rate limiting, retrieval, and AI inference are consistently applied.

---

# 🧠 Retrieval-Augmented Generation (RAG)

RAGForge uses a Retrieval-Augmented Generation (RAG) pipeline.

Unlike a traditional chatbot, the model does not rely solely on its pre-trained knowledge.

Instead, it retrieves relevant information from a vector database before generating an answer.

```
User Question

↓

Retriever

↓

Semantic Search

↓

FAISS

↓

Relevant Chunks

↓

Prompt

↓

LLM

↓

Final Answer
```

This ensures that answers remain grounded in the supplied knowledge base.

---

# 📚 Document Ingestion Pipeline

RAGForge separates **offline indexing** from **online inference**.

Instead of building embeddings during application startup, RAGForge provides an independent ingestion pipeline.

```
python rag/ingest.py

↓

Load Documents

↓

Split Documents

↓

Generate Embeddings

↓

Create FAISS Index

↓

Save Index

↓

Done
```

After the index is created, the application only loads the existing FAISS database.

This significantly reduces startup time and follows production RAG architecture.

---

# ✂️ Text Splitting

Large documents are divided into smaller chunks before embedding.

```
Document

↓

Chunk 1

Chunk 2

Chunk 3

Chunk 4
```

Configuration

```python
CHUNK_SIZE = 500

CHUNK_OVERLAP = 100
```

Overlapping chunks preserve context across document boundaries and improve retrieval quality.

---

# 🔎 Semantic Retrieval

RAGForge performs semantic retrieval using FAISS.

The retriever uses **Maximum Marginal Relevance (MMR)** to balance relevance and diversity.

Configuration

```python
SEARCH_TYPE = "mmr"

TOP_K = 3

FETCH_K = 5

LAMBDA_MULT = 0.5
```

Workflow

```
Question

↓

FAISS

↓

5 Candidate Chunks

↓

MMR

↓

Best 3 Chunks

↓

LLM
```

This reduces redundant context while improving answer quality.

---

# 🧠 Embedding Model

AIForge converts text into dense vector representations using HuggingFace embeddings.

Current embedding model

```
sentence-transformers/all-MiniLM-L6-v2
```

The embedding model is centralized inside

```
rag/embeddings.py
```

making it easy to replace with stronger models in the future.

---

# 🗄 Vector Store

FAISS is used as the vector database.

Responsibilities include:

- Storing document embeddings
- Performing similarity search
- Returning relevant document chunks

Unlike many RAG implementations, AIForge never rebuilds the vector store during runtime.

The vector store is created once using

```
python rag/ingest.py
```

and loaded by the application when it starts.

---

# 📝 Prompt Construction

The retrieved document chunks are injected into a system prompt before being sent to the LLM.

```
Question

↓

Retrieved Context

↓

Prompt Template

↓

LLM
```

Prompt construction is isolated in

```
rag/prompt.py
```

allowing prompts to evolve independently of the retrieval logic.

---

# 🔗 Retrieval Chain

AIForge uses LangChain's Retrieval Chain.

The chain combines:

- Retriever
- Prompt
- LLM

into a single inference pipeline.

```
Retriever

↓

Relevant Documents

↓

Stuff Documents Chain

↓

Prompt

↓

LLM

↓

Answer
```

The chain itself is defined inside

```
rag/chain.py
```

which acts as the composition layer for the RAG pipeline.

---

# 🤖 RAG Engine

The RAG Engine provides a simple interface to the rest of the framework.

```
app.py

↓

RAGEngine.chat(prompt)

↓

Answer
```

The FastAPI application does not interact with LangChain directly.

Instead, it communicates exclusively with the RAG Engine.

This abstraction makes it possible to replace the underlying AI implementation without changing the REST API.

---

# 🌉 LLM Service

The LLM Service is the central abstraction layer for AI providers.

Responsibilities include:

- Loading model configuration
- Managing temperature
- Managing timeout
- Managing retries
- Creating LangChain-compatible chat models
- Providing a unified interface to LiteLLM

Instead of allowing different parts of the framework to instantiate providers independently, every AI component communicates through the LLM Service.

This eliminates duplicated configuration and keeps provider management centralized.

---

# 🔀 LiteLLM Integration

LiteLLM acts as a universal gateway to multiple providers.

```
LLM Service

↓

LiteLLM

↓

Groq

Gemini

OpenAI

Ollama
```

Changing the provider requires only a configuration update.

The rest of the application remains unchanged.

---

# 🔄 Automatic Fallbacks

If the primary provider becomes unavailable, LiteLLM automatically routes requests to fallback providers.

```
Request

↓

Groq

↓

Success?

├── Yes → Return Response

└── No

      ↓

   Gemini

      ↓

Success?

├── Yes → Return Response

└── No

      ↓

   OpenAI

      ↓

Return Response
```

This significantly improves application availability without requiring changes to application code.

---

# 🧩 AI Engine Abstraction

The FastAPI application interacts only with the AI Engine.

```
FastAPI

↓

AI Engine

↓

RAG Engine

↓

LLM Service

↓

LiteLLM
```

Because the engine is abstracted, future implementations such as AI Agents or alternative retrieval systems can be introduced without changing the REST API.

---

# 🚀 Why This Architecture?

AIForge follows the **Single Responsibility Principle (SRP)**.

Each module performs one task only.

| Module           | Responsibility              |
| ---------------- | --------------------------- |
| `embeddings.py`  | Load embedding model        |
| `vectorstore.py` | Manage FAISS index          |
| `retriever.py`   | Retrieve relevant documents |
| `prompt.py`      | Build prompt template       |
| `chain.py`       | Compose retrieval chain     |
| `engine.py`      | Execute RAG pipeline        |
| `service.py`     | Manage LLM configuration    |
| `app.py`         | Handle HTTP requests        |

This separation improves maintainability, readability, testing, and scalability.

---

# 🏭 Production Design Principles

AIForge follows several software engineering best practices.

- Separation of concerns
- Modular architecture
- Configuration-driven design
- Offline document ingestion
- Centralized LLM management
- Reusable AI engine
- Independent caching layer
- Independent user management
- Provider abstraction

These principles allow the framework to evolve while minimizing changes to existing components.

# 🚀 Installation

## Prerequisites

Before running AIForge, ensure you have the following installed:

- Python 3.11+
- Git
- pip
- Virtual Environment (recommended)

---

# Clone Repository

```bash
git clone https://github.com/codewithyasho/AIForge.git

cd AIForge
```

---

# Create Virtual Environment

### Windows

```bash
python -m venv .venv

.venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv .venv

source .venv/bin/activate
```

---

# Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file in the project root.

Example

```env
###########################################################
# API Keys
###########################################################

GROQ_API_KEY=your_groq_key

GOOGLE_API_KEY=your_google_key

OPENAI_API_KEY=your_openai_key

###########################################################
# Admin
###########################################################

ADMIN_KEY=yashodeep
```

Only include providers that you intend to use.

---

# Configuration

All project settings are centralized in

```
config.py
```

Example

```python
# -------------------------
# RAG
# -------------------------

DATA_PATH = "rag/data/data.txt"

FAISS_PATH = "rag/faiss_index"

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

CHUNK_SIZE = 500

CHUNK_OVERLAP = 100

TOP_K = 3

FETCH_K = 5

LAMBDA_MULT = 0.5


# -------------------------
# LiteLLM
# -------------------------

PRIMARY_MODEL = "groq/openai/gpt-oss-120b"

FALLBACK_MODELS = [

    "gemini/gemini-2.5-flash",

    "openai/gpt-4.1-mini"

]

TEMPERATURE = 0.2

TIMEOUT = 30
```

Every major setting can be modified without changing application code.

---

# Building the Knowledge Base

AIForge separates indexing from serving.

Whenever the knowledge base changes:

```bash
python rag/ingest.py
```

Expected Output

```
Loading documents...

Splitting documents...

Loading embedding model...

Creating FAISS...

Saving FAISS...

AIForge ingestion completed successfully.
```

The FAISS index only needs to be regenerated when the source documents change.

---

# Running AIForge

Development

```bash
uvicorn app:app --reload
```

Production

```bash
uvicorn app:app --host 0.0.0.0 --port 8000
```

The API will be available at

```
http://127.0.0.1:8000
```

Swagger Documentation

```
http://127.0.0.1:8000/docs
```

ReDoc

```
http://127.0.0.1:8000/redoc
```

---

# API Reference

---

## GET /

Returns API status.

Response

```json
{
  "message": "🚀 AIForge Running Successfully"
}
```

---

## POST /chat

Generate an AI response.

Request

```json
{
  "prompt": "Who is Yashodeep?"
}
```

Example Response

```json
{
  "success": true,
  "cached": false,
  "provider": "groq",
  "remaining_questions": 9,
  "answer": "Yashodeep Hundiwale is..."
}
```

---

## Admin Endpoints

All administrative endpoints require the following header.

```
X-Admin-Key: yashodeep
```

---

### GET /admin/

API status

---

### GET /admin/users

Returns all active users.

---

### GET /admin/user/{user_id}

Returns information about a specific user.

---

### GET /admin/stats

Returns overall application statistics.

---

### GET /admin/cache

Returns cache information.

---

### GET /admin/top-users

Returns users ordered by request count.

---

### GET /admin/active-users

Returns recently active users.

---

### DELETE /admin/user/{user_id}

Reset one user.

---

### DELETE /admin/users

Reset every user.

---

### DELETE /admin/cache

Clear response cache.

---

### DELETE /admin/reset

Reset both users and cache.

---

# Docker

Build Image

```bash
docker build -t aiforge .
```

Run Container

```bash
docker run -p 7860:7860 aiforge
```

AIForge automatically starts using

```
uvicorn
```

inside the container.

---

# Deploying to Hugging Face Spaces

AIForge includes a Dockerfile compatible with Hugging Face Docker Spaces.

Deployment steps:

1. Create a Docker Space.
2. Push the repository.
3. Add repository secrets:

```
ADMIN_KEY

GROQ_API_KEY

GOOGLE_API_KEY

OPENAI_API_KEY
```

4. Hugging Face automatically builds the image.
5. AIForge becomes publicly accessible.

No code changes are required.

---

# Performance

AIForge improves response latency through persistent caching.

Example

First Request

```
User

↓

LLM

↓

~2 seconds
```

Repeated Request

```
User

↓

DiskCache

↓

<50 ms
```

Benefits

- Lower latency
- Reduced API cost
- Reduced provider usage
- Improved user experience

---

# Tech Stack

| Category     | Technology          |
| ------------ | ------------------- |
| Backend      | FastAPI             |
| AI Gateway   | LiteLLM             |
| RAG          | LangChain           |
| Vector Store | FAISS               |
| Embeddings   | HuggingFace         |
| Cache        | DiskCache           |
| Validation   | Pydantic            |
| API          | REST                |
| Language     | Python              |
| Deployment   | Docker              |
| Hosting      | Hugging Face Spaces |

---

# Current Features

- FastAPI Backend
- LiteLLM Gateway
- Retrieval-Augmented Generation
- HuggingFace Embeddings
- FAISS Vector Database
- MMR Retrieval
- Prompt Templates
- Automatic Fallbacks
- Persistent Response Cache
- User Manager
- Rate Limiting
- Admin APIs
- Docker Deployment
- Hugging Face Spaces Support
- Modular Architecture

---

# Roadmap

## Version 1.0

- FastAPI
- LiteLLM
- RAG
- FAISS
- DiskCache
- Rate Limiting
- Admin APIs

---

## Version 1.1

- Structured Logging
- Health Endpoint
- Better Exception Handling
- Configuration Validation

---

## Version 1.2

- Streaming Responses
- Conversation Memory
- Multiple Knowledge Bases
- Configurable AI Engines

---

## Version 2.0

- AI Agents
- LangGraph Integration
- MCP Support
- Authentication
- Dashboard
- Monitoring
- PostgreSQL Support
- Redis Support
- Kubernetes Deployment

---

# Contributing

Contributions are welcome.

If you would like to contribute:

1. Fork the repository.

2. Create a new feature branch.

3. Commit your changes.

4. Push the branch.

5. Open a Pull Request.

Please ensure new code follows the existing project architecture.

---

# License

This project is licensed under the MIT License.

You are free to use, modify, and distribute AIForge.

---

# Author

## Yashodeep Hundiwale

AI Engineer • Data Scientist • Backend Developer

Portfolio

https://yashodeep.me

GitHub

https://github.com/codewithyasho

---

# Acknowledgements

AIForge is built on top of several outstanding open-source projects.

Special thanks to:

- FastAPI
- LiteLLM
- LangChain
- HuggingFace
- FAISS
- DiskCache
- Uvicorn
- Pydantic

Without these projects, AIForge would not have been possible.

---

# ⭐ Support

If RAGForge helped you, please consider giving the repository a ⭐.

It helps others discover the project and encourages future development.

---

# Final Thoughts

RAGForge was created to provide a clean, reusable, and production-oriented backend architecture for AI applications.

Instead of tightly coupling retrieval, caching, user management, and model providers into a single application, RAGForge separates every responsibility into independent modules.

This architecture allows developers to build scalable AI systems while keeping the codebase modular, maintainable, and easy to extend.

Whether you are building a portfolio chatbot, a document assistant, a customer support bot, or a domain-specific RAG application, RAGForge provides a strong foundation that can evolve with your project.
