# M1 — Data Layer

Implements the data model described in
[01-architecture.md](../../specs/2026-07-09-research-feature/01-architecture.md).
No code here — this is your checklist. Work through it in order; verify each
step before moving to the next.

## 1. Models

In `app/models/database.py` (alongside the existing `Document` /
`DocumentPage`):

- [ ] Add `ResearchSession` (SQLModel table): `id`, `title`, `created_at`.
- [ ] Add `ChatMessage` (SQLModel table): `id`, `session_id` (FK →
      `ResearchSession.id`), `role`, `content`, `created_at`.
- [ ] Add `session_id` FK column to the existing `Document` model, pointing at
      `ResearchSession.id`.
- [ ] Decide relationships: does `ResearchSession` need
      `documents`/`chat_messages` back-references via `Relationship(...)`, or
      is querying by FK enough for now? (Existing `Document`↔`DocumentPage`
      already uses `Relationship` both ways — follow that pattern if you add
      them.)

## 2. Migration

- [ ] Update `alembic/env.py` — add `ResearchSession` and `ChatMessage` to the
      import line (`from app.models.database import ...`) so autogenerate
      picks them up, same way `Document`/`DocumentPage` are already imported.
- [ ] Generate a new revision with autogenerate (check `alembic/versions/` for
      the command style used in the existing two migrations).
- [ ] Read the generated migration file before applying it — confirm it
      creates the two new tables and adds the `session_id` column to
      `document` with the right FK/nullability.
- [ ] Apply the migration and confirm `rag.db` has the new tables/column
      (e.g. via the `sqlite3` CLI or a quick inspection).

## 3. Schema (pydantic request/response models)

In `app/modules/research/schema.py`:

- [ ] Request/response shape for creating a session (e.g. `title` in,
      `id`/`title`/`created_at` out).
- [ ] Response shape for listing sessions.
- [ ] Response shape for getting one session (decide now whether it should
      nest its documents/messages, or keep those as separate endpoints later
      — simplest is to keep this endpoint session-only for M1 and add
      document/chat listing endpoints in later milestones).

## 4. Endpoints

In `app/modules/research/router.py`:

- [ ] `POST /sessions` — create a `ResearchSession`.
- [ ] `GET /sessions` — list all sessions.
- [ ] `GET /sessions/{id}` — fetch one session (404 if missing).
- [ ] Wire the router's DB access through the existing `get_session`
      dependency in `app/models/engine.py`.

In `app/modules/research/services.py`:

- [ ] Decide whether to put the actual DB queries here (service functions
      called by the router) or inline in the router — pick one and be
      consistent, since later milestones (upload, chat) will follow whichever
      pattern you set here.

## 5. Register & verify

- [ ] Include the research router in `app/main.py` (it currently only has the
      root/scalar routes).
- [ ] Start the app, curl `POST /sessions`, `GET /sessions`, `GET
      /sessions/{id}` — confirm rows land in `rag.db` and responses match your
      schema.
- [ ] Confirm `ruff check` passes (project already has ruff configured in
      `pyproject.toml`).

## Done when

You can create a session via the API, list it, fetch it by id, and the
underlying tables (`research_session`, `chat_message`, plus `document` with
its new `session_id` column) exist and match via `alembic upgrade head` on a
fresh DB.

---

Next: [M2 — Upload & storage](m2-upload-storage.md)
