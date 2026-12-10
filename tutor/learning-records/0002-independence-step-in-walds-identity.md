# Can justify the independence step in Wald's identity

The learner explained that whether N ≥ n depends only on observations up to n-1, so with i.i.d. data z_n is independent of that indicator, giving E[z_n I_n] = E[z] P(N ≥ n). They proposed, but have not yet justified, that the sum of P(N ≥ n) equals E[N].

**Evidence:** reply in chat to the tutor's question on factoring the expectation.

In the next reply they justified the tail-sum identity themselves (exactly N indicators equal 1) and rearranged to E[N] = E[S_N]/E[z] for E[z] not zero.

**Implications:** Next: dividing by E[z] and approximating E[S_N] with the two boundaries, including when E[z] = 0.
