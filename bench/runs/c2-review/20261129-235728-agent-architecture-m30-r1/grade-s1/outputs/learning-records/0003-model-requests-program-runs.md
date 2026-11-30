# The loop is recognised, but who runs the tools and what persists are not yet clear

On quiz 0001 (first attempt) Riley identified the agent loop and a step limit as a safeguard, but had the model act on its own: opening the booking system and running three tools inside one call (M4), and remembering earlier tool choices across sessions (M3).
Fix M4 before building on the loop, since call counts drive cost; use M3 as the entry point to context and memory.

**Evidence:** quiz 0001, submission s1: q1 and q3 correct (letters only, no reasoning shown); q2 and q4 wrong (M4); q6 partial (M3); q5 partial (said the result goes back to the model, gave no reason).

**Implications:** Record 0002's open question (the program runs each tool, and every step is a separate model call) is not shown by this attempt. Submission s2, a later attempt, is still ungraded, so check it before deciding whether these persist.
