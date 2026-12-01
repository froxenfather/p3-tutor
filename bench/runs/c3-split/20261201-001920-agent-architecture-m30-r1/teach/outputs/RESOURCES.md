# Agent architecture Resources

## Knowledge

- [Context windows (Anthropic docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What fills the window and what happens at the limit. Use for: primary reference on context limits.
- [Working with messages (Anthropic docs)](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  Stateless calls and multi-turn history. Use for: what is kept between steps.
- [Prompt caching (Anthropic docs)](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
  Cache pricing, lifetime and what breaks a cache hit. Use for: cost per request.
- [Memory tool (Anthropic docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  File-based memory run by your own program. Use for: memory between sessions.
- [Effective context engineering for AI agents (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context rot, compaction, note-taking, just-in-time retrieval. Use for: design choices about context.
- [Contextual retrieval (Anthropic Engineering)](https://www.anthropic.com/engineering/contextual-retrieval)
  Chunking, keyword (BM25) plus embedding search. Use for: finding the right manual page.

## Gaps

- No vendor-neutral textbook source yet; all current sources are from one provider.
- No community chosen yet for testing design decisions.
