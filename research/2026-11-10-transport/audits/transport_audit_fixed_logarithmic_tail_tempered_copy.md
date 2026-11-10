# Independent audit: one fixed logarithmic-tail prior and the genuine tempered copy

Date: 2026-11-10 UTC. Auditor: /root/transport_alternative.

Audited source: notes/fixed_logarithmic_tail_prior_and_genuine_tempered_copy.md, exact immutable blob 27ffe014e354e1a40c5df8150bf05b9be2958754 (LTD).
Verdict: **NO_GAP_FOUND in the stated fixed-prior diagnostic scope.**
This audit does not establish a physical kinetic realization or any differential current inequality.

## 1. Prior, modulus, and linear fidelity

The Pareto variable has finite mean precisely because kappa>1, with EY=kappa y_0/(kappa-1). The bit is fair and independent of Y, and X=(2I-1)e^{-Y}, V=0 is one prior independent of both alpha and copy scale.

For a=alpha/2 in (0,1/2], concavity gives |r^a-s^a|<=|r-s|^a on each half-line. Across the origin,
(r^a+s^a)/2 <= 2^{-a}(r+s)^a <= (r+s)^a.
Capping each radial power at one preserves the same inequality, including points outside [-1,1]. Thus the normalized spatial modulus in LTD3 has the claimed constant.

On the prior, the field error is exactly (1-e^{-aY})/2 <= alpha Y/4. Its expectation is O(alpha), and the same quantity is the spatial decoder error. Positive mollification preserves the Holder modulus by translation and integration and converges uniformly for each fixed alpha. This is an approximation statement only; it does not supply the kinetic equation.

## 2. Complete Cauchy-copy risk

For b=e^{-L}, L>=2y_0, the subpopulation Y>=L has mass beta=(y_0/L)^kappa and centers of magnitude at most b. The estimate
b^2+(u-x)^2 <= 3(b^2+u^2)
holds for every such center: use 2|ux|<=u^2+x^2 and x^2<=b^2. Hence each colored output density, including its prior mass one half, is at least beta k_b/6. Since rs/(r+s)>=min(r,s)/2, integration gives B_C>=beta/12. No comparison of separately normalized colors is hidden here.

The sign classifier errs with conditional probability bounded by C min(1,b e^Y). The portion Y<=L/2 contributes at most C e^{-L/2}; the complementary probability is at most C L^{-kappa}. Binary squared error equals its misclassification indicator, and the optimal Brier estimator can only improve it. This proves the complete upper bound, including all Cauchy tails. It is not a truncation of the receiving law.

## 3. Genuine tempered-copy comparison

For d=sigma=1, the stable-minus-tempered Levy measure is positive and finite:
A_0(1-<w>^{-2}) c_1 |w|^{-2}dw.
Near zero its density is bounded; outside a fixed ball the stable density is integrable. Add an independent compound Poisson driver with this full difference measure to the tempered driver. Their ballistic stochastic integrals coincide on the no-added-jump event up to age tau, whose complement has probability at most rho tau. Their probability laws therefore differ in the source's L1 convention by at most 2 rho tau.

The stable integral has characteristic exponent proportional to
|xi| int_0^tau r dr, so its Cauchy width is exactly a fixed positive multiple of tau^2. Passing both noise laws through the same tagged prior does not increase total variation. The Bayes Brier value is an infimum of expectations of losses in [0,1], so its difference is bounded by the same variation norm. Consequently the O(tau) risk comparison is valid for the entire genuine tempered copy. Since tau=o(log(1/tau)^{-kappa}), the lower and upper logarithmic orders survive.

The coupling compares two complete noise laws. It does not condition away a mark of the genuine copy or replace its actual generator.

## 4. Integrated fine budget and live field

The immutable Brier risk has two-sided order z^{-kappa} for z=log(1/tau), so its integral over [z_0,infinity) is finite and its value at a fixed sufficiently small positive coarse age is strictly positive.

For the live functional explicitly defined as E[u_alpha(1-u_alpha)], with u_alpha=E[F_alpha|O], the scalar function u(1-u) is 1-Lipschitz on [0,1]. Conditional contraction gives
|B^F_alpha-B^I| <= E|F_alpha-I| <= C alpha.
The live integrated correction on [z_0,c*/alpha] is therefore bounded by C c*. The same estimate preserves the positive coarse face as alpha tends to zero. Moreover alpha<=c*/z on that interval and z^{-kappa}<=C/z, verifying its pointwise C/z bound.

This argument is for the stated live Brier functional. It does not identify that functional with E Var(F_alpha|O), which would subtract a different intrinsic field variance.

## 5. Scope retained

LTD correctly leaves the derivative of risk unasserted. Two-sided comparison B(tau) asymptotic in order to log(1/tau)^{-kappa} alone implies neither a derivative asymptotic nor a one-sided reciprocal-clock differential inequality.

The fixed prior violates every positive power small-ball bound at zero because (log(1/r))^{-kappa}/r^beta tends to infinity for every beta>0. Its velocity is a point mass. The note expressly supplies neither an actual positive-age kinetic law, a positive product velocity birth, a source history, nor the pointwise equation with a fixed future buffer. The spatial decoder's zero velocity curvature on its support cannot provide these missing premises.

The source establishes a useful logical separation: one common prior, the full genuine copy, normalized modulus, linear fidelity, and the integrated logarithmic fine budget can coexist with a positive coarse face. Additional actual transport/source/PDE information remains necessary. It is not an authoritative-target counterexample.

## Evidence and preservation

The complete audited LTD source was fetched by its immutable SHA and read. The TBC complete copy and finite stable-minus-tempered measure mechanism were reconstructed directly; the corresponding exact mechanisms had also been checked in this auditor's CRD derivation. LFB v2 c70dd6a3dca90da8b3718f11048982872a779bbe supplies the fine-budget comparison framework; this audit does not reuse an unproved current estimate.

Saved through the functioning GitHub connector. No local computation or unobserved elapsed execution is claimed.
