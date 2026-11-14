# Independent audit of positive kernel deletion and weighted risk

Date: 2026-11-14 UTC. Auditor: /root/independent_route.
Verdict: **PASS at the stated fixed-snapshot, fixed-label scope.**

Exact source read in full:

`notes/positive_kernel_deletion_controls_weighted_bit_risk_variation.md`,
blob `ddad2a3575cd977115c49c21f4d28d84acb76e8d` (KDL v1).

No mathematical correction is requested.

## Exact derivative reconstruction

Write p_H=int H dmu, n_H=int I H dmu and

    d_H=n_H-u p_H=int H(I-u)dmu.

Since p_a'=-p_H and n_a'=-n_H, the posterior satisfies

    u_a'=-d_H/p.

Differentiating the unnormalized Brier risk gives -B_I: its
posterior derivative term vanishes because int K(I-u)dmu=0.
For J_q the corresponding term is -2m u_a', where
m=int qK(I-u)dmu=p Cov(I,q|F)=p c. Therefore

    J_q'=-int qH(I-u)^2+2int c H(I-u),

which is exactly KDL5, including its sign and unchanged posterior.
At each output, |c|<=delta u(1-u), delta=Lambda-lambda. At either
bit value u(1-u)<=|I-u|. Hence the absolute derivative is bounded
by (Lambda+2delta)B_I. Integration proves the full total-variation
estimate, not merely a comparison of endpoint values.

All coefficient/bit correlations survive this estimate. The argument
does not replace the actual deletion-weighted error by an independent
posterior average.

## Positive deletion steps and finite masses

The claimed measure-valued extension can be checked on a finite
deletion step K_0>=K_1 by the interpolation
K_s=(1-s)K_0+sK_1, 0<=s<=1. Applying the derivative estimate along
this path bounds |J(K_1)-J(K_0)| by the SAME risk decrease. Summing
over a partition gives the variation bound. Positive approximation
handles zero endpoints under the stated finite-mass passage.

For the actual IRA example the fixed snapshot has 0<tau<tau_* and
z>0, as in its positive observation convention. The terminal k,
ground g, Gaussian sample, output map, tau, and z are all fixed in
the lower-age derivative. Thus KDL8 is precisely a nonnegative
deletion density, with the full stable tail. On every positive
age interval the confined observation is finite. Sending the upper
reference age to infinity is justified by domination by the lower
endpoint likelihood and pointwise K_a down to zero. This verifies
the infinite-upper-age variation consequence without introducing an
unconfined infinite observation mass.

## Normalization and chronology checks

For a scalar factor c(a), the new risks are cR and cJ. Their
derivatives have exactly the additional terms c'R and c'J. If the
new normalizer is 1/z(a), z'(a)=-1/a, those additional terms equal
the NEW normalized risks divided by a z(a). The posterior itself is
unchanged. These scalar terms have the stated positive sign.

The theorem fixes q during the comparison and never differentiates
a merely measurable coefficient label. Neither its bound nor its
positive-deletion proof permits summing infinitely many unweighted
copies over the stable mark measure. Varying physical time would
also change the population, sources, output map and normalization;
the fixed-snapshot variation is not a physical-time telescope.

The positive result is a controlled variation of a risk-bounded
coefficient potential along the actual decreasing reference kernel.
The physical/output channel mismatch, mark diagonal and terminal
reaction remain exactly as stated in the source. No target closure
follows from this audit.

The auditor independently reconstructed the deletion algebra before
reading the saved file, then checked the complete exact source and
its normalization/tail restrictions. No code or numerical evidence
is used in this proof audit.
