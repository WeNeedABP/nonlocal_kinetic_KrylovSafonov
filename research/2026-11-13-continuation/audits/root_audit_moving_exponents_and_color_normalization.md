# Root audit: moving-exponent work and color normalization

Date: 2026-11-13 UTC. Auditor: /root.
Candidate: MEP, `notes/moving_exponents_bounded_reference_and_color_normalization.md`,
blob `f07b20f1601eb1c16b4839ee709553842a239aad`.
Verdict: **NO_GAP_FOUND in the displayed parameter and normalization calculations.**
No heterogeneous-current inequality is certified.

Read the candidate in full, and checked its BRP input directly against
`eac97c5503aef4ae3a4c8e34e9c179c865c9896e`.
The original NPD, LFB, BRCI and TBC interfaces remain the stated inputs.

The perspective identity for C^2 P^(gamma-2)Q^(1-gamma) is correct.
The two-variable Hessian determinant has the factor
2(2-gamma)(gamma-1); perspective in Q proves joint convexity.
Holding P,C,Q fixed, its complete exponent derivative is the potential
times log(P/Q). On Q/P>=1, P log(Q/P)<=Q, and on c<=Q/P<=1
the logarithm and negative power are bounded. Equal finite masses
therefore pay its absolute parameter work uniformly as gamma tends
to one. Integration of the stated amplification against
epsilon(1+z)^(-2) gives exactly
epsilon/[(1-kappa)(1+z0)]. No infinite unnormalized mark integration
is inferred from the probability-mark version.

The self-containing reference makes the relative density power
automatically bounded between M and c^(-delta)M, by Jensen and its
pointwise upper bound. This is not an occupation estimate.

For the normalized color deficit, the integral representation of
h_delta and its differentiated representation are exact. They give
uniform convergence to binary Shannon entropy, a bounded derivative,
and 2u(1-u)<=h_delta<=log 2 for delta<=1. Differentiating the
normalization contributes -N_delta/delta in raw variables; it
cancels the apparent singular logarithmic terms. The one-sided
parameter bound follows because both terms are nonpositive at Q/P>=1.
The sign under increasing native tau is as stated.

For the coarse lower bound, Jensen under the probability
P u(1-u)/B uses mean Q/P at most M/(4B), yielding
2B(4B/M)^delta. Thus the unnormalized color deficit has a
delta-sized coarse face. Its physical currents and supporting-plane
defects are exactly delta times those of the normalized potential,
so an asserted delta factor cannot survive normalization by itself.
The raw gradients tend to the Shannon gradients, not to zero.
The candidate correctly does not assign joint concavity to this
three-variable normalized deficit.

For the alternative BRP family, substitution p=1-delta, a=1 into
BRP's threshold gives 2c delta/[1+delta(1-2c)]. The chosen c delta/2
has a uniform strict margin. The bounds 3/4<=f_delta<=5/4, positivity
and the CP upper bound of its explicit parameter derivative follow
directly. The fine estimate uses
sup_(0<=x<=1/4)(x^(1-delta)-x)<=C delta and BRP's exact color-mix
identity. At delta=0 the functional is the original Brier functional
times (1-eta)^2 plus a conserved mass term. At a fixed positive copy
floor and fixed color regularizer, raw derivative convergence and
the TBC domination therefore give its stated retained-half current
limit. There is no automatic vanishing coefficient-current factor.

The result pays exponent variation but leaves the signed physical
current unproved. Its normalization limitation is an algebraic
limitation of this proposal, not a counterexample to the target.
