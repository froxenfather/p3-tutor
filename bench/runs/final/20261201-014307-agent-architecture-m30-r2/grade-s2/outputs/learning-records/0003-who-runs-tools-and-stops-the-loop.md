# Who runs the tools and what stops the loop are not yet secure

Riley correctly identified the agent loop, the tool request as the model's output, and why a tool result goes back to the model, but still explained a call count by saying the model runs one tool itself per call (M4), and chose to let a repeating agent run longer instead of adding a stopping condition (M6).
Before building on the loop, have Riley separate the model's work from the program's and write the loop's stopping conditions.

**Evidence:** quiz 0001, submission s2: q1, q2 and q5 correct; q4 partial (M4); q3 wrong (M6); q6 partial (relied on the tool's name alone).

**Implications:** The correct choice on q2 does not show that M4 is gone.
Record 0002 mentions a limit ending the loop, but q3 shows Riley does not yet apply that to a stuck agent.
Tool descriptions also need practice, since writing one is a mission goal.
