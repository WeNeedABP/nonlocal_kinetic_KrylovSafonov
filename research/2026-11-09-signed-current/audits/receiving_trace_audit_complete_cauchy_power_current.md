# Reconstruction audit: complete Cauchy-copy power current

Date: 2026-11-09 UTC. Reviewer: `/root/receiving_trace`.
Source: `../notes/full_cauchy_copy_power_current_calibration.md`,
blob `e6c6ff03747da78ea26c822797f387b412c0766c` (CPI).
Result: **NO_GAP_FOUND in the complete frozen-current calibration**.

Authorship disclosure: I proposed the small-separation mechanism, computed
the Cauchy integral, and suggested the whole-integral Euclidean passage.
The author independently reconstructed the formulas and supplied the
written fixed-prior argument. This audit checks that reconstruction and
its exact scope, rather than claiming independent invention. I previously
independently audited BPC and PFR.

## 1. Full physical row and expansion

The original scalar row is one smooth common function of incoming velocity;
it is constant with the stated value on each of the disjoint tag supports.
Thus the copied coefficient densities are exactly `q_i P_i` at the initial
physical face. Subtracting the original reference coefficient leaves
`eta_i=q_i-A_0>0`. The common output transport integrates out in the full
kinetic characteristic, so CPI4 is the full signed collision action.
Self-adjointness of the constant stable generator on the COPY kernel
justifies its written `L_nu P_i` form; no self-adjointness of the physical
state-dependent generator is assumed.

I independently obtain, with tag weight `theta`,

`u=theta+theta(1-theta)(a^2/2)(k''/k)+O(a^4)`.

Since `f_i'(theta)=(i-theta)phi''(theta)`, the nonconstant first-order
term in CPI4 is exactly

`-phi''(theta)[theta(1-theta)]^2 (Lambda-lambda)(a^2/2) B`.

Every constant tangent-loss term integrates to zero against its own
`L_nu P_i`. The rational relative derivatives of Cauchy and the L1
translation expansion of its stable generator give the uniform
`O(p a^4)` remainder. Tangent-loss derivatives on the fixed interior
posterior interval are `O(p)`. In particular the common-row contribution
has no order-a^2 term; it begins at order a^4. This verifies both the
sign and the retained full negative-action convention.

For the stated stable normalization, `L_nu k=pi partial_s k_s|_(s=1)`.
The integrand for `B` is
`2(3v^2-1)(v^2-1)/(1+v^2)^4`. The three elementary even integrals in CPI7
give `B=pi/2`. At `theta=1/2`, substitution yields precisely
`p (1/4)^p (Lambda-lambda) a^2 B/4+O(p a^4)`. Fixing a sufficiently
small positive a before the small-p limit gives the stated positive
complete current.

## 2. One finite Euclidean construction

The positive-floor relative velocity score of the genuine kinetic copy
bounds its fixed velocity-translation ratio. Convolution with a nonnegative
broad spatial density preserves the same bounds, so `u_R` remains uniformly
inside `(0,1)`. No uncontrolled posterior gradient at an output tail is used.

After rescaling the broad spatial coordinate, L1 translation continuity of
`f` gives both convergences in CPI11. The second uses the full signed kernel
`L_nu g`, whose L1 norm is finite by the even second-difference split.
Its spatial marginal is exactly `L_nu k`. The limiting signed measures
are absolutely continuous with respect to the limiting positive copied
law, including where `f` vanishes. Consequently convergence of posteriors
in the latter positive measure and bounded continuity of `h_i` suffice
for the signed-integral limit; L1 convergence of the signed measures
handles the remaining error.

The expansion `f_i,p=1+p h_i+O(p^2)` is uniform on the common interior
posterior interval, with a uniformly bounded signed-generator L1 norm.
The constant again integrates to zero. Thus one finite R can be fixed
with positive limiting p coefficient, and then that SAME Euclidean
prior works for every sufficiently small p. Optional bump smoothing
preserves the common constant-row regions and all relevant L1 limits,
so it also preserves the sign after a fixed sufficiently small width
is chosen.

## 3. Scope

This is stronger than a positive single mark or positive output patch:
it retains the entire signed stable-mark/output integral. It excludes a
generic `o(p)` improvement by all-mark cancellation at such a frozen
positive-copy face. It does not supply a first-product-source receiver,
a vanishing fixed-horizon native budget, or a positive current integrated
along a native DCA characteristic. The finite Euclidean construction and
order of all choices are explicit. No counterexample to the authoritative
regularity problem or to a truly native integrated current estimate is
claimed.
