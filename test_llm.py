
from studybuddy.llm import get_llm

# Get the configured LLM
llm = get_llm()

# Ask a question
response = llm.invoke(
    "Explain what Generative AI is in 3 simple lines."
)

# Print the response
print(response.content)
