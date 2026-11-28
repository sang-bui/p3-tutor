---
status: active
---

# Misconception to work on: Riley has the model running tools itself (M4)

In quiz 0001, submission s1, Riley identified the agent loop and the need for a step limit, but had the model reading the booking system itself and running three tools itself before answering.
This should be checked and fixed before building on tool calls or estimating cost per request.

**Evidence:** quiz 0001, submission s1: q2 (chose a) and q4 ("1. The model gets the question once, then it runs the 3 tools itself and answers"). q1 and q3 were correct. In q5 Riley said the result goes back to the model, without saying why.

**Implications:** s1 is the earlier of two attempts, and s2 is not graded yet, so it may not show where Riley is now. Practise separating model actions from program actions and counting model calls. When teaching memory, also address M3: in q6 Riley said the model remembers its tool choices from earlier sessions on its own.
