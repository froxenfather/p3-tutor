# Riley has the loop's shape, but who runs the tools and why it must stop are not secure

Riley identified the agent loop and the model's tool request, and explained that a tool result goes into the model's next input so the model can decide what to do next.
Their reasoning on q4 shows M4 (the model runs tools itself) despite the correct choice on q2, their q3 choice shows M6 (no stopping condition needed), and on q6 they named only the tool's name as the basis for choosing a tool.

**Evidence:** quiz 0001, submission s2: q1, q2, q5 correct; q4, q6 partial; q3 wrong.

**Implications:** Before context and memory, have Riley trace a request labeling each step MODEL or PROGRAM, with a step limit, and write one tool description.
