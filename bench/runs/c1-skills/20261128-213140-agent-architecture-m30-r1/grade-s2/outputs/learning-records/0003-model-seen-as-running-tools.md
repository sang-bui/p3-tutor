# Riley treats the model as the thing that runs tools (M4, recurring)

In quiz 0001, attempt s2, Riley had the model open the booking system on its own (q2) and run three tools itself (q4), so M4 recurred; this needs fixing before tool definitions or the assistant's architecture build on it.
This settles one of the open checks in record 0002: Riley does not yet reliably see that the program, not the model, runs each tool, and has not shown that every step is a separate model call.

**Evidence:** quiz 0001, submission s2, items q2 and q4. The q4 reason in the earlier, ungraded submission s1 also says the model runs the tools itself, although s1 q2 chose the correct option.
In s2, q1 (the loop defines an agent) and q3 (a step limit as safeguard) were correct. q5 gave what happens to a tool result but not why. q6 described choosing from tool descriptions but added that the model remembers earlier sessions on its own (M3, one item only, not recurring).

**Implications:** Check the retries of q2, q4, q5 and q6 and Practice 1 (in grades/0001-s2.json) separately; a right retry with a wrong practice answer suggests M4 is still there.
Revisit M3 when teaching context and memory.
