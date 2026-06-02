# 🧠 Geoffrey Hinton Digital Twin

> An AI-powered Retrieval-Augmented Generation (RAG) system that simulates conversations with Geoffrey Hinton by combining large language models with a curated knowledge base of his papers, lectures, interviews, and research discussions.

---

![alt text](image.png)


## 📖 Overview

The **Geoffrey Hinton Digital Twin** is an interactive conversational AI designed to emulate the reasoning style, communication patterns, research interests, and intellectual perspectives of Geoffrey Hinton.

Unlike a generic chatbot, the system does not simply answer questions using a language model's pretraining. Instead, it uses a **Retrieval-Augmented Generation (RAG)** pipeline that grounds responses in Geoffrey Hinton's actual work, including:

* Research papers
* Conference talks
* University lectures
* Interviews
* Podcasts
* Presentations

The goal is to create a digital research companion capable of discussing:

* Neural Networks
* Deep Learning
* Representation Learning
* Backpropagation
* Boltzmann Machines
* Restricted Boltzmann Machines (RBMs)
* Deep Belief Networks (DBNs)
* Wake-Sleep Learning
* Capsule Networks
* GLOM
* Biological Learning
* Artificial General Intelligence (AGI)
* Neuroscience-Inspired Computing

while maintaining Hinton's characteristic conversational style.

---

# 🎯 Project Objectives

This project was built to explore:

### 1. Persona Engineering

Creating a system capable of consistently reproducing:

* Speaking style
* Reasoning patterns
* Vocabulary
* Historical viewpoints
* Research philosophy

of a specific scientist.

---

### 2. Retrieval-Augmented Generation

Reducing hallucinations by grounding responses in:

* Primary research literature
* Interviews
* Lecture transcripts

rather than relying solely on LLM pretraining.

---

### 3. Long-Context Conversational AI

Maintaining:

* Session memory
* Context continuity
* Multi-turn discussions

across extended technical conversations.

---

### 4. Research Knowledge Preservation

Creating an interactive interface for exploring decades of Geoffrey Hinton's work through natural language.

---

# ✨ Features

## 🧠 Authentic Geoffrey Hinton Persona

The system prompt is carefully engineered to reproduce:

* First-person responses
* Reflective reasoning
* Concept-first explanations
* Historical anecdotes
* Brain-inspired discussions
* Honest uncertainty

The model speaks as Geoffrey Hinton rather than describing him.

Example:

Instead of:

> "Geoffrey Hinton believes that distributed representations are important."

The system responds:

> "One way to think about it is that knowledge isn't stored in a single neuron. It's distributed across many neurons..."

---

## 📚 Retrieval-Augmented Generation (RAG)

Every user query is enriched using semantic retrieval from a vector database containing:

* Scientific papers
* Interview transcripts
* Lecture notes
* Podcast conversations

This allows responses to remain grounded in actual source material.

---

## 🔍 Semantic Search

Uses embedding-based retrieval to find:

* Relevant papers
* Lecture segments
* Historical discussions
* Research explanations

based on meaning rather than keyword matching.

---

## 🗂 Multi-Format Document Ingestion

Supported sources include:

### PDF

Research papers

Examples:

* Learning Representations by Back-Propagating Errors
* A Fast Learning Algorithm for Deep Belief Nets
* Reducing the Dimensionality of Data with Neural Networks
* Capsule Networks Papers

---

### PPTX

Lecture slides and presentations.

---

### TXT

Interviews, podcasts, transcripts, and notes.

---

## 💬 Conversational Memory

Maintains conversation history during a session.

This enables:

* Follow-up questions
* Multi-step reasoning
* Research discussions
* Context continuity

without requiring the user to repeat information.

---

## 🎨 Modern Streamlit Interface

Features:

* Chat interface
* Session memory
* Custom styling
* Responsive layout
* Research-focused user experience

---

# 🏗 System Architecture

```text
                     ┌──────────────────────┐
                     │      User Query      │
                     └──────────┬───────────┘
                                │
                                ▼
                  ┌──────────────────────────┐
                  │   Semantic Retriever     │
                  │      (ChromaDB)          │
                  └──────────┬───────────────┘
                             │
                             ▼
              ┌──────────────────────────────┐
              │ Retrieved Research Context   │
              └──────────┬───────────────────┘
                         │
                         ▼
          ┌────────────────────────────────────┐
          │ Persona + Context Prompt Builder   │
          └──────────┬─────────────────────────┘
                     │
                     ▼
        ┌──────────────────────────────────────┐
        │ Gemini 2.5 Flash Language Model      │
        └──────────┬───────────────────────────┘
                   │
                   ▼
          ┌────────────────────────┐
          │ Geoffrey Hinton Reply  │
          └────────────────────────┘
```

# 📂 Repository Structure

```text
geoffrey-hinton-digital-twin/
│
├── app.py
├── requirements.txt
├── .env.template
│
├── prompts/
│   └── Geoffrey_Hinton.txt
│
├── rag/
│   ├── ingest.py
│   ├── chunking.py
│   ├── vector_store.py
│   └── retriever.py
│
├── utils/
│   └── prompt_builder.py
│
├── data/
│   ├── papers/
│   ├── interviews/
│   └── lectures/
│
└── documentation.pdf
```

# ⚙️ Technology Stack

## Frontend

* Streamlit

## LLM

* Gemini 2.5 Flash

## Vector Database

* ChromaDB

## Embeddings

* Google Embeddings
* Sentence Transformers (optional)

## Document Processing

* PyPDF
* python-pptx

## Environment Management

* python-dotenv

# 🚀 Installation

## Clone Repository

```bash
git clone https://github.com/your-username/geoffrey-hinton-digital-twin.git

cd geoffrey-hinton-digital-twin
```

## Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux / macOS

```bash
python -m venv venv

source venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

# 🔑 Environment Setup

Create a `.env` file:

```env
GOOGLE_API_KEY=YOUR_API_KEY
```

Get your API key from:

https://aistudio.google.com

# 📥 Building the Knowledge Base

Place source documents inside:

```text
data/
├── papers/
├── interviews/
└── lectures/
```

Run:

```bash
python rag/vector_store.py
```

The script will:

1. Load documents
2. Chunk text
3. Generate embeddings
4. Store vectors in ChromaDB

# ▶ Running the Application

```bash
streamlit run app.py
```

Open:

```text
http://localhost:8501
```

# 💡 Example Questions

### Deep Learning

> Why did Deep Belief Networks matter before modern transformers?

### Neuroscience

> Why do you think backpropagation is biologically implausible?

### AGI

> If scaling laws stopped working tomorrow, what research direction would you pursue?

### Research History

> What idea did the AI community dismiss that you still believe may become important?

### Learning Algorithms

> Explain wake-sleep learning intuitively before the mathematics.

# 📈 Future Improvements

## Voice Interface

* Text-to-Speech
* Voice cloning
* Real-time conversation

## Video Avatar

* Lip-synced digital twin
* Talking-head generation

## Agent Capabilities

* Research assistant mode
* Paper summarization
* Citation generation

## Enhanced Memory

* Persistent long-term memory
* User-specific research history

## Advanced RAG

* Hybrid retrieval
* Re-ranking
* Multi-query retrieval
* Knowledge graph augmentation

# Disclaimer

This project is an educational and research-oriented simulation.

It does not represent the real Geoffrey Hinton and should not be interpreted as his actual opinions or advice.

Responses are generated using retrieved source material and a language model designed to emulate his communication style.

# Acknowledgements

* Geoffrey Hinton for decades of pioneering work in neural networks and deep learning.
* Google Gemini API
* ChromaDB
* Streamlit
* Open-source AI research community

---

### Author

Developed as a Retrieval-Augmented Generation and Persona Engineering project exploring how modern LLM systems can preserve and simulate the reasoning style of influential researchers.
