# Research: O3 context and memory

**Concepts**
- Token: a piece of text the model reads and writes. Limits and billing count tokens.
- Context window: everything in one request (system prompt, all messages, tool results, tool definitions) plus the output and any thinking. Haiku 5.5 has a 1M-token window, but prompts over 100,000 tokens cost more.
- Stateless calls: the Messages API keeps nothing between requests. The program resends the conversation each step.
- Memory between sessions: the program stores it (files or a database) and reads it back into context. The memory tool runs in your application.
- Retrieval: split manuals into chunks, search them (keyword and/or embeddings), and load only the matching chunks.

**Limits, causes, effects**
- Window size: caused by the model's design. Input alone over the limit returns a 400 "prompt is too long" error.
- Cost per step: caused by statelessness. Every step pays again for all earlier text, so cost grows with history.
- Prompt caching: cache reads cost 0.1x base input, writes 1.25x (5-minute lifetime). Caused by reuse of an identical prefix. Any change at or before the cache breakpoint (system prompt, tool definitions) breaks the hit. Cached tokens still fill the window.
- Quality: "context rot" means recall drops as tokens grow, caused by attention spread over more text.
- Compaction: a summary replaces older turns near the limit. It is lossy, so decisions and open issues must be kept explicitly.

**Misconceptions**
- The model remembers last session. It does not; your program must store and resend.
- A bigger window removes the need for retrieval. Cost and context rot still apply. Anthropic's retrieval article says a knowledge base under 200,000 tokens can go in the prompt; larger ones usually need RAG.
- A chunk alone keeps its meaning. Without the manual and section name, it can lose which machine or time period it covers.

**Sources (opened)**
- Primary: https://platform.claude.com/docs/en/build-with-claude/context-windows
- Stateless API and multi-turn: https://platform.claude.com/docs/en/build-with-claude/working-with-messages
- Prompt caching: https://platform.claude.com/docs/en/build-with-claude/prompt-caching
- Memory tool: https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool
- Context engineering (context rot, compaction, note-taking): https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Contextual retrieval (chunking, BM25 plus embeddings): https://www.anthropic.com/engineering/contextual-retrieval

No RESOURCES.md was present; sources were chosen from Anthropic's own docs.
