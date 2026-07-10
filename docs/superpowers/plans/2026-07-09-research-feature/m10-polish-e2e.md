# M10 — Polish / E2E Pass

Builds on [M9](m9-frontend-chat-ui.md). The feature is functionally complete
going into this milestone — this is about making failure states legible and
doing one deliberate full run-through, not adding new capability.

## 1. Failure visibility

- [ ] If you haven't already, add a way to capture *why* a document failed
      (e.g. an `error_message` column on `Document`, populated where you set
      `status="failed"` in M4/M5) and surface it in the M8 document list
      instead of just "failed".
- [ ] Confirm the empty/unparseable-PDF case (OCR returns zero pages) is
      treated as a failure with a message, not a silent "ready" with no
      pages.

## 2. Frontend states

- [ ] Empty states: no sessions yet, a session with no documents yet, a
      session with no chat messages yet.
- [ ] Loading states: session list loading, documents polling, chat message
      in flight.

## 3. Full manual walkthrough

Run this once, deliberately, end to end:

- [ ] Create a session.
- [ ] Upload two different PDFs into it in one request.
- [ ] Wait for both to reach `"ready"` (or surface `"failed"` clearly if one
      doesn't).
- [ ] Open the keypoints panel for each and confirm they look reasonable.
- [ ] Ask a question in chat that requires content from *both* documents;
      confirm the answer draws on both (validates the session-scoped,
      multi-document retrieval from M6).
- [ ] Refresh the browser; confirm documents and chat history are both still
      there.

## 4. Housekeeping

- [ ] `ruff check` / `ruff format` on the backend (already configured in
      `pyproject.toml`).
- [ ] Lint/typecheck the frontend if you set that up in M8.
- [ ] Write down, somewhere at the repo root, how to run the whole system
      locally (Redis, Celery worker, FastAPI, frontend dev server) — you now
      have four processes to juggle, worth not having to re-derive this
      later.

## Done when

The walkthrough in step 3 passes cleanly, failures are visible rather than
silent, and there's a written note for how to start everything.

---

This is the last milestone in the current spec
([00-overview.md](../../specs/2026-07-09-research-feature/00-overview.md)).
Anything beyond this — auth, additional features, deployment — is a new
brainstorming round.
