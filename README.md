# Personal Task Agent

A small command-line task assistant.

You can write normal requests like "create a task to get a haircut" or "show my tasks", and the assistant manages a local task list.

## What it does

- Creates tasks
- Lists tasks
- Marks tasks as done
- Remembers the current conversation while the app is running
- Stores tasks locally

## Setup

Create a virtual environment and install dependencies:

```bash
pip install -r requirements.txt
```

Set your OpenAI API key:

```bash
OPENAI_API_KEY=your_api_key_here
```

## Run

Manual function-calling version:

```bash
python main.py
```

Agents SDK version:

```bash
python main.py --agent sdk
```

The manual version uses an agent harness I built myself. 
The SDK version uses the OpenAI Agents SDK.

Example prompts:

```text
create a task to get a haircut
show my tasks
mark task 1 as done
create tasks for buying milk, reading the agent loop lesson, and booking a dentist appointment
```
