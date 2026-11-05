# Whole review of relative-density coherence transport

Reviewer: `/root/kinetic_abp`, 2026-10-25.

**Verdict: NO_GAP_FOUND for RCT1--RCT4 in their smooth conservative
finite-moment auxiliary scope.** No signed transport closure or uniform
Lq conclusion is established.

Frozen source read completely:
`relative_coherence_transport_20261025.md`,
`1ebc24e35dc90dba8b2d7ac8c04f4414f7a65921`.
The reviewer authored the relative-secant subtraction cited by RCT,
but not the local-coherence derivation or circulation diagnostic.
This dependence and prior discussion are disclosed; the following
calculations were reconstructed independently from the displayed formulas.

For RCT1, write A=Phi(m)/m^2. Differentiating A B under transport gives
`A'[-b m_x-m b_x]B-A b B_x-2A K_psi`, where K_psi is the stated
velocity-centered transport integral. Integrating the B_x term cancels
all b m_x terms and leaves `(A-mA')B b_x-2A K_psi`. Since
`(A-mA')B=(3Phi-mPhi')J`, the first formula is exact. Replacing psi
by 1-zeta and using `K_1=m^2b_x` gives the complementary coefficient
Phi-mPhi'. Collisions preserve m, so the one-sided NDP coercivity
may be multiplied by any nonnegative Phi, as stated.

For Phi=m^q-H^(q-1)m, direct differentiation gives exactly
`Phi-mPhi'=-(q-1)m^q` and
`3Phi-mPhi'=2Phi-(q-1)m^q`. On a bounded density-ratio slab,
`Phi/m^q=1-(H/m)^(q-1)` is of size C_K(q-1), so both coefficient
bounds hold. For the positive threshold Phi=m(m^epsilon-H^epsilon)_+,
the same formulas hold a.e. with the high-density indicator. Phi is
continuous and locally Lipschitz; only first-order chain rules are
used. Thus there is no omitted level-boundary delta. In this
conservative setting the actual m equation is its transport equation,
and derivatives of m vanish a.e. on a positive-measure level set.
The formula for a time-dependent H also has the correct coefficient
`-epsilon H^(epsilon-1)H' integral_(m>H) mJ` after division by r^sigma.

For the circulation formula, put
`K=int int psi(v-w)(v-w) pi_x(dv)pi(dw)` and use

\[
 \iint\psi(v-w)v\,\pi_x(dv)\pi(dw)
       =\tfrac12(M_\psi)_x+\tfrac12 K,
 \qquad J_x=2\iint\psi(v-w)\pi_x(dv)\pi(dw).
\]

Substitution into RCT1 at Phi=m and integration by parts gives exactly
`integral m[Jb_x-K]+integral m_x(bJ-M_psi)`. No density-gradient
term is missing. For the three separated atoms, K vanishes and
`b=2-2p_0-p_1`; hence

\[
 dJ\wedge db=2(3p_1-1)dp_0\wedge dp_1.
\]

Integration over the positively oriented circular loop gives
`2(3P_1-1)pi a^2`. Reversing orientation reverses its sign. This is
an instantaneous transport diagnostic, with neither a target solution
nor a counterexample to the desired regularity asserted.

Finally expand the SBN combined brace about the spatial midpoint.
The endpoint densities differ from the secant mean by
`-/+ m_x ell/2`, while the mean velocity difference is b_x ell.
The limiting brace is therefore
`b_x-(m_x/(2m))(v+w-2b)`, symmetric in the two velocities.
Its product with the odd reciprocal has zero same-base average.
The same-base collision average vanishes by exchanging the two copies.
For fixed smooth fields and fixed r the corresponding localized
integrals vanish as h tends to zero, whereas the outer cutoff
converges to the fine diagonal source because its one-sided cutoff
derivative has integral one. This verifies the stated small-h
diagnostic, without asserting any uniform rate as the source
smoothing or velocity scale also tends to zero.

The positive threshold removes the need to move spatial boundaries
for this particular local functional. It does not make its coefficient
small uniformly far above the threshold, and it does not cancel the
posterior circulation at every density. The source retains those
limitations correctly.
