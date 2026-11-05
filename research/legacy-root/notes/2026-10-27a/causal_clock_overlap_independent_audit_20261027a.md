# Independent reconstruction of the causal one-jump overlap lemma

Date: 2026-10-27. Reviewer: /root/viscosity_approximation.
Reviewed source: causal_clock_one_jump_overlap_20261027a.md,
frozen blob a814b5760e8f238884ed2adca0b676dfc19fa492.

Verdict: NO_GAP_FOUND in CJO1--CJO4, in the stated one-dimensional
finite-branch scope. No all-scale occupation overlap follows here.

I read the complete source and independently checked its branch
matching, common-range substitution, all numerical constants, and
the stated multiplicity and causality limitations. The author sent
the candidate for review; the earlier BCR/CSO interfaces and their
motivation were shared team context.

## Checks

1. Equating the two branch positions gives exactly
z_bc(s)=(Delta+tau h(b-c))/s-h(b-c).
The assumption tau|h|<=Delta/2 makes every numerator positive and
at most 3Delta/2. Thus every inverse Jacobian is at least
2s_0^2/(3Delta). At each endpoint the shift differs from Delta/s
by at most |h|, so the SAME interval J lies in every branch image.

2. Each branch has spatial slope -s. The total image densities are
c_0 n_i/s with n_i<=2, giving min(n_0,n_1)>=n_0n_1/2.
Changing receiving x back to the first initial velocity cancels s.
After changing s separately to the common shift z, the four
partition products sum exactly to 1_I(v)1_I(v-z).
The imposed interval length gives overlap at least L/2.
The constants multiply to c_0 Ls_0^2|J|/(6Delta); the mark
restriction supplies the second displayed bound.

3. The same computation for many branches gives
eta=2b_0/s_0+2a and the common interval J_*.
The density-to-common-mass conversion alone spends the maximal
multiplicity M. The weighted product identity spends no M:
s p_0p_1 dx becomes c_0^2 times the initial-velocity branch
intersection. The resulting lower constant in CJO3.3 is correct.

4. The last sufficient truncation criterion is correctly weighted:
if the weighted product tail above q=p_0+p_1>K is below half its
lower bound B, then s p_0p_1<=s_1 K min(p_0,p_1) on q<=K,
and integrated common mass is at least B/(2s_1K).

The acceptance partitions must be independent of the later
observation time, as stipulated. Branch-dependent survival gates
or proposals occurring inside the observation interval would
prevent the partition cancellation unless separately handled.
Small total jump variation controls the common shift range but
does not bound multiplicity. The source explicitly preserves
all of these obligations and makes no unsupported density bound.

