# Agent architecture Resources

## Knowledge

- [Effective context engineering for AI agents (Anthropic)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source for O3: context limits, context rot, compaction, note-taking, just-in-time retrieval. Use for: design trade-offs.
- [Context windows (Claude API docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window and what happens at the limit. Use for: limits.
- [Prompt caching (Claude API docs)](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
  Prefix rule, price multipliers, lifetime. Use for: cost estimates (one provider; check current figures).
- [Pricing (Claude API docs)](https://platform.claude.com/docs/en/about-claude/pricing)
  Separate input and output prices. Use for: cost estimates.
- [Glossary (Claude API docs)](https://platform.claude.com/docs/en/about-claude/glossary)
  Definitions of token and context window.
- [Memory tool (Claude API docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  File-based memory run by the application, with safeguards. Use for: saving between sessions.
- [Contextual retrieval (Anthropic)](https://www.anthropic.com/engineering/contextual-retrieval)
  RAG pipeline, BM25 and embeddings, reranking. Use for: searching the manuals.

## Wisdom (Communities)

- [Hugging Face Forums: memory systems for long-running agents](https://discuss.huggingface.co/t/how-do-you-design-memory-systems-for-long-running-ai-agents/175584)
  Beginners thread; seen only as a search snippet. Use for: critique of a memory plan.
