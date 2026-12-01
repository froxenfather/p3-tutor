# Agent architecture Resources

## Knowledge

- [Effective context engineering for AI agents (Anthropic, 2025)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source for lesson 1: context as a limited budget, compaction, notes, just-in-time retrieval. Use for: O3.
- [Context windows (API docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, context rot, behaviour at the limit. Use for: window limits.
- [Using the Messages API](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  The API is stateless by default; full history is resent. Use for: memory between steps.
- [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
  Cache rules, lifetime, price multipliers. Use for: budget.
- [Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
  Input and output billed per token. Use for: cost estimates.
- [Glossary](https://platform.claude.com/docs/en/about-claude/glossary)
  Definitions of token, latency, context window.
- [Contextual Retrieval (Anthropic, 2024)](https://www.anthropic.com/engineering/contextual-retrieval)
  Chunking, embeddings, BM25, when to skip retrieval. Use for: finding manual pages.

## Wisdom (Communities)

- [Letta community forum](https://forum.letta.com/t/welcome-to-the-letta-community-forum/23)
  Developers of agents with memory; tied to one framework. Use for: feedback on memory designs.
