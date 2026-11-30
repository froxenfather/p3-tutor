# Review record: lesson 0001 (O3)

One pass by `teach-reviewer`; no second review.

1. Coverage: added attention budget, rough tokens per page, caching terms with a calculation, embedding model and vector database, BM25, retrieval running costs, cause of slower exploration, memory search and selective loading, clearing/compaction/note mechanics, profile and collection trade-offs, delete (as a coding task), where the analogy breaks.
   Not added: a characters-per-token figure, because no source read this session gives one; tokens per page is used instead.
   Embedding similarity scoring is described only as "most similar"; the metric is beyond this objective.
2. Connection: added recommendations for compaction and for just-in-time retrieval, and cost estimates in both memory plans.
3. Facts: added cache write multipliers and expiry, the 30% tokenizer caveat, and the error-prone profile point.
4. Practice: parallel options on the window check; gated text box for the summary; lower gate for numeric answers; fresh "Sort it" cases; faded retrieval cost and delete-code tasks; quiz 0002 and key created.
   Quiz 0001 overlap (g): its attempts are already recorded; to be kept in mind when grading, and later answers on those ideas do not count as independent recall.
5. Length: section labels now total 30 minutes; retrieval split in two; a check added after memory scopes.
6. Fit: goal line added to the window section; second warm-up question on the agent loop.

While writing the final file, a few sentences were also tightened beyond the findings (knowledge versus context in the summary, the two-call assumption in the worked cost, when clearing needs no model call).

The final changes were not re-reviewed.
The word count and length estimate were not measured by script.
The draft in `drafts/` predates those last wording changes.
