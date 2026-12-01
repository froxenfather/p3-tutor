# Riley showed that they think the model runs tools itself

In quiz 0001, first attempt, Riley said the model reads the booking system on its own and answers a three-tool request in a single call (M4), so the high-level loop in record 0002 does not yet include who runs each tool or that each step is a separate model call.
Fix this before building on the loop, because tool definitions and cost per request both depend on it.

**Evidence:** quiz 0001, submission s1, items q2 and q4 (both wrong, M4). Items q1 and q3 (the loop and a step limit) were correct; q5 said the result goes back to the model but not why.

**Implications:** Have Riley trace a request with each event labelled model or program, and count the calls. Item q6 also claimed that the model remembers tool choices across sessions on its own (M3), which the context and memory material needs to address directly.
