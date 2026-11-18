# Independent audit of HCA31 v1

Date: 2026-11-18 UTC. Reviewer: `/root/communication`.
Verdict: **NO_GAP_FOUND in the observer comparison**, with the
fixed-kappa convention for the final error summation made explicit
below. No signed native-history current is certified.

Frozen source: `notes/root_stable_horizon_approximate_convolution.md`,
Git blob `35ebccf7eb73f53f98b76177d35815d867721b94`.
I read the complete note and rechecked the relevant full FSO31 v3
observer section, blob `886f185b8dce8a461e410146edb7e2fae466f03c`,
whose independent observer construction was also audited earlier
in this run.

## Exact laws and translation estimate

The stable jumps use one fixed time orientation (-uw,w). Splitting
their time intervals and independently adding the extra early
intensity gives both identities HCA1 exactly. The comparison does
not assert an independent factor in the prohibited opposite
direction: its proposed factor deliberately leaves the additional
early noise P_(kappa-1,r) on the P_R side.

FSO's positive Gaussian-subordinator representation and finite
negative moments give the required W^(1,1) norm at unit age.
Reflecting the spatial sign changes neither this norm nor the
anisotropic scaling. The ordinary L1 translation inequality and
the trivial distance bound give HCA3 with the stated rescaling.

For completeness the required beta moment is finite for every
beta<sigma: the conditional Gaussian covariance is bounded above
by a constant times the total subordinator mass, so its beta
moment is bounded by C E S_1^(beta/2). The stable Laplace exponent
gives that latter moment when beta/2<sigma/2. Thus no unavailable
first moment is used at sigma<=1.

The additional intensity has law (kappa-1)^(1/sigma)S_r Z_1.
For r<=R the norm of S_R^(-1)S_r is (r/R)^(1/sigma), because the
spatial scaling has one extra power of r/R. Averaging the translated
P_R density and using min(1,t)<=t^beta for beta<1 proves HCA2,
including its TV normalization of one half the L1 distance and its
cap at one. All stable receiving tails remain present.

## Tagged priors and conditional entropy

Convolution contraction applies to each positive tag prior; summing
their two masses, whose total is one, gives the same joint
tag-observation TV estimate. No density of either prior is assumed.

For two binary joint laws at actual distance e, the normalized
common part has weight 1-e and the two residuals each have weight e.
Conditional entropy of either mixture lies between the weighted
component entropy and that number plus h_2(e): introduce the
mixture label and use its conditional mutual information. The
residual conditional entropies lie in [0,log2]. Subtracting the two
intervals proves exactly e log2+h_2(e), not an unjustified continuity
bound for a differential entropy. The trivial log2 bound covers
larger distances. This verifies the stated face comparison only.

## Horizon-clock scope and the one constant convention

For fixed kappa>1 and fixed R/r=L, the available TV error is
independent of r. Its direct integration against dr/r over the age
window costs a logarithmic factor, or the analogous entropy
continuity error. The note correctly labels this an upper-bound
certificate which does not vanish at a fixed ratio, rather than a
lower bound on the true discrepancy.

Precisely, if kappa is not absorbed as a fixed parameter into the
constant in HCA6, that formula retains the additional factor
(kappa-1)^(beta/sigma). The source author was notified of this
minor convention. The audit's final-summation verdict uses fixed
kappa; HCA2 itself retains the complete dependence correctly.

Nothing in the proof controls a time derivative of the observer
current, an unbounded-density power functional, a coefficient
commutator, or a physical source law. Those open obligations are
correctly kept separate from this positive approximate convolution
comparison.

## Exact version 2 applicability

HCA31 v2, blob `2aee3d6acf76873fe2432b8ddb3cf96039a044ae`, explicitly
fixes kappa in the final comparison and retains
`(kappa-1)^(beta/sigma)` in HCA6. This resolves the only constant
convention noted above and changes no proof. The exact v2 has an
unqualified **NO_GAP_FOUND** verdict at the same observer-only scope.
Original audit bytes, blob `aba6258b82562e450605dc2c1ef1655905b6502e`,
are preserved in
`versions/communication_audit_stable_horizon_approximate_convolution_v1.md`.
