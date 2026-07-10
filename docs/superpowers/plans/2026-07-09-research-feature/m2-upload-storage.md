# M2 — Upload & Storage

Builds on [M1](m1-data-layer.md). No Celery/background processing yet — that's
[M3](m3-celery-wiring.md). This milestone is just: get files onto disk and a
`Document` row in the DB per file.

## 1. Storage location

- [ ] Confirm/create the directory `settings.document_upload_dir` points at
      (`app/core/settings.py`) — decide whether the app creates it on startup
      if missing, or you create it manually for now.
- [ ] Decide the on-disk layout, e.g. `{document_upload_dir}/{session_id}/{document_id}_{filename}`,
      to avoid filename collisions across sessions/documents.

## 2. Upload endpoint

In `app/modules/research/router.py`:

- [ ] `POST /sessions/{session_id}/documents` — accept one or more files
      (`list[UploadFile]`, using the existing `python-multipart` dependency).
- [ ] Validate `content_type` is `application/pdf`; reject anything else with
      a 4xx (no OCR/image support yet — that's out of scope per the spec).
- [ ] 404 if `session_id` doesn't exist (reuse the M1 session lookup).
- [ ] For each uploaded file: write it to disk, create a `Document` row
      (`filename`, `content_type`, `status="processing"`, `session_id`).
- [ ] Response: list of created documents (`id`, `filename`, `status`).

## 3. Read endpoints (needed later, cheap to add now)

- [ ] `GET /sessions/{session_id}/documents` — list documents in a session
      with their `status`. This is what the frontend will poll in M8.
- [ ] `GET /sessions/{session_id}/documents/{document_id}` — single document
      detail, 404 if not found or not in that session.

## 4. Verify

- [ ] Upload 2+ PDFs to one session in a single request — confirm files exist
      on disk at the expected paths and a `Document` row exists per file with
      `status="processing"`.
- [ ] Upload a non-PDF — confirm it's rejected.
- [ ] `GET` the documents list/detail endpoints and confirm they reflect what
      you just uploaded.
- [ ] `ruff check` passes.

## Done when

You can upload multiple PDFs into a session via the API, see them on disk,
see `Document` rows with `status="processing"`, and list/fetch them back.

---

Next: [M3 — Celery wiring](m3-celery-wiring.md)
