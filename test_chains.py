
from studybuddy.chains import explain_chain, study_chain

# Test 1: Explain embeddings
print("========== EXPLANATION ==========")

result = explain_chain.invoke({
    "level": "college",
    "topic": "embeddings in Large Language Models"
})

print(result)


# Test 2: Generate revision points for multiple topics
topics = [
    {
        "level": "college",
        "topic": "tokens in Large Language Models"
    },
    {
        "level": "college",
        "topic": "temperature parameter in LLMs"
    },
    {
        "level": "college",
        "topic": "context window in Large Language Models"
    }
]

print("\n========== REVISION POINTS ==========")

results = study_chain.batch(topics)

for topic, result in zip(topics, results):
    print(f"\nTopic: {topic['topic']}")
    print(result)
    print("-" * 50)
