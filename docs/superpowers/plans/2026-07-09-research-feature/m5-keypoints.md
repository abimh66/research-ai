# M5 — Keypoints

Builds on [M4](m4-ocr-pages.md). Adds the per-page keypoint extraction and
makes it visible via the API (the frontend panel is M9).

## 1. OpenRouter client

- [ ] Add a small wrapper using the `openai` SDK pointed at
      `settings.openrouter_base_url` / `settings.openrouter_api_key`
      (OpenRouter is OpenAI-API-compatible), using
      `settings.openrouter_keypoint_model` (`app/core/settings.py`).

## 2. Extend the ingestion task

- [ ] After a `DocumentPage` is created (M4), send its `content` to the
      keypoint model with a prompt asking for a short list of keypoints for
      that page.
- [ ] Store the result in `DocumentPage.keypoints`.
- [ ] Decide sequencing: simplest is looping per page inside the same
      `process_document` task right after OCR — no need for a separate
      chained Celery task yet.
- [ ] Decide what happens if a single page's keypoint call fails — should the
      whole document fail, or just that page's `keypoints` stay empty? Prefer
      the latter so one bad page doesn't sink an otherwise-successful
      ingestion.

## 3. Read endpoint

In `app/modules/research/router.py`:

- [ ] `GET /sessions/{session_id}/documents/{document_id}/pages` — returns
      all `DocumentPage` rows for that document (`page_number`, `content`,
      `keypoints`). This is what the M9 keypoints panel will call.

## 4. Verify

- [ ] After a document finishes ingesting, curl the pages endpoint and
      confirm every page has non-empty `keypoints` text that's plausibly
      about that page's content (not a hallucinated generic summary).
- [ ] Force one page's keypoint call to fail (e.g. temporarily bad
      model name) and confirm the document still reaches `status="ready"`
      with just that page's `keypoints` empty, per your M2 decision above.

## Done when

Every page of a successfully ingested document has keypoints attached, and
they're fetchable via the API.

---

Next: [M6 — Embeddings/RAG store](m6-embeddings-rag-store.md)
