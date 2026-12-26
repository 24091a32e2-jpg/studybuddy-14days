
# Day 06 - A Chatbot That Remembers

## Topics Learned

1. Stateless nature of LLMs
2. Conversation history
3. System, Human and AI messages
4. Why conversation history increases token usage
5. Context window limitations
6. Trimming conversation history
7. System message and chatbot persona

## Challenge: Chatbot Memory

Built a terminal chatbot that maintains conversation history.

Tested the chatbot by sharing:
- My name
- My exam date
- Other unrelated questions

Then I asked the chatbot to recall my earlier information.

### Before Trimming

The chatbot remembered previous messages because the complete conversation history was sent with every request.

### After Trimming

Kept only the system message and the last four messages.

The chatbot could no longer reliably recall older information after those messages were removed from its history.

## Project Task: StudyBuddy Chat

Created `studybuddy/chat.py`.

Implemented:
- chat(history, user_text) function
- Conversation history management
- LLM response generation
- System message with StudyBuddy's persona
- History trimming to the last four messages

## Outcome

Successfully implemented short-term conversation memory in StudyBuddy.

Learned that LLMs do not automatically remember previous conversations. The application must store and send conversation history with each request.

## Key Learning

Conversation history helps an LLM maintain context, while trimming controls token usage and keeps conversations within the context window.
