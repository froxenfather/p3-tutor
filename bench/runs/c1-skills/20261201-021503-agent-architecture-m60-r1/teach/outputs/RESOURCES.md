# Agent architecture Resources

## Knowledge

- [Anthropic: Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source for O3: context rot, just-in-time retrieval, compaction, note-taking, sub-agents.
- [Context windows (Claude documentation)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window and what happens when it is exceeded.
- [Glossary (Claude documentation)](https://platform.claude.com/docs/en/about-claude/glossary)
  Definitions of token and context window.
- [Working with messages (Claude documentation)](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  Stateless API and resending history; use when Riley first calls a model from code.
- [Conversation state (OpenAI documentation; seen via search summary)](https://developers.openai.com/api/docs/guides/conversation-state)
  Server-held history and how it is billed.
- [LangChain: Memory concepts](https://docs.langchain.com/oss/python/concepts/memory)
  Short- and long-term memory, memory types, profile vs collection, when to write.
- [Anthropic: Contextual retrieval](https://www.anthropic.com/engineering/contextual-retrieval)
  Chunking, embeddings, BM25, hybrid search, measured retrieval failures.
- [Liu et al.: Lost in the Middle (TACL 2024; abstract read)](https://aclanthology.org/2024.tacl-1.9/)
  Position effects in long inputs.

## Wisdom (Communities)

- [Hugging Face Forums](https://discuss.huggingface.co/)
  Has a Beginners area. Use for: critique of memory and retrieval designs.
