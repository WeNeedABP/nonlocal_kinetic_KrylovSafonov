# Whole review of localized reciprocal pair potentials

Reviewer: `/root/kinetic_abp`, 2026-10-25.

**Verdict: NO_GAP_FOUND for LPP1--LPP2 in their stated auxiliary scope.**
The finite-scale identities and bounds are exact; no favorable angular
inequality, density theorem, or target Holder estimate follows from them.

Frozen source read completely: `localized_pair_potential_20261025.md`,
`883021ce2518591c759ab96b9a166423594ffaed`.
The reviewer did not author the source and reconstructed its displayed
calculations directly. This is a project-agent written review, not an
external or formal certificate.

Write b=1+sigma and c=b(2a-1), so beta+c>3. The primitive difference
is bounded by `(R/r)^b` for r>=R and `(r/R)^c` for r<=R, with
`R=(|D|/L)^(1/b)`. Only r<=C|A| contributes to the high-pass quotient.
When |A|<=R, geometric summation is dominated by r comparable to |A|
and gives `R^(beta-k) z^(beta+c-k)` for k=0,1,2,3. When |A|>=R,
the portion r<=R is dominated by r comparable to R, while the portion
R<r<=C|A| is also dominated by its lower end because
`p-b=beta-sigma<0`. The transition derivatives at r comparable to |A|
obey the same bound. This gives `R^(beta-k) z^(-1-k)` on the large-z
side, uniformly in the finite set of scales.

Transport differentiates the primitive difference and cancels the
reciprocal A exactly. Reindexing yields the displayed adjacent-scale
coefficient. Where both cutoffs are one it is positive; a negative
part can occur only at the scale-comparable high-pass collar. No
nonnegative transport statement is incorrectly inferred for that collar.

For |A|<=R, oddness makes the centered velocity difference zero at
A=0. Holding the actual base kernel fixed, its derivative is bounded
by `C R^(beta-3)|w|^2` for |w|<=R and `C R^(beta-1)` outside.
Integration and then multiplication by |A| gives precisely
`C R^(beta-sigma) z`. This uses no coefficient derivative.

For |A|>=R, the inner increment integral uses
`|H''|<=C R^(beta+1)|A|^(-3)` and gives
`C R^(beta+1)|A|^(-1-sigma)`. In the outer integral, the receiving
range R<|u|<C|A| has `|H(u)|<=C R^(beta+1)/|u|`; its absolute
integral is logarithmic. The smaller receiving region, farther
receivers, and subtracted base term have the same bound without the
logarithm. Thus the second line of LPP1.4 has the correct power and
retains the necessary logarithm. At D=0 the primitive difference
vanishes identically, including its velocity collision term.

For every finite scale interval the test, transport derivative, and
velocity generator are bounded. Thus ordinary stopped actual-pair
Dynkin applies under the cited pure-jump semimartingale hypotheses;
the uniform pointwise estimates do not silently require a limiting
unbounded test or finite large-jump velocity moments.

For LPP2, stable scaling gives A_t in law t^(1/sigma)A_1 and
D_t in law t^(1+1/sigma)D_1 jointly. The stated kinetic radius
therefore scales as t^(1/sigma). Since its time-one value is finite
almost surely, a bounded-radius event has positive probability,
which proves the lower bound c/t for the negative moment. Tonelli
then gives the divergent time integral from zero.

A uniformly bounded globally Dynkin-admissible family satisfying
LPP2.3 would bound the expected truncated occupation cost by
`(2C_0+C_1T)/c`. Monotone convergence contradicts that divergence.
The same sign-reversed argument covers the stated bounded
supermartingale-potential version. This is an obstruction at the
zero-time kinetic diagonal, not a no-go theorem for a positive-time
population estimate or for all possible angular costs.
