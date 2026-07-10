# M7 — Agno Agent + Chat API

Builds on [M6](m6-embeddings-rag-store.md). This is where retrieval, the
agent, and persisted chat history come together behind a streaming endpoint.

## 1. Agent

- [ ] Define an Agno agent (`agno` is already a dependency) that takes a
      question + retrieved context and produces an answer. Check the `agno`
      docs for your pinned version (`>=2.7.1`) for the current
      `Agent`/model-provider API — it's changed across versions, don't guess
      from memory.
- [ ] Point the agent's model at OpenRouter (`settings.openrouter_api_key`,
      `settings.openrouter_base_url`) — check whether Agno has a
      built-in OpenRouter/OpenAI-compatible model class, or whether you
      configure it as a generic OpenAI-compatible endpoint.
- [ ] Decide the prompt shape: system instructions (answer only from the
      provided context, say so if it's not covered) + the retrieved chunks +
      the user's question.

## 2. Chat endpoint

In `app/modules/research/router.py`:

- [ ] `POST /sessions/{session_id}/chat` — body: the user's message.
- [ ] Persist the user message as a `ChatMessage` row (`role="user"`) before
      calling the agent.
- [ ] Call `query_pages(session_id, message, top_k=...)` from M6 to get
      context chunks.
- [ ] Run the agent with the context + question, get the answer.
- [ ] Persist the assistant's reply as a `ChatMessage` row (`role="assistant"`).
- [ ] Stream the response back. Check what wire format the Vercel AI SDK's
      `useChat` (M9) expects from the backend (it has a documented data
      stream protocol) and shape the FastAPI `StreamingResponse` to match —
      don't assume it's a plain text stream.

## 3. History endpoint

- [ ] `GET /sessions/{session_id}/messages` — returns persisted
      `ChatMessage` rows in order, for the frontend to hydrate `useChat`'s
      initial messages on page load (M9).

## 4. Verify

- [ ] curl the chat endpoint with a question about content from an ingested
      document; confirm the streamed response is coherent and grounded in
      the retrieved chunks (not a hallucination unrelated to the doc).
- [ ] Confirm both the user and assistant messages land in `ChatMessage`.
- [ ] Ask a question with no relevant content in the session's documents;
      confirm the agent says so rather than confidently making something up
      (this depends on your M7.1 prompt instructions — tune if needed).
- [ ] Fetch `/messages` and confirm it returns the full conversation in
      order.

## Done when

You can have a multi-turn conversation about a session's documents through
the API, get grounded streamed answers, and reload the full history.

---

Next: [M8 — Frontend shell](m8-frontend-shell.md)
