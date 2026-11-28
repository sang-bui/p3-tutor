# Agent Architecture Resources

## Knowledge

- [Article: Effective context engineering for AI agents (Anthropic)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context rot, just-in-time retrieval, compaction, note-taking. Primary source for O3.
- [Docs: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, overflow, caching. Use for: limits.
- [Docs: Glossary](https://platform.claude.com/docs/en/about-claude/glossary)
  Definition and rough size of a token.
- [Docs: Using the Messages API](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  Stateless requests, resending history, beta threads.
- [Docs: Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  File-based memory run by the application, and its safeguards.
- [Article: Contextual Retrieval (Anthropic)](https://www.anthropic.com/news/contextual-retrieval)
  Chunking, BM25 and embeddings, chunks that lose context. Use for: manual search.

## Wisdom (Communities)

- [Hugging Face Agents Course: Discord guide](https://huggingface.co/learn/agents-course/en/unit0/discord101)
  A course community with a questions channel. Use for: design feedback.
  Seen in search results only, not opened; the same search showed some users reporting trouble getting in.

## Gaps

- All O3 knowledge sources so far come from one provider; a vendor-neutral source on context and retrieval is still needed.
