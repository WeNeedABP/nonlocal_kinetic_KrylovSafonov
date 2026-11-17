# Independent audit of SFM27

Date: 2026-11-17 UTC. Reviewer: `/root`.
Source: `notes/joint_current_stationary_natural_flux_and_paired_phase_obstruction.md`,
Git blob `a1c899ff447bc315c504a12085d91cd1f0544b0b`.

**Verdict: NO_GAP_FOUND in the stated scalar stationary natural-row
theorem and exact finite paired-product obstruction.**

I read the complete source and reconstructed the following interfaces.

* The fixed test `f(v)=r/(1+r^2)` has bounded derivatives and bounded
  transport factor `r f(v)`. Pairing the ORIGINAL even multiplier before
  estimating the ground ratio gives an integrable small-mark numerator
  of order `|w|^2`. Splitting the complete receiving tail at `|v|/2`
  gives a uniform rate bound. This proves the claimed full-generator
  bound without source-receiver symmetry or a velocity moment.
* The velocity cutoff can be removed in the weak equation: its transport
  factor remains bounded, its first two derivatives are uniformly
  bounded, and the same paired/tail estimates dominate the generators.
  The sign of `partial_x E=B` and hence `i n Ehat(n)=Bhat(n)` is correct.
* Mollification of a positive finite circle measure with finite measure
  derivative gives the asserted bounded BV density. The shrinking bump
  argument excludes `r=0` for every order `0<sigma<2`: the scaled
  generator is uniformly bounded, tends to zero at every fixed `r!=0`,
  and is uniformly negative on `r=0`. Its argument uses the natural
  paired generator directly and has no omitted supercritical drift.
  Therefore the positive flux weight can be removed on spatial null
  sets. This is scalar spatial absolute continuity, not full joint
  multidimensional or nonstationary spacetime absolute continuity.
* In the literal product, the available spatial digits are `0,+/-1,+/-2`.
  The stated strong dissociation excludes every nonzero zero sum and
  every alternative representation of the last frequency `2 k_N`.
  The isolated coefficient is consequently the exact positive integral
  in SFM16, with no oscillatory velocity remainder. Its lower bound,
  `k_N>=3^(N-1)`, and `3(1-b)/(1+b)>1` for `b=a^2/2<1/2`
  give the claimed contradiction at fixed ellipticity.
* For variable amplitudes, the last-index bound is applied to EACH
  stationary prefix. It then forces a summable geometric amplitude
  bound. Uniform convergence and positive lower/upper bounds of the
  product follow. The source does not incorrectly isolate a lower
  index in an unrestricted larger product.

The moment constraint is a test of the proposed density, not a numerical
Galerkin experiment or a construction of an invariant row. More general
phase corrections may change the moment coefficient and are not ruled
out by this audit. The source explicitly credits the inherited stronger
scalar OU stationary results and restricts its new calculation to the
full-natural interface and the displayed paired ansatz.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
