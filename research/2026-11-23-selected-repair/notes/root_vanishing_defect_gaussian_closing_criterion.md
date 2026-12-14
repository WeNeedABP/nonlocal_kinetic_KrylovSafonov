# The Gaussian closing criterion only needs an o(p^(sigma/2)) defect

Date: 23 November 2026 UTC. Author: /root.
Identifier: DGO37.
Status: proved conditional extension of DGI37; the complete current
premise remains open. No new regularity sector is claimed.

## 1. Why weaken the premise

DGI37, root_deterministic_scaled_gaussian_current_criterion.md, exact
332f359e6954bc7e5f8a635f168da36dcbecfbbf, has an independent audit
319abc5b9ed85fb877ac8f9a1a01f18ec5c65ecd. It identifies the exact kinetic
Gaussian covariance, local copy Fisher, and native endpoint order.

SPO37, repair_selected_power_logarithmic_source_calibration.md, exact
ac48b1a7ccd6d087e9a1f0bef8f8117b79a595ab, rules out a universal static
selected Cp clock at sigma=1, even with true caps, full tails, a common
raw multiplier, and honest occupied-source jets. Its current is negative
of order p*log(1/p), whereas its Fisher is only O(p). The root audit is
root_audit_selected_logarithmic_source_calibration.md. This does not
refute a native estimate with additional hypotheses. It does show that
the generic instantaneous route should allow a weaker error.

The original DGI premise was sufficient but stronger than its closing
argument requires. The following proposition states the exact weakening.

## 2. Conditional proposition

Fix the structural tuple and c>=2. Write beta=sigma/2 in (0,1). Let
omega(p)>=0 be independent of the native stage and satisfy

    omega(p)/p^beta -> 0 as p -> 0.                       (W1)

Use the same actual source-feasible unweighted objective and law as DGI,
including every original receiving mean, true cap, signed source term,
rough row and full stable tail. Suppose its COMPLETE physical/material
N-current, after the separately paid scalar source, obeys

    J_complete >= a0*p^beta*kappa^(sigma-2)*V_L
                         -b0*omega(p)*kappa^sigma,        (W2)

where a0>0 and b0 are uniform in p, H, the native classical stage and
the covariance scale A. They may depend on the fixed structural tuple
and c. A uniformly bounded actual-law mass factor may be included in b0.
W2 is an unproved premise, not a conclusion of this note.

Then the exact DGI observer and the established native endpoints close
the same contradiction as DGI's Cp premise. In particular, no Cp rate
is needed. The conclusion is conditional on the same law-construction,
integrability and full-ledger interfaces as DGI, without changing them.

## 3. Exact absorption and error clock

For tau=T-t and K_sigma=2+4/sigma, the observer is

    Gamma(t)=p*A*int_t^T (T-s)^(2/sigma-1)*L_s*L_s^T ds,
    kappa^2=K_sigma/(p*A*tau^(2/sigma)).

Its actual covariance derivative contributes precisely

    -(p*A/2)*tau^(2/sigma-1)*V_L.

Substitution in the positive term of W2 gives

    a0*K_sigma^(beta-1)*p*A^(1-beta)
                               *tau^(2/sigma-1)*V_L.

Choose A>0 once with

    A^beta <= a0*K_sigma^(beta-1).                       (W3)

The positive coefficient is then at least twice the copy debit. The
remaining adverse error is exactly bounded by

    b0*K_sigma^beta*A^(-beta)
                         *[omega(p)/p^beta]/tau.         (W4)

On the positive-age band tau_f<=tau<=tau_c, its integral is

    b0*K_sigma^beta*A^(-beta)*[omega(p)/p^beta]
                                         *log(tau_c/tau_f). (W5)

There is no additional whole Poisson copy in this deterministic observer.
Adding one would double-count a different observer's ledger.

## 4. Native parameter order

Fix c and A first. The saturated entrance has a positive coarse gap
z_*(A), uniformly for sufficiently small p, by the exact affinity used
in DGI/UPF. Choose H next so that the O(c/H) scalar source, fixed-power
baseline and fine endpoint floor are small relative to this gap.
Choose a positive fine age tau_f using the deterministic normalized
Gramian and UPF. Its logarithm is finite, of order O(H*log H) at fixed
c,A and the fixed geometric constants; this choice is uniform while
p*log H<=1. Finally choose p sufficiently small to meet that restriction,
the coarse-gap bound, and to make W5 smaller than the remaining gap.
W1 guarantees that this last choice exists. Choose the native classical
stage last, preserving all fixed parameters and the saturated entrance.

This is the same valid parameter order as DGI. It does not exchange an
analytic prior for an actual history. The covariance is strictly positive
on the entire closed positive-age band, so the same unfloored fixed-stage
law and tight-tail interfaces apply. If an intrinsic posterior floor is
used, its own constants and endpoint cost must be controlled in this
order. No floor/coarse-gap circularity is removed merely by renaming the
error omega. A covariance floor also needs its own version of W2; the
displayed exact kappa formula belongs to the unfloored covariance above.

## 5. Useful admissible rates

For every fixed sigma in (0,2), each of the following errors meets W1:

    sigma<1: omega(p)=p^sigma,
    sigma=1: omega(p)=p*log(e/p),
    sigma>1: omega(p)=p.

The corresponding normalized clocks are respectively
p^(sigma/2), sqrt(p)*log(e/p), and p^(1-sigma/2), all tending to zero.
More generally p^(beta+epsilon)*log(e/p)^m is admissible for every fixed
epsilon>0 and finite m>=0. Constants may depend on sigma; no uniform
estimate as sigma tends to either endpoint or to one is asserted here.

These particular piecewise rates are also the exact orders of a simple
saturated linear tail. Let the normalized radial error be

    b_p(r)=p*r^2 for 0<r<=1,
    b_p(r)=min(p*r,1) for r>1.

For 0<p<=1, the radial stable integral, up to its fixed angular factor,
is exactly

    int_0^infinity b_p(r) r^(-1-sigma) dr
      =p/(2-sigma)+p*int_1^(1/p) r^(-sigma) dr+p^sigma/sigma. (W6)

At sigma=1 the middle term is p*log(1/p); for sigma!=1 it is
p*((1/p)^(1-sigma)-1)/(1-sigma). Thus W6 has the displayed piecewise
orders and includes both the singular core and the entire infinite tail.
This computation is an integration lemma only. A pointwise b_p bound
for the complete selected current has NOT been established.

## 6. Remaining analytic obligation

The task is now to prove W2 with some uniform omega=o(p^beta), or to
identify an additional native hypothesis that yields it. Gaussian-class
reserves, finite-mixture limits and subcritical source-diameter bounds
are useful components, but none by itself gives this complete current
estimate. The high-feature rough-row allocation, actual receiving
surplus and literal copy must still meet on the same law and parameter
order. DGO preserves the original target and makes no unconditional
regularity or nonregularity claim.
