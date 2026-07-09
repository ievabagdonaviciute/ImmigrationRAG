# Engineering Decisions

## Why RAG?

Immigration regulations change over time.

Using retrieval keeps responses grounded in current official documentation instead of relying solely on model memory.

---

## Why Multiple Agents?

Each component performs a single responsibility.

Benefits

- easier debugging
- better modularity
- clearer evaluation
- easier experimentation

---

## Why Chroma?

Pros

- simple
- lightweight
- no infrastructure
- ideal for development

Future upgrade

Qdrant

---

## Why Local Models?

Benefits

- lower inference cost
- faster iteration
- privacy
- experimentation

---

## Why Claude Sonnet?

Some questions require stronger reasoning.

Instead of using the expensive model for every request, the router escalates only difficult queries.

---

## Why Cost-Aware Routing?

The project is intended to demonstrate an engineering tradeoff.

Goal

Maintain answer quality while reducing average inference cost.

---

## Why Agent Tracing?

Many AI applications appear to be black boxes.

Displaying every decision made by the system makes the application easier to debug and easier to explain during interviews.

---

## Why No Agent Framework?

The orchestration is implemented manually.

This provides:

- deeper understanding
- greater flexibility
- stronger interview discussions
- fewer hidden abstractions
