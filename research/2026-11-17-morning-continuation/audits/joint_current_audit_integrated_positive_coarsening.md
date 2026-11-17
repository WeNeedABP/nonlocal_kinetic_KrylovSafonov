# Independent audit of IPC27's integrated positive coarsening current

Date: 2026-11-17 UTC. Auditor: `/root/joint_current`.
Audited file: `notes/audit_pressure_integrated_positive_coarsening_current.md`.
Frozen version: IPC27 v1, `5f2eb46d920a092f5d9260846bff22c8633a1249`.

## Verdict

**NO_GAP_FOUND in the stated same-law auxiliary estimate and its scoped
consequences.** The proof gives an actual Student-plus-compact coarsening
bound. It does not identify that noise with a Student at the coarse width,
remove its scale loss, or contradict the complete PFF logarithmic budget.

## 1. Integrated derivative uses only an unconditional moment

I reconstructed the exact posterior derivative from the two actual copied
color continuity equations. With sign S and posterior r,

    r_t=-E[(S-r)v_e partial_y log k_epsilon |Y].

Integration against the SAME output density rho followed by Holder uses
`E|S-r(Y)|=E[1-r(Y)^2]=4B_epsilon` and `|S-r|<=2`. This proves IPC3 with
exponent theta=1-1/p and the unconditional p-th velocity moment. No
pointwise posterior-color moment, inverse color mass, or BAM dimension
margin enters. Integrating the outer convolution against the actual X
marginal gives rho again and proves IPC4.

The fixed-width admissibility explanation also checks: uniform tightness
of X on the compact time support supplies a denominator lower bound by a
Student profile. On every compact set of evaluation positions x, the
ratio `k_epsilon(y-x)/rho(t,y)` is then uniformly bounded in y,t. IPC3
justifies differentiating the outer convolution after localization.
This ratio is used for legitimacy, not hidden in the uniform estimate.

## 2. Convolve before taking the absolute value

For the compact positive even p0, K_delta is bounded, odd, compactly
supported in [-delta,delta], and has zero integral. Its derivative is
`delta_0-p_delta`, without a missing scaling factor. Its L1 norm is
O(delta), which proves the full primitive bound in IPC5.

For delta>=epsilon, on `|z|<=2delta` the convolution K_delta*k_epsilon
is bounded by a constant and
`k_epsilon(z)>=c epsilon^(beta-1)delta^(-beta)`. Their ratio is exactly
of order `epsilon (delta/epsilon)^beta`. Outside that region, subtract
k_epsilon(z) using integral K_delta=0; the derivative of the Student
profile costs `C/|z|` and the first absolute kernel moment is O(delta^2).
This gives O(delta), bounded by the preceding ratio because beta>1.

For the derivative kernel, use
`L'=k_epsilon-p_delta*k_epsilon`. On the inner region the second term
is at most C/delta, so division by the same lower profile costs
`(delta/epsilon)^(beta-1)`; the first term contributes only one.
On the outer region all shifts are comparable to k_epsilon(z).
This verifies both IPC6 estimates globally. The IPC7 small-width
statements follow from the odd primitive's zero mass and the positive
even convolution's zero first moment, with first and second Student
relative derivative bounds, respectively.

These kernel estimates prove IPC8 after convolution and Fubini against
the actual X law. Subtracting either constant sign s from r inside L'
uses its zero integral and `|r-s|=1-sr`; it proves IPC9. The saved factor
delta/epsilon is real and comes from the convolved signed kernel.

## 3. Two centers retain the same candidate

The DPC weak identity has the signs in IPC11: the center is constant,
`v_e f_c=h_c+c f_c`, and the complete physical collision term is
`G L_q^g f_c`. All original marks and canonical drift remain there.

At every velocity one of the two distances to +1 and -1 is at least
one, so `h_++h_->=1/2`; also their sum is at most two. Write

    S(H-Hcoarse)=(1-SHcoarse)-(1-SH).

The first deficit is nonnegative because p_delta is a positive probability
kernel. Sum the two identities before estimating this expression. It
gives exactly IPC12, with the fine term bounded by `2*4B_epsilon`.
No independently optimized weighted risk has been substituted.

For the actual observation `Ycoarse=X+epsilon Z+delta G0`, the old
posterior r_epsilon is merely a legal bounded candidate. The pointwise
inequality `(S-r)^2<=2(1-Sr)` proves IPC13 with its factors 1/4 and 1/2.
The kernel representation of Hcoarse is exact because the independent
Student and compact noises convolve. Combining the preceding bounds
and Jensen under normalized zeta proves IPC14.

## 4. Scale enlargement and its exact limits

The choice `L=b_epsilon^(-theta/(2beta))` gives the exponent theta/2
in the main error term. The remaining term is absorbed because
`1-(beta-1)theta/(2beta)>theta/2`. This proves IPC15 in its declared
range delta<=1.

For both positive original colors and uniform spatial tightness, their
copied densities each dominate a fixed positive multiple of
`epsilon^(beta-1)<y>^(-beta)`. Their harmonic mean is increasing in
each argument. Its integral therefore gives the claimed lower bound
on b_epsilon and proves that this selected coarse width still tends
to zero. The statement does not supply a fixed coarse face.

For every |u|<=delta and delta>=epsilon, direct comparison gives
`k_epsilon(z-u)>=c(delta/epsilon)^(-(beta-1)) k_delta(z)`.
Integrating p_delta and then the nonnegative square loss before taking
its infimum proves the additional Student-width comparison with its
full factor. It cannot be omitted.

Finally, for `b(epsilon)=A epsilon^(beta-1)`, the ratio of the left
side of the stated hypothetical stronger recurrence to its first
right-side term is

    A^(1-theta) epsilon^((beta-1)(1-theta)) L^(-1)<=1.

The logarithmic width integral of this scalar profile is finite.
This verifies the stated compatibility diagnostic. It is an algebraic
diagnostic, not a constructed native counterexample.

## Native scope retained

The proof uses one ordinary cohort after its true births, its original
immutable colors, and its actual fixed physical-time measure. Recent
immigration or killing would add source/exit terms and is not silently
included. The strengthened coarsening estimate is valid, with all
remaining scale and observation costs displayed.
