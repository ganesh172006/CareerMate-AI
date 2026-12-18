# Project Overview

CareerMate AI is a local educational chatbot for engineering students. It demonstrates knowledge representation and symbolic reasoning using a compact, inspectable first-order-logic knowledge base.

## Current knowledge base

- 43 ground facts covering programming languages, OOP, data structures, core subjects, and placement preparation.
- 12 parameterized Horn rules.
- Facts and rules can be added, removed, searched, displayed, and queried through the Python knowledge-base class.

## Chat response format

For a recognized topic, the chatbot returns only two sections: **Facts** and **Rules**. It does not append an educational explanation or programming example. Unsupported topics receive a short message instead of an unrelated topic answer.

## Reasoning modules

The application retains unification, forward chaining, backward chaining, and goal-directed SLD resolution for the Logical Reasoning page and local API.

## Run

Install dependencies with `python -m pip install -r requirements.txt`, then run `python -m uvicorn backend.app:app --reload --port 8000`. Open http://127.0.0.1:8000.
