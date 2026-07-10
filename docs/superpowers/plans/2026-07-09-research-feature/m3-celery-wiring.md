# M3 — Celery Wiring

Builds on [M2](m2-upload-storage.md). Goal: prove the queue works end-to-end
before adding real OCR work in [M4](m4-ocr-pages.md). No OCR here — the task
body is a placeholder.

## 1. Prerequisites

- [ ] Redis running locally (the broker/backend `settings.redis_url` points
      at, e.g. `redis://localhost:6379/0`). Note how you're running it (local
      install / Docker) somewhere so you remember later.

## 2. Celery app

In `app/worker.py` (currently empty):

- [ ] Create the `celery_app` instance, using `settings.celery_broker` /
      `settings.celery_backend` (already defined as properties on `Settings`
      in `app/core/settings.py`).
- [ ] Confirm the app path matches what `moon.yml`'s `worker` task expects:
      `celery -A app.worker:celery_app worker --loglevel=info`.

## 3. Placeholder task

- [ ] Add `process_document(document_id: int)` task: fetch the `Document` by
      id, log/sleep briefly, set `status="ready"`, commit. No OCR yet — this
      is purely to prove dispatch → execution → DB update works.
- [ ] Decide how the task gets a DB session (Celery tasks don't get FastAPI's
      `Depends`-injected session — you'll likely open one directly via the
      `engine` from `app/models/engine.py`).

## 4. Trigger from upload

- [ ] In the M2 upload endpoint, after committing each new `Document`, call
      `process_document.delay(document.id)`.

## 5. Verify

- [ ] Start Redis, start the worker (`moon run agent-backend:worker` or the
      raw celery command), start the API.
- [ ] Upload a PDF, watch the worker log pick up the task, confirm
      `Document.status` flips from `processing` to `ready` shortly after
      (poll via the M2 `GET` endpoint or inspect the DB directly).
- [ ] Kill the worker, upload again, confirm the task stays queued in Redis
      until a worker is running to pick it up (sanity check that it's a real
      queue, not synchronous).

## Done when

Uploading a document reliably results in an async status transition via a
real Celery task, independent of the HTTP request/response cycle.

---

Next: [M4 — OCR + pages](m4-ocr-pages.md)
