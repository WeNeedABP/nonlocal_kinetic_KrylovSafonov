# Fixed-order high-contrast obstruction to a nonpositive global coupling cost

Date: 2026-10-27. Author: `/root/entropy_flux`.
Provenance: the corrected-barrier investigation follows the earlier tentative
transport-corrector suggestion of `/root/clock_hessian`; the present explicit
perturbation/correction was developed independently by the author and
reconstructed by `/root/entropy_flux/tube_adjoint`. The weighted backward
heat-kernel potential is due to `/root/clock_hessian/general_prior_passive`.
The finite-cutoff interface is due to `/root/clock_hessian`. The new argument
here is the uniform large-difference-jump exit hazard, which replaces strict
cost drift by a nonstrict hypothesis. Independent review is requested.

This is a **strategy obstruction**, not a counterexample to the saved
Hölder problem. It constructs no irregular PDE solution.

## NHC1. Inputs and precise conclusion

The following sources were read completely and their load-bearing arguments
reconstructed before this deduction:

- SBP: `stable_backward_kernel_singular_potential_20261026b.md`,
  `8f5091c0cf6fe1454668449e820cfa21495e4311`; independently audited in
  `stable_backward_kernel_potential_audit_20261026b.md`,
  `8dcfac13622efbf0628a7169e0fccf2f17696e66`.
- HAP: `all_joint_high_contrast_axis_perturbation_20261026b.md`,
  `43d7b8a4083b16cb00093c28a5e14ba4e740a53d`.
- SCF: `stable_corrected_barrier_finite_cutoff_interface_20261026b.md`,
  `783f55d03b459b02dde3dcaebe1b2bd82d4bd86c`.
- AST4: `arbitrary_signed_coupling_sci_truncation_20261026b.md`,
  `b231c14ca0d80ace0d43e32e45cc720266733a35`.

Fix any `0<sigma<2`, set `m=1+sigma`, and use

    nu(dw)=c_sigma |w|^(-1-sigma)dw,
    rho(Y,W)=|Y|^(1/m)+|W|,
    Y'=W, Delta W=u-w.

There exists `epsilon_*(sigma)>0` such that for every
`0<epsilon<=epsilon_*` there is NO function G satisfying all of:

1. G is continuous, nonnegative, kinetically homogeneous of some degree
   `0<beta<sigma`, with

       a_G rho^beta<=G<=b_G rho^beta,    a_G,b_G>0.

2. G is `C1_Y C2_W` off the origin.
3. At every off-origin state, the infimum over all joint Lévy measures
   with nonzero-coordinate marginals `epsilon nu(du)` and `nu(dw)` obeys

       inf_Pi [W G_Y+J_Pi G] <= 0.                         (NHC1)

The action uses original coordinate compensation. Null coordinates and
arbitrary noncentrally symmetric joint laws are allowed. No measurable
selection or attainment of the infimum in NHC1 is assumed.

In particular, the excluded class includes a strictly contracting global
positive-power cost for an ellipticity class containing this constant
marginal pair. The actual backward convention `Y'=-W` is equivalent by
reflecting Y. The conclusion concerns scalar relative phase space; this
already obstructs a proposed method required to cover every dimension
and every ellipticity contrast.

## NHC2. The corrected barrier gives uniform small-inner-entry probability

Choose `0<p<min(1,sigma)`, for example half that minimum. SBP and HAP give
the positive homogeneous corrected barrier, comparable to `rho^(-p)`,
against every full joint coupling OFF the slice Y=0, once epsilon is
sufficiently small. HAP also gives its uniform coordinate-cutoff version
on each fixed annulus. Its velocity derivatives are continuous and
bounded there; its spatial cusp is absolutely continuous on every
constant-velocity flight.

There is only a normalization change between HAP's unit Lévy density
and the present density. If U_unit is its barrier for unit density,
put `U_c(Y,W)=U_unit(c_sigma Y,W)`. The full generator becomes
`c_sigma` times the unit-density generator at `(c_sigma Y,W)`.
Homogeneity and kinetic comparisons survive this fixed linear change.
The cutoff marginals have the same coordinate threshold eta.

Thus SCF1--3 apply. In particular, for every `ell<rho(z0)<R` and finite T,
all sufficiently small coordinate cutoffs eta and ALL Borel finite
coupling controls with the truncated marginals satisfy

    P(inner entry before outer exit and before T)
       <= C (ell/rho(z0))^p.                              (NHC2)

The constant is independent of ell,R,T and the chosen finite control.
The allowed upper threshold on eta may depend on ell,R. This statement
uses SCF's bounded cap and piecewise-linear-flight proof, not a pointwise
generator inequality at Y=0 and not a limiting rough coupled process.

## NHC3. A uniform exit hazard supplied by unequal stable tails

Shrink epsilon_* so that also `epsilon<=3^(-sigma)/2`.
For any finite joint mark measure with the marginals truncated below
`eta<R`, its relative-difference measure satisfies

    Pi_eta(|u-w|>2R)
      >= nu(|w|>3R)-epsilon nu(|u|>R)
      = (2c_sigma/sigma)(3^(-sigma)-epsilon)R^(-sigma)
      =: kappa R^(-sigma)>0.                             (NHC3)

Indeed a mark with `|w|>3R` and `|u|<=R` has difference larger than 2R;
subtracting the entire u-tail only enlarges the discarded set. These
tail events are unchanged by the cutoff eta<R. This is the elementary
unequal-tail counting mechanism already used more sharply in KP15.1
of `coupling_probe.md`; no optimal transport or independence is used.

Before outer exit, `|W|<R`. Therefore every such difference mark forces
`|W+u-w|>R`, hence outer exit. Let tau_g be the first inner OR outer
geometric stop. The killed survival indicator consequently has jump
killing intensity at least `kappa R^(-sigma)` whenever alive.
Continuous geometric exits only decrease it further. Equivalently,
`exp(kappa R^(-sigma)t) 1_(t<tau_g)` is a supermartingale after including
these nonpositive boundary kills. The bounded proposal-clock construction
of SCF2 justifies the compensator calculation directly. Thus

    P(tau_g>t)<=exp(-kappa R^(-sigma)t).                  (NHC4)

Taking left limits gives the same bound for `P(tau_g>=T)`. This version
allows a geometric exit exactly at T to be classified as a time failure.
The bound is uniform over all adaptive finite controls and all eta<R.

## NHC4. Nonstrict costs still yield almost-supermartingale finite controls

First suppose `0<beta<min(1,sigma)`. Fix ell,R and any delta>0.
The uniform annular AST4 error tends to zero as eta tends to zero.
At each source, NHC1 supplies a full coupling with action at most
delta/4; sufficiently small uniform eta makes its coordinate-truncated
action at most delta/2. The dense fixed-marginal coupling-space argument
of SCF4 then gives a Borel finite control with action at most delta.
For completeness, after null padding the finite marginal pair is fixed,
its coupling space is compact metrizable, and it has a countable dense
family. The cost objective is weakly continuous because beta<sigma
gives uniformly integrable marginal beta-moment tails. Each candidate's
objective is continuous in the source on the fixed annulus. Choosing
the first candidate with action below delta is Borel. The spare delta/2
ensures that such a candidate exists even when no infimum is attained.

This produces an actual finite proposal-clock process such that

    A_eta G<=delta,        ell<rho<R.                    (NHC5)

Cap G above `B_G>sup_(rho<=R)G`. At every pre-stop source its value
and derivatives are unchanged, while receiving values only decrease.
Finite-flight Dynkin with the bounded cap gives, for
`tau=tau_g wedge T`,

    E min(G(Z_tau),B_G)<=G(z0)+delta T.                  (NHC6)

Every outer landing, including an overshoot, retains capped value at
least `a_G R^beta`. The original marginal tails, compensation and all
receiving values are accounted for; no terminal conditional independence
or removal of an exit term is used.

## NHC5. Contradiction and all positive exponents below sigma

Fix z0 off the origin. Choose R so large that

    G(z0)/(a_G R^beta)<=1/8.

Choose a FIXED T so that `exp(-kappa R^(-sigma)T)<=1/4`, and then choose
delta so small that `delta T/(a_G R^beta)<=1/8`.
For every sufficiently small ell, choose eta small enough for NHC2,
NHC5 and eta<R simultaneously. All these thresholds may depend on ell;
R,T,delta do not.

NHC6 bounds the probability of an outer exit strictly before T by1/4.
NHC4 bounds the event of no geometric stop strictly before T by1/4.
The complementary event is inner entry strictly before outer exit and T,
so its probability is at least1/2. This contradicts NHC2 as ell tends
to zero. This proves the exclusion for beta<min(1,sigma).

For any remaining `0<beta<sigma`, choose `0<theta<1` so that
`beta'=theta beta<min(1,sigma)`. Positivity off the origin makes
`G^theta` continuously differentiable in Y and twice differentiable in W
there, homogeneous of degree beta', and comparable to `rho^beta'`.
Concavity of the power map, with the exact coordinate compensation,
gives for every admissible joint law

    A_Pi(G^theta)<=theta G^(theta-1) A_Pi G.              (NHC7)

Both actions are well defined under their sub-sigma growth and local
regularity. Taking approximate infima in NHC1 yields a nonpositive
infimum for G^theta. The already proved case excludes it. This establishes
NHC1's impossibility for every exponent stated in NHC1.

## NHC6. Exact remaining scope

The threshold is existential and depends on sigma. No contrast-two
threshold or explicit numerical threshold is extracted. The result
does not refute regularity of the constant stable equations, nor the
saved all-kernel interior estimate. It excludes this global nonpositive
homogeneous coupling-cost strategy at sufficiently high contrast, even
with arbitrary joint mark dependence and pointwise control choices.

Time-dependent/local costs, constructions with an auxiliary clock or
memory, noncoadapted couplings, solution-specific color identities and
analytic methods remain outside this obstruction. The near-local
positive regularity theorem in the repository is fully compatible with
the obstruction. No background process or PDE counterexample is claimed.
