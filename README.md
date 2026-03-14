# LLM-Powered Prompt Router

## Overview

This project implements an intent-based prompt router that classifies user input and routes it to specialized AI personas. The system uses a two-step architecture:

1. Intent classification
2. Expert response generation

Supported intents:

- code
- data
- writing
- career
- unclear

Each intent maps to a specialized system prompt.

---

## Architecture

User Input → classify_intent() → Intent + Confidence → route_and_respond() → Final Response → Logging

All routing decisions are logged in `route_log.jsonl`.

---

## Features

- Intent classification
- Prompt routing
- Expert personas
- Error handling
- JSON logging
- Docker containerization

---

## Project Structure
llm_router
│
├── main.py
├── classifier.py
├── router.py
├── prompts.py
├── route_log.jsonl
├── Dockerfile
├── docker-compose.yml
├── README.md
└── .env.example


---

## Setup

### 1. Clone the repository
```bash
git clone <repo-url>
cd llm_router
```

### 2. Set environment variable
```bash
export OPENAI_API_KEY=your_api_key
```
## Run with Python

```bash
python main.py
```
---

## Run with Docker

Build container:
```bash
docker-compose build
```


Run:

```bash
docker-compose run llm-router
```


---

## Logging

Each request is logged in:
```bash
route_log.jsonl
```

Example entry:

{
"intent": "code",
"confidence": 0.9,
"user_message": "reverse string python",
"final_response": "Use slicing: my_string[::-1]"
}


---

## Testing

Test inputs:

- how do i sort a list of objects in python?
- explain this sql query
- this paragraph sounds awkward
- i'm preparing for a job interview
- what is a pivot table