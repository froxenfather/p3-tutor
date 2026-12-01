# Agent Architecture Resources

## Knowledge

- [Effective context engineering for AI agents (Anthropic)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context rot, compaction, tool result clearing, note-taking, just-in-time retrieval. Primary source for O3.
- [Context windows (Claude docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, how history accumulates, overflow. Use for: limits.
- [Contextual retrieval (Anthropic, 2024)](https://www.anthropic.com/engineering/contextual-retrieval)
  Chunking, embeddings, keyword search, retrieval failures. Use for: manual search. Its size figures are dated.
- [Memory tool (Claude docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  File-based memory run by the application. Use for: between-session design.
- [Pricing (Claude docs)](https://platform.claude.com/docs/en/about-claude/pricing)
  Token and cache prices. Use for: budget estimates; check current figures.
- [Glossary (Claude docs)](https://platform.claude.com/docs/en/about-claude/glossary)
  Definitions of token and context window.
- [Reducing latency (Claude docs)](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-latency)
  Token counts and response speed.

## Wisdom (Communities)

- [Hugging Face Forums, beginners](https://discuss.huggingface.co/c/beginners/5)
  General beginner forum. Use for: critique of a design sketch.
