
# Day 02 - Set Up and Make Your First LLM Call

## Topics Learned

1. Virtual Environments
2. Introduction to LangChain
3. Groq API and API Keys
4. Environment Variables
5. System, Human and AI Messages
6. LLM Model Configuration
7. Temperature and Max Tokens

## Practical Implementation

1. Created a Python virtual environment.
2. Installed LangChain, LangChain-Groq and python-dotenv.
3. Generated a free Groq API key.
4. Stored the API key in a .env file.
5. Successfully made my first LLM API call.
6. Created a reusable get_llm() function.

## Challenge

Experimented with three different system messages:

1. Patient Teacher
2. Strict Examiner
3. Friendly Cricket Explainer

Compared two temperature settings:

- Temperature 0
- Temperature 1

## Observations

- Different system messages produced different response styles.
- Temperature 0 produced more predictable responses.
- Temperature 1 allowed more variation and creativity.

## Key Learnings

- An LLM can be accessed through an API.
- LangChain provides an interface for working with chat models.
- API keys must be stored securely.
- System messages guide model behaviour.
- Temperature controls response randomness.
- Virtual environments help manage project dependencies.

## Files Created

- first_llm_call.py
- day02_experiment.py
- studybuddy/llm.py
- studybuddy/__init__.py
- .env.example
- .gitignore
- requirements.txt
- daily/day02.md
