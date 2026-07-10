# M9 — Frontend Chat + Keypoints UI

Builds on [M8](m8-frontend-shell.md) and depends on the chat/pages endpoints
from [M5](m5-keypoints.md) and [M7](m7-agent-chat-api.md). This is the last
milestone before the polish pass — after this, the feature is functionally
complete.

## 1. Chat panel

- [ ] On the session detail route, add a chat UI using the Vercel AI SDK's
      `useChat` hook, pointed at `POST /sessions/{id}/chat`.
- [ ] Check the Vercel AI SDK docs for your installed version on the exact
      request/response contract `useChat` expects — it needs to line up with
      how you shaped the streaming response in M7.3.
- [ ] On mount, fetch `GET /sessions/{id}/messages` (M7) and pass it as
      `useChat`'s initial messages, so history persists across reloads.

## 2. Keypoints panel

- [ ] For each document in the session, add an expandable view listing its
      pages (`GET /sessions/{id}/documents/{document_id}/pages` from M5),
      showing `page_number` + `keypoints` (and `content` on demand, e.g.
      behind a toggle, for debugging).
- [ ] Only show this for documents with `status="ready"`.

## 3. Layout

- [ ] Split the session detail route into two areas: documents/keypoints on
      one side, chat on the other — decide the concrete layout yourself,
      this is a UI/UX call, not an architectural one.

## 4. Verify

- [ ] Ask a question in the chat about content from an uploaded document;
      confirm the reply streams in incrementally (not all-at-once) and is
      grounded in the document.
- [ ] Refresh the browser mid-conversation; confirm the chat history reloads
      correctly via the M7 `/messages` endpoint.
- [ ] Confirm the keypoints panel shows real per-page keypoints for a ready
      document, and that a still-processing document doesn't show a
      half-populated panel.

## Done when

The full research flow — create session, upload multiple PDFs, watch them
ingest, see keypoints, chat about them, reload and keep history — works
end-to-end from the browser.

---

Next: [M10 — Polish / E2E pass](m10-polish-e2e.md)
