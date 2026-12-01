# The loop is recalled from memory; who runs tools and what stops the loop are still open

Four days after the session, Riley identified the loop as what makes an agent, chose the tool request as the model's output, and explained that the result goes back into the model's input so it can decide what to do next.
Still open are M4 (the q4 reason says the model runs one tool per call), M6 (expects a stuck agent to succeed if left running) and an incomplete account of tool choice (by name only), so revisit these before building on them.

**Evidence:** quiz 0001, submission s2: q1, q2 and q5 correct; q3 wrong; q4 and q6 partial.

**Implications:** Have Riley label each step of a trace "model" or "program" and state the stopping condition before starting context and memory.
