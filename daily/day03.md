
# Day 03 - Open and Closed Models

## Topics Learned

1. Open-weight Models vs Closed Models
2. Groq and Ollama
3. Local vs Cloud LLMs
4. Model Performance Comparison
5. LangChain Ecosystem
6. LangGraph and LangSmith

## Model Comparison

| Model | Average Response Time | Quality Score |
|---|---|---|
| Groq Small (20B) | Add actual time | Add score /5 |
| Groq Large (120B) | Add actual time | Add score /5 |
| Ollama (Llama 3.2) | Add actual time | Add score /5 |

## Key Learnings

- Open-weight models provide access to model weights.
- Closed models are accessed through provider services.
- Ollama allows running models locally.
- Groq provides cloud-based LLM inference.
- LangChain makes it easier to integrate and switch between models.
- LangGraph helps build stateful AI agent workflows.
- LangSmith helps monitor, debug and evaluate LLM applications.

## Project Task

- Updated `studybuddy/llm.py` to support Groq and Ollama.
- Configured `LLM_PROVIDER` in the `.env` file to switch between models.
- Integrated the Llama 3.2 model using LangChain Ollama.
- Implemented model switching without changing the main application code.

## Selected Model for StudyBuddy

Selected Model: Groq (GPT-OSS 20B)

Reason: Selected for its cloud-based inference and suitability for my StudyBuddy project.
