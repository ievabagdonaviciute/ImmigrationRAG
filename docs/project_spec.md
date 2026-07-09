# ImmigrationRAG

## Project Overview

ImmigrationRAG is a multi-agent Retrieval-Augmented Generation (RAG) assistant designed to answer U.S. immigration and visa questions using official government documentation.

The system retrieves information from trusted public sources such as USCIS, the U.S. Department of State, and Study in the States instead of relying solely on a language model's internal knowledge.

Unlike a traditional chatbot, ImmigrationRAG separates the problem into multiple specialized agents responsible for routing, retrieval, verification, synthesis, and safety checking.

The project is intended as both a useful real-world application and a portfolio project demonstrating modern LLM system design.

---

## Motivation

I built this project while navigating my own U.S. immigration process.

Immigration questions often have serious consequences, and many existing AI assistants confidently answer without verifying information.

The goal of this project is to prioritize trust over convenience by grounding every response in official documentation and refusing to guess when evidence is insufficient.

---

## Scope

This project is an informational assistant.

It is **not** a source of legal advice.

The system will answer questions using official published documentation and will encourage users to consult immigration professionals or their university's international office for case-specific situations.

---

## Primary Features

- Multi-agent architecture
- Retrieval-Augmented Generation
- Grounded responses with citations
- Cost-aware model routing
- Local + frontier model support
- Agent execution tracing
- Evaluation framework
- Modern web interface

---

## Data Sources

Primary sources include:

- USCIS
- U.S. Department of State
- Study in the States

Optional:

- University international office documentation

Only publicly available documentation will be used.

---

## Technology Stack

Backend

- Python
- FastAPI

Vector Database

- Chroma

Embeddings

- BGE-large-en
- E5-large-v2 (alternative)

LLMs

- Local open-source model
- Anthropic Claude Sonnet

Frontend

- Next.js

Deployment

- Docker
- Vercel (frontend)

---

## Success Criteria

The system should:

- answer immigration questions accurately
- provide citations
- refuse unsupported claims
- minimize hallucinations
- demonstrate measurable cost savings through intelligent routing
