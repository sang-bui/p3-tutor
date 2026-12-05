# Agent Architecture Resources

## Knowledge

- [Article: Effective context engineering for AI agents (Anthropic)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context rot, compaction, note-taking, just-in-time retrieval. Use for: deciding what goes in the window.
- [Docs: Context windows (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, overflow behavior, billing of resent history. Use for: limits and cost.
- [Docs: Working with messages (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  Stateless requests and multi-turn conversations. Use for: what is resent.
- [Docs: Glossary (Claude Platform)](https://platform.claude.com/docs/en/about-claude/glossary)
  Tokens and context window definitions. Use for: size estimates.
- [Docs: Memory overview (LangChain)](https://docs.langchain.com/oss/python/concepts/memory)
  Short-term and long-term memory. Use for: what persists across sessions.
- [Article: Contextual retrieval (Anthropic)](https://www.anthropic.com/engineering/contextual-retrieval)
  Chunking, word and meaning search, when to skip retrieval. Use for: the manuals.
- [Guide: RAG chunking phase (Microsoft Azure Architecture Center)](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/rag/rag-chunking-phase)
  Chunking approaches and tradeoffs. Use for: splitting manuals.
- [Reference: Count tokens in a message](https://docs.claude.com/en/api/messages-count-tokens)
  Seen in search, not yet read in full. Use for: exact counts.

## Wisdom (Communities)

- [LangChain Forum](https://forum.langchain.com/)
  The "Talking Shop" category covers building agentic applications. Use for: design critique.
