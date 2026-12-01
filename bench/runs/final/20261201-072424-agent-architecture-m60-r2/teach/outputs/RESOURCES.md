# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Vendor practitioner guidance on context rot, compaction, notes and just-in-time retrieval. Primary source for O3.
- [Docs: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, overflow, caching and window space.
- [Docs: Messages API guide](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  Statelessness and resending history. Use for: first code calling a model.
- [Docs: Glossary](https://platform.claude.com/docs/en/about-claude/glossary)
  Token, context window, RAG, latency.
- [Docs: Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
  Per-token input and output prices; check before budgeting.
- [Docs: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
  Prefix matching, lifetimes, cache prices.
- [Docs: Rate limits](https://platform.claude.com/docs/en/api/rate-limits)
  Per-minute request and token limits (seen in search results; page not opened).
- [Docs: Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  File-based memory run by your application; safety cautions.
- [Docs: LangChain memory concepts](https://docs.langchain.com/oss/python/concepts/memory)
  Short-term and long-term memory; when to write.
- [Article: "Contextual Retrieval" (Anthropic)](https://www.anthropic.com/engineering/contextual-retrieval)
  Chunking, BM25, embeddings, hybrid search, reranking, measured failure rates.
- [Docs: Hybrid search ranking (Microsoft)](https://learn.microsoft.com/en-us/azure/search/hybrid-search-ranking)
  Reciprocal rank fusion (read through search results).
- [Paper: Liu et al., "Lost in the Middle", TACL 2024](https://aclanthology.org/2024.tacl-1.9/)
  Position effects in long inputs (abstract read).

## Wisdom (Communities)

- [Hugging Face forums, Intermediate](https://discuss.huggingface.co/c/intermediate/6)
  Agent design threads. Use for: critique of the context and memory plan.
