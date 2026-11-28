# Agent Architecture Resources

## Knowledge

- [Article: Effective context engineering for AI agents (Anthropic)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context rot, compaction, note-taking, just-in-time retrieval. Primary source for O3.
- [Docs: Context windows (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, growth per turn, overflow. Details are vendor- and model-specific.
- [Docs: Glossary (Claude Platform)](https://platform.claude.com/docs/en/about-claude/glossary)
  What a token is and its rough size (seen only as a search summary).
- [Docs: Pricing (Claude Platform)](https://platform.claude.com/docs/en/about-claude/pricing?hl=en)
  Token-based billing (seen only as a search summary). Check current rates before budgeting.
- [Docs: Memory overview (LangChain)](https://docs.langchain.com/oss/python/concepts/memory)
  Short- and long-term memory, profiles and collections, when to write memory.
- [Article: Contextual Retrieval (Anthropic, 2024)](https://www.anthropic.com/engineering/contextual-retrieval)
  Chunking, embeddings, BM25, chunks losing context. Performance figures are the vendor's own tests.

## Wisdom (Communities)

- [LangChain Forum](https://forum.langchain.com/latest)
  Public forum (loads without login). Use for: critique of memory and retrieval designs.
