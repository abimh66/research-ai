# Research Feature — Architecture & Data Model

See [overview](00-overview.md) for context and scope.

## Data flow

```
Frontend (Tanstack Router + Vercel AI SDK)
  │
  ▼
FastAPI
  ├─ POST /sessions            → create ResearchSession
  ├─ POST /sessions/{id}/docs  → save file, create Document(status=processing), enqueue Celery task
  ├─ GET  /sessions/{id}/docs  → poll status + keypoints once ready
  └─ POST /sessions/{id}/chat  → Agno agent: retrieve from Chroma → stream answer, persist ChatMessage
  │
  ▼
Celery worker (Redis broker/backend)
  1. Mistral OCR  → per-page text
  2. Persist DocumentPage rows
  3. OpenRouter LLM → keypoints per page → update DocumentPage
  4. Embed page text → upsert into ChromaDB (metadata: session_id, document_id, page_number)
  5. Document.status = ready
```

Retrieval at chat time queries the Chroma `document_pages` collection filtered
by `session_id` metadata, so multiple documents in one session are searched
together as a single corpus.

## Data model

Builds on the existing `Document` / `DocumentPage` SQLModel tables in
`app/models/database.py`.

- **`ResearchSession`** (new) — `id`, `title`, `created_at`. Container for a
  set of documents + a chat.
- **`Document`** (existing, extend) — `id`, `session_id` (new FK), `filename`,
  `content_type`, `status`, `created_at`.
- **`DocumentPage`** (existing, unchanged) — `id`, `document_id` (FK),
  `page_number`, `content`, `keypoints`.
- **`ChatMessage`** (new) — `id`, `session_id` (FK), `role` (`user` /
  `assistant`), `content`, `created_at`. Persisted chat history per session.

Chroma: a single collection (`document_pages`, already configured in
`app/core/settings.py`), with per-chunk metadata `{session_id, document_id,
page_number}` used to filter retrieval to one session rather than maintaining
one collection per session.
