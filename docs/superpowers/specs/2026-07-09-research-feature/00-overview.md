# Research Feature — Overview

## Context

This is a learning project: building a full end-to-end AI app (backend AI agent,
RAG system, frontend UI, Celery worker queue) to get hands-on practice with the
stack below. The goal isn't just working software — it's understanding each
layer by building it deliberately, one at a time, before stacking the next.

Stack: FastAPI + SQLite (backend), Celery + Redis (worker/queue), Agno (AI
agent), Mistral OCR + ChromaDB (RAG), Tanstack Router + Vercel AI SDK
(frontend).

The project already has a scaffold: FastAPI app, SQLModel `Document` /
`DocumentPage` models, Celery worker entrypoint, and an empty
`app/modules/research/` module — this spec defines what goes into that module
and the rest of the stack.

## Goal

Ship the first real feature: **Research** — upload multiple PDFs into a
session, let the system ingest them in the background, and chat with an AI
agent that answers questions using RAG over that session's documents.

## Product scope (this spec)

- Create a "research session" — a container for a set of documents + a chat.
- Upload multiple PDFs into a session.
- Background ingestion per document: OCR → per-page text → per-page keypoint
  extraction → embeddings into ChromaDB. Document status (`processing` /
  `ready`) is visible to the user.
- A visible keypoints/summary panel per document, once ingestion finishes.
- Chat with an Agno-based agent that retrieves relevant chunks (via Chroma,
  scoped to the session's documents) and answers the user's question.
- Chat history is persisted per session (reloadable later).
- Single user, no auth/login.

## Out of scope (parked for future sub-projects)

- Auth / multi-user accounts.
- Any feature beyond research/chat (mentioned as "maybe some other feature" —
  deliberately parked until this feature is working).
- Deployment / production hardening.
- Non-PDF inputs (e.g., standalone scanned images).
- Advanced RAG (reranking, hybrid search) — first pass is plain top-k
  similarity search.

## Related docs

- [Architecture & data model](01-architecture.md)
- [Build order / milestones](02-milestones.md)
