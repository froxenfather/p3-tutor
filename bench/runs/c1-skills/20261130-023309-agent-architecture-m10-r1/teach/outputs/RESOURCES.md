# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic)](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source for O3. Use for: context limits, context rot, compaction, notes, just-in-time retrieval.
- [Docs: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Use for: what counts toward the window and what happens when it overflows.
- [Docs: Working with the Messages API](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  Use for: a concrete example of a stateless API where the caller resends history.
- [Docs: Glossary](https://platform.claude.com/docs/en/about-claude/glossary)
  Use for: definitions of token, context window and RAG.
- [Docs: Memory overview (LangChain)](https://docs.langchain.com/oss/python/concepts/memory)
  Use for: short-term versus long-term memory and handling long histories.
- [Paper: Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (Lewis et al., 2020)](https://arxiv.org/abs/2005.11401)
  Use for: the origin of RAG. Research depth beyond what the mission needs.

## Wisdom (Communities)

- [Hugging Face Agents Course Discord](https://huggingface.co/learn/agents-course/en/unit0/discord101)
  Use for: critique of agent designs and questions while building.
