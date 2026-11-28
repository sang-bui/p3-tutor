# Riley showed the belief that the model runs tools itself (M4)

On quiz 0001's first attempt, Riley had the model open the booking system itself, and counted one model call because it "runs the 3 tools itself and answers".
Riley recognizes the loop (q1), but not yet the split between the model, which requests a tool, and the program, which runs it and calls the model again; this matters for designing the makerspace assistant and estimating its cost per request.

**Evidence:** quiz 0001, submission s1, items q2 and q4.
In q5, Riley did say the result is sent back to the model, but gave no reason.

**Implications:** Revisit this with a trace that labels each step "model" or "program" and counts the model calls, before building on it for cost.
This record reflects s1 only; the later attempt, s2, has not been graded.
