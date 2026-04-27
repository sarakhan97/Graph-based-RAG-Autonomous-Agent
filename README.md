# Graph-Based RAG Autonomous Agent

## Introduction

Welcome to the **Graph-Based RAG Autonomous Agent**—my implementation of an advanced retrieval-augmented generation (RAG) system designed for multi-step reasoning and robust question answering over custom datasets and complex documents. This project leverages dynamic graph planning with chain-of-thought logic, contextual grounding, and strong automated evaluation to deliver factual, transparent responses suitable for professional use cases.

---

## Features

- **Dynamic Graph Reasoning:** Converts user queries into a task graph and executes each reasoning step transparently.
- **Autonomous Workflow:** Automatically decomposes complex questions, retrieves supporting evidence, and synthesizes answers.
- **Hallucination Minimization:** Grounds all outputs strictly in the retrieved material using robust verification cycles.
- **Multi-LLM Support:** Easily integrates with OpenAI, Groq, and other LLM APIs via environment configuration.
- **Metric-Based Evaluation:** Ragas evaluates answers for correctness, relevancy, and faithfulness.
- **Interactive Visualization:** Provides a real-time agent workflow interface using Streamlit.

---

## How It Works

1. **Document Loading:** PDF/text documents are segmented into chapters and cleaned.
2. **Context Building:** Both raw chunks and LLM-generated summaries are embedded using FAISS for semantic retrieval.
3. **Query Parsing & Graph Construction:** Incoming questions are anonymized, parsed for entities, and broken down into subtasks mapped as graph nodes.
4. **Reasoning Loop:** Each node/task is executed—retrieving context, distilling evidence, or generating intermediate answers using chain-of-thought reasoning.
5. **Evidence Verification & Adaptive Planning:** The graph is dynamically updated as new knowledge is uncovered, preventing AI hallucinations and ensuring responses are anchored in original content.
6. **Answer Synthesis & Evaluation:** A thorough chain-of-thought output is provided, validated by Ragas metrics to ensure high-quality answers.

---

## Quickstart

### Prerequisites

- Python 3.8+
- API key for your preferred LLM provider (OpenAI, Groq, etc.)

### Setup

1. **Clone the Repository:**

2. **Configure API Keys:**
    Create a `.env` file:
    ```
    OPENAI_API_KEY=your-openai-key
    GROQ_API_KEY=your-groq-key
    ```
    Use `.env.example` for guidance.

3. **Install Dependencies:**
    ```
    pip install -r requirements.txt
    ```

4. **Launch Demo Notebook:**
    ```
    jupyter notebook graph_based_rag_demo.ipynb
    # Or for real-time UI:
    streamlit run simulate_agent.py
    # Then go to http://localhost:8501 in your browser
    ```

5. **Optional Docker Launch:**
    ```
    docker-compose up --build
    ```

---

## Example Usage

**Q: How did the main character outsmart the villain’s ally in the story?**

The agent will:
- Identify and anonymize the major story entities.
- Build a graph of reasoning subtasks (identify protagonist, antagonist, ally; locate interactions; analyze strategy).
- Retrieve story sections using semantic search.
- Traverse the graph, validating all steps against original content.
- Construct a chain-of-thought, context-grounded answer.

---


## Technologies Used

- **LangChain:** Orchestrates LLM chains and prompts.
- **FAISS:** Provides blazing-fast semantic search over embedded document chunks.
- **Streamlit:** Powers interactive, real-time agent visualization.
- **Ragas:** Performs answer evaluation (correctness, faithfulness, relevancy, etc.).
- **Python / Jupyter Notebook:** For experimentation and workflow demos.

---
## License

Apache-2.0

---

## Credits

Project inspired by and adapted from the work of Nir Diamant

---

**Keywords:** Graph RAG, Autonomous Agent, Chain-of-Thought, Semantic Search, LLM Q&A, Hallucination Prevention, LangChain, FAISS, Ragas, Document Analysis

---
