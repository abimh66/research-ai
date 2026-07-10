# M4 — OCR + Pages

Builds on [M3](m3-celery-wiring.md). Replaces the placeholder task body with
real OCR, producing `DocumentPage` rows. Keypoints are still empty — that's
[M5](m5-keypoints.md).

## 1. Mistral OCR client

- [ ] Add a small wrapper around the `mistralai` SDK using
      `settings.mistral_api_key` and `settings.mistral_ocr_model`
      (`app/core/settings.py`) — decide where it lives (e.g.
      `app/modules/research/services.py` or a new `app/core/ocr.py`).
- [ ] Check the `mistralai` SDK version pinned in `pyproject.toml` (`>=2.6.0`)
      for the current OCR API shape (endpoint/method names shift between
      versions) — read its docs directly rather than assuming.

## 2. Extend the ingestion task

In the `process_document` task from M3:

- [ ] Read the PDF from the on-disk path saved in M2.
- [ ] Call Mistral OCR, get back per-page text.
- [ ] For each page, create a `DocumentPage` row: `document_id`,
      `page_number`, `content` (leave `keypoints=""` for now).
- [ ] Only set `Document.status="ready"` after all pages are persisted.

## 3. Basic failure handling

- [ ] Decide on a `"failed"` status value for `Document.status` (it's
      currently just a free-text `str` field, default `"processing"`) and set
      it if OCR raises or returns zero pages — don't leave a document stuck
      at `"processing"` forever on error. (Surfacing this nicely in the UI is
      M10 — for now, just don't lose the failure silently.)

## 4. Verify

- [ ] Upload a real multi-page PDF, wait for the task to finish, confirm
      `DocumentPage` row count matches the PDF's page count and `content` is
      non-empty per page.
- [ ] Try a PDF that will fail OCR (corrupt file, or temporarily wrong API
      key) and confirm `Document.status` ends at `"failed"`, not stuck at
      `"processing"`.

## Done when

Every successfully processed document has one `DocumentPage` row per page
with real extracted text, and failures are visible in `Document.status`
rather than silent.

---

Next: [M5 — Keypoints](m5-keypoints.md)
