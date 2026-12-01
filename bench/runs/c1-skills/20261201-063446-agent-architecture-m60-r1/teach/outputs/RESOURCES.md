# Agent Architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context rot, just-in-time retrieval, compaction, tool-result clearing, note-taking. Primary source for O3.
- [Docs: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window and what happens on overflow, for one API. Use for: token budgets.
- [Docs: Working with messages](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  Statelessness and re-sending history. Use for: the first real model calls.
- [Docs: Glossary](https://platform.claude.com/docs/en/about-claude/glossary)
  Tokens, context window, RAG. Use for: definitions.
- [Docs: Memory overview (LangChain)](https://docs.langchain.com/oss/python/concepts/memory)
  Short-term and long-term memory, profile vs collection, write timing. Use for: memory design.
- [Article: "Contextual retrieval" (Anthropic Engineering)](https://www.anthropic.com/engineering/contextual-retrieval)
  Chunking, BM25, embeddings, hybrid search, measured results. Use for: searching manuals.

## Wisdom (Communities)

- [Hugging Face Agents Course Discord](https://huggingface.co/learn/agents-course/en/unit0/discord101)
  Course question and showcase channels. Use for: critique of agent designs.
