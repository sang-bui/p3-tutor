# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a finite resource, context rot, just-in-time retrieval, compaction, note-taking, sub-agents. Use for: what to keep in context, and how long tasks survive the window.
- [Article: "Managing context on the Claude Developer Platform" (Anthropic)](https://www.anthropic.com/news/context-management)
  The file-based memory tool (client-side, developer-owned storage) and context editing. Use for: memory that persists between sessions, clearing stale tool results.
- [Docs: "Context" (Cloudflare Agents)](https://developers.cloudflare.com/agents/concepts/memory/)
  Splits context into system prompt, tools, skills, memory, environment and retrieved material. Use for: where each kind of information lives and when it loads.
- [Article: "Chunking and embeddings: why they matter in RAG" (AWS Builder Center)](https://builder.aws.com/content/3LuHNEBzZsj30QezDWN3GzPn0tH/chunking-and-embeddings-why-they-matter-in-rag)
  Short practitioner post on chunk size, embeddings and retrieval failure modes. Use for: finding the right page in a long manual.

## Wisdom (Communities)

None recorded yet.
