# M8 — Frontend Shell

Builds on [M2](m2-upload-storage.md) (uses the session/document endpoints).
This is the first frontend milestone — no chat or keypoints UI yet, just
sessions + upload + status.

## 1. Scaffold the app

- [ ] Create a new app (e.g. `apps/web`) with a Tanstack Router starter — it
      isn't part of the `uv` workspace (that's Python-only, per the root
      `pyproject.toml`), so it's a separate project.
- [ ] Register it in `.moon/workspace.yml`'s `projects` map, alongside
      `agent-backend`, and give it its own `moon.yml` with a `dev` task
      (matching the pattern already used by `apps/agent-backend/moon.yml`).
- [ ] Configure the backend API base URL as an env var the frontend reads
      (the backend has CORS wide open via `settings.cors_allow_origins` etc.
      in `app/core/settings.py`, so cross-origin dev should just work).

## 2. Data fetching setup

- [ ] Pick and wire up a data-fetching approach you'll reuse in M9 too (e.g.
      Tanstack Query, which pairs naturally with Tanstack Router) — decide
      now so M9 doesn't need a different pattern.

## 3. Session list route

- [ ] Route `/` — fetch `GET /sessions`, render the list.
- [ ] A "create session" form/button hitting `POST /sessions`, navigating to
      the new session's detail route on success.

## 4. Session detail route

- [ ] Route `/sessions/$id` — fetch `GET /sessions/{id}`.
- [ ] Multi-file upload form hitting `POST /sessions/{id}/documents`.
- [ ] Document list showing `filename` + `status`, polling
      `GET /sessions/{id}/documents` on an interval until all documents are
      `"ready"` (or `"failed"`).

## 5. Verify

- [ ] Run the frontend dev server against the running backend.
- [ ] Create a session in the browser, upload 1–2 PDFs, watch their status
      go `processing` → `ready` without a manual page refresh.
- [ ] Confirm a `"failed"` document (if you trigger one, e.g. a corrupt PDF)
      is visibly distinguishable from `"ready"`/`"processing"` in the list.

## Done when

You can do the full session-create → upload → watch-status-resolve flow
entirely from the browser.

---

Next: [M9 — Frontend chat + keypoints UI](m9-frontend-chat-ui.md)
