# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context rot, compaction, clearing tool results, note-taking, just-in-time retrieval. Use for: deciding what stays in context.
- [Docs: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window and what happens when it is exceeded. Use for: limits.
- [Docs: Using the Messages API](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  Statelessness and resending history. Use for: first model calls from Python.
- [Article: "Contextual Retrieval" (Anthropic)](https://www.anthropic.com/engineering/contextual-retrieval)
  Chunking, keyword and embedding search, when to skip RAG. Use for: searching the manuals.
- [Docs: Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  File-based memory across sessions, run by your application. Use for: designing saved notes.
- [Docs: Glossary](https://platform.claude.com/docs/en/about-claude/glossary)
  Definitions of token, context window, RAG.
- [Docs: Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
  Per-token input and output prices. Use for: cost estimates.

## Wisdom (Communities)

- [Hugging Face Forums: Beginners](https://discuss.huggingface.co/c/beginners/5)
  Active general beginner forum. Use for: feedback on a design.
