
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
| Groq Small (20B) | 1.54 seconds | 4/5 |
| Groq Large (120B) | 1.30 seconds | 5/5 |
| Ollama (Llama 3.2) | 32.71 seconds | 4/5 |

### Observation

- Groq Large was the fastest in this test.
- Groq Small also provided fast responses.
- Ollama successfully ran locally but took more time to generate answers.
- All three models provided relevant answers to the prompts.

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

Reason: I selected Groq GPT-OSS 20B because it provides fast responses and good answer quality, making it suitable for my StudyBuddy project.
