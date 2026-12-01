# Riley recalls the loop, but who runs the tools and what stops it are not secure

From memory, Riley identified the loop, the model's tool request, and the return of the result into the model's next input, but then explained that the model runs each tool itself (M4) and chose to let a stuck agent keep running (M6).
Both need fixing before building on the loop, since they decide what the team's program must control and what a request can cost.

**Evidence:** quiz 0001, submission s2: q1, q2 and q5 correct; q4 reasoning shows M4 despite the right count; q3 shows M6; q6 partial, relying on the tool's name alone.

**Implications:** Have Riley trace a request labelling each step as model or program, with its stopping conditions, and write one full tool definition.
Record 0002 mentions a limit ending the loop, but Riley has not yet shown applying that to a stuck agent.
