⚠️ Disclaimer: Educational Prototype Only

**IMPORTANT:** This repository contains a "toy" AI agent developed for educational purposes. 
- **Security:** The code is **not** secure for production environments. It lacks robust input validation, secure credential handling, and sandboxing for tool execution.
- **Status:** This is a conceptual demonstration and is not intended for real-world use in its current state.
- **Purpose:** This codebase serves exclusively as evidence of completion for the **Boot.dev "Build an AI Agent"** project. 

**Do not deploy or use this code to manage real-world systems or sensitive data.**

---

# Boot.dev: Build an AI Agent (Python)

This project demonstrates the foundational architecture of a functional AI Agent. Developed as part of the [Boot.dev](https://www.boot.dev) curriculum, the agent is designed to move beyond simple chat completions by utilizing **Tool Use (Function Calling)** and an autonomous **Execution Loop** to solve multi-step problems.

## Project Overview

The core of this project is a Python-based agentic loop that interacts with the Gemini API. Unlike a standard chatbot, this agent can:
1. **Reason** about a user's request.
2. **Select** the appropriate tool from a predefined toolkit.
3. **Execute** Python functions locally.
4. **Observe** the tool's output and update its internal context.
5. **Iterate** until the objective is met or a "fallback" strategy is required.

## Key Features

- **Autonomous Iteration:** Implements loop logic that allows the agent to self-correct and perform multiple tool calls in sequence.
- **Function Calling:** Seamless integration between LLM "intent" and local Python "execution."
- **Context Management:** Handles the injection of tool results back into the conversation history to maintain state.
- **Error Handling:** Basic logic to treat execution timeouts or tool errors as data points for the agent to process rather than terminal crashes.

## Acknowledgements

This project was completed as part of the **"Build an AI Agent in Python"** course on **Boot.dev**.