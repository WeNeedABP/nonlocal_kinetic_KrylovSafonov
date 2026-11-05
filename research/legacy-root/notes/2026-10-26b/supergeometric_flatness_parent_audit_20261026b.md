# Parent reconstruction of supergeometric flatness comparison

CANDIDATE_VERSION: supergeometric_flatness_20261026b_flatness.md,
Git blob d7d4a839e2055e64108eedf160d16ddecf308887.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: `/root/alternative_analysis` read the
complete candidate and the complete `steering_classical_interface_20261026.md`
(SCI), blob 764547c3adad09528467d3acd4cd30ac93844a29. The candidate author is
a separate child agent. The reviewer suggested the fixed gamma choice and
requested attention to cutoff order before reading the finished proof; this
is a separate parent reconstruction with shared discussion, not a blinded
audit, expert certification, or formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: the complete SGF1--SGF6 auxiliary theorem,
including all dimensions, essential norms, short original-approximating-law
comparison, finite iteration, double-logarithmic derivative dependence,
time increments, compactness and the derivative-complexity consequence.
The extra uniform velocity-fiber flatness hypothesis is assumed. Neither
that hypothesis nor the unrestricted target is established.

VERDICT: NO_GAP_FOUND in the stated auxiliary scope.

## Most fragile step reconstructed

For two points with separation at most R, delta=4R and velocities
v_0=(x_0-x_1)/(8R), v_1=-v_0 make both deterministic backward endpoints
equal the midpoint. These velocities have norm at most 1/8. On the two
small-flight events with a=R^(1/(2sigma)), both terminal velocities remain
inside B_(3/4) and the endpoints belong to the common ball of radius
4R^(1+1/(2sigma)). The bad probability is at most

    C delta a^-sigma = C R^(1/2).

Stopping individually on each velocity departure causes the bad terminal
times to differ; this is harmless because their contribution uses only the
bound 2M. On the good event both stops equal delta, so the retained spatial
oscillation is at one identical physical time. No terminal TV comparison
or spatial continuity of the coefficient is inserted.

The two initial and two terminal velocity replacements cost at most
4epsilon. The two original stopped Dynkin drifts cost at most
2(H+e_f(zeta))delta. Thus the deterministic one-step inequality is exactly

    gap <= oscillation_on_next_ball +4epsilon
                +C M R^(1/2)+8(H+e_f(zeta))R.

The consistency cutoff can be removed for this fixed comparison, or after
any prescribed finite number of comparisons. The right-hand spatial
oscillation concerns the original fixed function and has no cutoff
dependence. This rules out the potential circular requirement of a
uniform Hessian bound in the final constants.

## Source and hypothesis checks

1. SCI constructs the full lambda-stable baseline plus finite residual
   proposals. Conditioning on the last PROPOSED jump gives source
   occupation absolute continuity. The candidate correctly invokes this
   for the essential source bound and exterior clipping, not an unproved
   limiting rough-process existence theorem.
2. SCI's exact separated receiving-value exit correction gives the actual
   L_zeta f drift. In particular, no fixed O(M) tail source contaminates
   the short-flight comparison. Exit overshoots are retained and bounded.
3. The maximal velocity estimate requires no first moment of the full
   stable tail. Count jumps exceeding a/4 and use L2 only for the remaining
   compensated martingale. Increment evenness cancels the small-jump
   drift, uniformly for every admitted microscopic cutoff.
4. R_(j+1)=8R_j^q with q=1+1/(2sigma), and 8R_*^(q-1)<=1/2, gives
   sum R_j<=2R_0. Chosen spatial extrema stay in B_(5/8), all alive
   comparison positions remain inside a larger fixed subset of B_(3/4),
   and all comparison times exceed 1/4. The individual derivative D_b is
   used only at the final deterministic pair.
5. With A=8^(1/(q-1)), direct induction gives
   R_n=A^-1(A R_0)^(q^n). Solving D_b R_n<=epsilon therefore takes at most
   C[1+log log(e^e+D_b/epsilon)] stages. The failure/source error sum is
   bounded by C(M+H)R_0^(1/2), while the resetting cost is 4n epsilon.
6. The time comparison starts at velocity zero, stops at a fixed small
   velocity radius and uses the already proved same-time spatial estimate
   on its endpoint ball. Its source/failure costs are O((M+H)h), so the
   final exponent 1/2 is valid after the time/spatial triangle inequality.
7. In the compactness statement, epsilon log log(1/epsilon) tends to zero;
   hence the stated condition involving D_b without the division by epsilon
   is enough. A fixed positive gap at a sufficiently small radius forces
   the advertised doubly exponential lower bound on D_b.

## Issues and limitations

No correction is required for the frozen statement. The phrase "original
law" is understood throughout as the explicitly written original-kernel
approximating law, followed by its individual-test consistency limit; it
does not assert that a law for every raw measurable generator was built.
The spatial exponent is weaker than the earlier ADF exponent, while the
derivative dependence is substantially improved. Neither theorem uniformly
dominates the other in every parameter regime.

The infinite-stage resetting cost remains unsummed. The proof does not
exclude doubly exponential derivative growth, and classical regularity
alone supplies no bound on that growth. These are mathematical limitations,
not an audit gap in the scoped result.

## Separately reconstructed recurrence diagnostic

The reviewer also read the complete
`supergeometric_recursion_sharpness_20261026b_flatness.md`, Git blob
67bb7c398ebca6ca8c08173a4da4659de94f013b. Its abstract construction is valid:
the logarithmic branch has derivative
epsilon/[(log q)u log(1/u)] and nonpositive second derivative on u<=e^-1;
at the linear/logarithmic join its derivative decreases because L log q>=1.
Saturation only decreases the derivative. Splitting s=log(1/u) at L and
L/q proves the recurrence loss at most 2epsilon. Choosing L=q^(1/epsilon)
gives unit macroscopic value and the stated doubly exponential Lipschitz
constant. Verdict: NO_GAP_FOUND for this abstract modulus diagnostic.
It is not a PDE construction and does not refute derivative-free flatness.
