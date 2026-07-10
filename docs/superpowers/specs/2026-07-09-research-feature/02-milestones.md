# Research Feature — Build Order

See [overview](00-overview.md) for context and [architecture](01-architecture.md)
for the data flow and data model these milestones implement.

Build layer by layer: each milestone should be fully working and manually
verified before starting the next, so each piece of the stack is actually
understood before the next is stacked on top.

| # | Milestone | What you build | How to verify |
|---|-----------|-----------------|----------------|
| M1 | Data layer | `ResearchSession`, `ChatMessage` models + `session_id` on `Document`; alembic migration; session CRUD endpoints | `alembic upgrade head`, curl create/list session |
| M2 | Upload & storage | Upload endpoint saves file to `document_upload_dir`, creates `Document(status=processing)` | Upload a PDF, check DB row + file on disk |
| M3 | Celery wiring | Trivial task triggered from upload endpoint, updates `Document.status` — no OCR yet, just prove the queue works | Upload → watch status flip via worker logs + DB |
| M4 | OCR + pages | Mistral OCR in the Celery task → per-page text → `DocumentPage` rows | Check `DocumentPage` rows match PDF page count |
| M5 | Keypoints | OpenRouter LLM call per page → populate `DocumentPage.keypoints`; endpoint to fetch them | curl endpoint, read keypoints per page |
| M6 | Embeddings/RAG store | Embed each page, upsert into Chroma with `session_id`/`document_id` metadata; retrieval function (session_id + query → top-k chunks) | Query Chroma directly, confirm relevant chunks returned |
| M7 | Agno agent + chat API | Agent takes retrieved chunks + question → answer; chat endpoint persists `ChatMessage`, streams response | curl chat endpoint, check streamed answer + DB rows |
| M8 | Frontend shell | Tanstack Router skeleton: session list/create, upload UI with status polling | Manually upload via browser, see status update |
| M9 | Frontend chat + keypoints UI | `useChat` (Vercel AI SDK) hitting the streaming endpoint; keypoints panel per document | Chat in browser, see streamed reply + keypoints panel |
| M10 | Polish / E2E pass | Error states (OCR failure, empty doc), loading states, one full manual walkthrough | Upload → wait → chat → verify answer references content |
