# Agent architecture Resources

## Knowledge

- [Article: Effective context engineering for AI agents (Anthropic)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source for lesson 1. Use for: context rot, just-in-time retrieval, compaction, note-taking.
- [Docs: Context windows (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Use for: what counts toward one provider's window, overflow behavior.
- [Docs: Using the Messages API](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  Use for: a stateless API and sending history.
- [Docs: Glossary](https://platform.claude.com/docs/en/about-claude/glossary)
  Use for: definition of tokens.
- [Docs: Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
  Use for: how input, output and cached tokens are billed. Prices change; re-check.
- [Docs: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
  Use for: what must match for a cache hit.
- [Docs: Memory overview (LangChain)](https://docs.langchain.com/oss/python/concepts/memory)
  Use for: short-term versus long-term memory.
- [Article: Contextual Retrieval (Anthropic)](https://www.anthropic.com/engineering/contextual-retrieval)
  Use for: chunking, keyword and embedding search, when to send a whole knowledge base.

## Wisdom (Communities)

- [LangChain Forum thread: memory across threads](https://forum.langchain.com/t/skills-and-memory-persistance-across-threads/2987)
  One framework's forum. Use for: seeing real cross-session memory problems.
- Local: the senior design team's design reviews.
  Use for: defending memory and retrieval choices.

## Gaps

- No well-vetted, framework-neutral community for agent design has been found yet.
