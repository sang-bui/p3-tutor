# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a limited resource, context rot, compaction, notes, just-in-time retrieval. Use for: context design.
- [Docs: Memory overview (LangChain)](https://docs.langchain.com/oss/python/concepts/memory)
  Short-term and long-term memory, profiles and collections, when to write. Use for: memory between sessions.
- [Article: "Introducing Contextual Retrieval" (Anthropic)](https://www.anthropic.com/engineering/contextual-retrieval)
  RAG, chunking, BM25 with embeddings, reranking. Use for: finding pages in long manuals.
- [Docs: Conversation state (OpenAI)](https://developers.openai.com/api/docs/guides/conversation-state)
  Stateless requests, context window, billing of earlier tokens. Use for: what happens between calls.
