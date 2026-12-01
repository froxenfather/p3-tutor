# Agent architecture Resources

## Knowledge

- [Anthropic: Effective context engineering for AI agents](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source for O3: context rot, compaction, tool result clearing, note-taking, just-in-time retrieval.
- [Claude docs: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window and what happens past it.
- [Claude docs: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
  Prefix matching, lifetime, price multipliers (check current figures).
- [Claude docs: Context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing)
  Clearing tool results and its effect on the cache.
- [Claude docs: Glossary](https://platform.claude.com/docs/en/resources/glossary)
  Tokens, context window, RAG, latency.
- [LangChain: Memory overview](https://docs.langchain.com/oss/python/concepts/memory)
  Short-term and long-term memory, memory types, when to write.
- [Anthropic: Contextual Retrieval](https://www.anthropic.com/engineering/contextual-retrieval)
  RAG pipeline, keyword and embedding search, reranking, when to skip RAG (2024).
- [Together docs: TTFT and TPS](https://docs.together.ai/learn/ttft-and-tps.md)
  Why prompt length and reply length affect latency.

## Wisdom (Communities)

- [Letta community forum](https://forum.letta.com/categories)
  Developer forum on agents with memory. Use for: critique of the memory and storage design.
