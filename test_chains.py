
from studybuddy.chains import explain_chain, study_chain

# Test explain_chain
result = explain_chain.invoke({
    "level": "school",
    "topic": "embeddings"
})

print("EXPLANATION:")
print(result)

# Test study_chain using batch
topics = [
    {"level": "college", "topic": "tokens"},
    {"level": "college", "topic": "temperature"},
    {"level": "college", "topic": "context window"}
]

results = study_chain.batch(topics)

print("\nREVISION POINTS:")

for topic, result in zip(topics, results):
    print(f"\nTopic: {topic['topic']}")
    print(result)
    print("----------------------")
