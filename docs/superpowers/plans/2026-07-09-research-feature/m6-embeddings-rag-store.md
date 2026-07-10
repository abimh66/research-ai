# M6 — Embeddings / RAG Store

Builds on [M5](m5-keypoints.md). Adds the vector store side so pages become
retrievable, which the chat agent in [M7](m7-agent-chat-api.md) depends on.

## 1. Chroma client

- [ ] Set up a persistent Chroma client using `settings.chroma_db_path`, and
      `get_or_create_collection(settings.chroma_db_collection_name)`
      (`app/core/settings.py` already has both configured). Decide where this
      lives (e.g. `app/core/vectorstore.py`).
- [ ] Decide the embedding function: Chroma's default local embedding
      function is the simplest starting point (no extra API calls/keys) —
      note this as a deliberate choice; you can swap to an OpenAI/OpenRouter
      embedding model later if retrieval quality is poor.

## 2. Extend the ingestion task

- [ ] After a page's `keypoints` are set (M5), upsert it into the Chroma
      collection:
      - `id`: something stable and unique, e.g. `f"{document_id}-{page_number}"`.
      - `document`: the page's `content` (consider whether to also fold in
        `keypoints` — try content-only first, it's simpler to reason about).
      - `metadata`: `{"session_id": ..., "document_id": ..., "page_number": ...}`.

## 3. Retrieval helper

- [ ] Write a function `query_pages(session_id, query, top_k=5)` that queries
      the collection with `where={"session_id": session_id}` and returns the
      matched chunks (content + metadata). This scopes retrieval to one
      session's documents, per the architecture doc.

## 4. Verify

- [ ] After ingesting a document, call `query_pages` directly (a throwaway
      script or a temporary debug endpoint is fine) with a question you know
      the answer to from the PDF's content, and confirm the right page(s)
      come back in the top results.
- [ ] Ingest a second document into a *different* session, and confirm a
      query scoped to the first session doesn't return chunks from the
      second session's document (the `where` filter is doing its job).

## Done when

Every ingested page is embedded and queryable, and retrieval is correctly
scoped per session.

---

Next: [M7 — Agno agent + chat API](m7-agent-chat-api.md)
