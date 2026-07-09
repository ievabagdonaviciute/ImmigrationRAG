# Architecture

## High-Level Pipeline

```
User

↓

Router Agent

↓

Retriever

↓

Relevance Critic

↓

Synthesizer

↓

Guardrail

↓

Final Response
```

---

# Router Agent

Purpose

Determine how the request should be processed.

Responsibilities

- classify visa category
- estimate question complexity
- determine retrieval strategy
- choose model tier

Output

```
{
    visa_category,
    complexity,
    model,
    retrieval_parameters
}
```

---

# Retriever

Purpose

Search the vector database.

Responsibilities

- embedding generation
- similarity search
- metadata filtering
- return Top-K chunks

---

# Relevance Critic

Purpose

Evaluate whether retrieved documents are actually useful.

Responsibilities

- remove irrelevant chunks
- detect insufficient evidence
- score retrieval quality

---

# Synthesizer

Purpose

Generate the final grounded answer.

Responsibilities

- answer only using retrieved evidence
- include citations
- explain uncertainty

---

# Guardrail

Purpose

Prevent unsafe or misleading responses.

Responsibilities

- reject legal predictions
- enforce disclaimer
- detect unsupported claims

---

# Logging

Every request stores

- timestamps
- latency
- model used
- tokens
- estimated cost
- retrieved documents
- routing decisions

This information will also be displayed in the frontend.
