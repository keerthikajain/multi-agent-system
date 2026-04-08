# Multi-Agent Study Planner (LangGraph)

## Overview

This project is a simple multi-agent system built using LangGraph.
The system takes a user's study goal as input and generates a structured study plan. It shows how multiple agents can work together and share information to solve a problem step by step.

---

## What this project does

* Takes user input (study goal)
* Breaks the task into multiple steps using agents
* Generates a study plan
* Suggests resources
* Produces a final structured output

---

## Agents used

1. Input Analyzer
   Understands the user's goal
2. Planner
   Creates a study plan
3. Resource Agent
   Suggests useful learning resources
4. Reviewer
   Combines everything and gives final output

---

## How it works

The system follows this flow:
Input → Analyzer → Planner → Resource Agent → Reviewer → Final Output
LangGraph is used to define this workflow using nodes and edges.

---

## How to run

1. Open terminal
2. Run:
python multi_agent_system.py
3. Enter your study goal when asked

---

## Example input
I want to prepare for Python exam in 7 days

---

## Output

The system generates:

* Study plan
* Resources
* Final suggestions

---

## Learning from this project

* Learned how multi-agent systems work  
* Understood how different agents handle different tasks  
* Learned how to use LangGraph for workflow design  
* Understood how agents share information using state  
---

## Note

This is a simple implementation focusing on agent collaboration and workflow.
It can be extended further using real AI models like OpenAI APIs.

---

## Technologies used

* Python
* LangGraph
* LangChain
