# DAY 12 – Introduction to n8n

## Objective

Learn how to use n8n, a visual workflow automation platform, to build AI-powered workflows without writing extensive code.

## 📖 What I Learned

### 1. What is n8n?

n8n is a node-based workflow automation platform that connects different applications, APIs, and AI models. It allows us to create workflows visually by connecting nodes.

### 2. Triggers vs Action Nodes

- **Trigger Nodes:** Start a workflow when an event occurs.
- **Action Nodes:** Perform specific tasks after the workflow starts.

Examples:
- Manual Trigger
- Schedule Trigger
- Webhook Trigger
- HTTP Request

### 3. How Data Moves Between Nodes

n8n passes data between nodes using JSON items.

Each node receives input data, processes it, and passes the output to the next node.

### 4. Expressions in n8n

Expressions help us access data from previous nodes dynamically.

Examples:

```javascript
{{ $json.title }}
```
Reads the title from the previous node.

```javascript
{{ $json.extract.slice(0, 800) }}
```
Extracts the first 800 characters of the summary.

```javascript
{{ $now.toFormat('yyyy-MM-dd') }}
```
Returns the current date in the specified format.

### 5. Important n8n Nodes

- **HTTP Request:** Fetches information from external APIs.
- **Edit Fields:** Selects and modifies data.
- **IF / Switch:** Creates conditional workflows.
- **Merge:** Combines data from multiple branches.
- **Code:** Executes custom JavaScript or Python (depending on the supported node configuration).

### 6. Credentials

Credentials allow us to securely store API keys and connect external services such as Groq and Gemini without directly exposing secret keys in workflow prompts.

### 7. LangChain Concepts in n8n

I learned that Python LangChain concepts can also be implemented visually in n8n.

- Chains and Agents – AI workflow components.
- Models – Connect language models.
- Memory – Maintain conversational context.
- Tools – Allow AI workflows to interact with external services.
- Embeddings and Vector Stores – Support retrieval-based applications.

---

## 🛠️ Practical Implementation – StudyBuddy Workflow

### Workflow Objective

Build a visual AI workflow that fetches a Wikipedia summary about Transformer architecture and converts it into three simple revision points using an LLM.

### Workflow Architecture

```text
Manual Trigger
      |
      v
HTTP Request
      |
      v
Edit Fields
      |
      v
Basic LLM Chain
      |
      v
3 StudyBuddy Revision Points
```

### Nodes Used

**1. Manual Trigger**
- Starts the workflow manually.

**2. HTTP Request**
- Fetches the Wikipedia summary.
- Uses a public Wikipedia REST API.

**3. Edit Fields**
- Extracts the title and summary.
- Uses n8n expressions to select the required data.

**4. Basic LLM Chain**
- Connects with Groq Chat Model.
- Processes the Wikipedia summary.
- Generates three beginner-friendly revision points.

### API Used

```text
https://en.wikipedia.org/api/rest_v1/page/summary/Transformer_(deep_learning_architecture)
```

### LLM Prompt

The LLM was instructed to:
- Read the Wikipedia summary.
- Explain the important information in simple English.
- Generate exactly three short revision bullet points.
- Avoid unrelated information.

---

## Python LangChain vs n8n

| Python LangChain | n8n |
|---|---|
| Uses Python code | Uses visual nodes |
| Requires coding knowledge | Requires less coding |
| Chains are created programmatically | Workflows are created visually |
| Provides flexibility through code | Makes automation easier to understand visually |

Both approaches can connect LLMs and automate AI tasks.

---

## Project Files

```text
studybuddy-14days/
│
├── n8n/
│   └── day12-intro-workflow.json
│
└── daily/
    └── day12.md
```

## Outcome

Successfully explored n8n and learned about triggers, action nodes, JSON data flow, expressions, credentials, and AI workflow components.

Built a four-node StudyBuddy workflow that fetches Wikipedia information and uses Groq to generate three revision points.

Exported the workflow as a JSON file for GitHub submission.

## Key Takeaway

Today I learned how visual automation can simplify AI application development. Compared with building chains entirely in Python, n8n makes it easier to understand and connect different workflow components visually.
