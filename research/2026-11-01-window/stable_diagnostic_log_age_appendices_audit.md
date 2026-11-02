# Audit of inherited-source escape and nonlinear logarithmic-age death

Date: 2026-11-02. Auditor: `/root/stable_diagnostic`.
Exact source: LAM sections 5--6 in
`stable_diagnostic_log_age_mixture_renormalization.md`, blob
`6bf146cbd0249d3d7018cd6b0c618a1554cf81c8`.
Result: NO GAP FOUND. LAM1--4 were independently audited separately.

The age average of the inherited TSE escape estimate is O(1/log(1/h)):
both integral da and integral exp(-h0/a)da/a stay bounded. For ages
away from zero the ordinary total-mass bound pays the same normalized
average. The mixed kernel is a probability approximate identity, so
the actual right-continuous postbirth paths and the original terminal
margin identify the same receiving-source narrow limit. The rational
velocity observation leaves the base carrier E unchanged. Thus bounded
psi entropy would give uniform integrability with respect to the SAME
fixed observed whole occupation measure; weak L1 convergence tests
1_E, while narrow convergence identifies the source. This proves the
stated divergence without inventing a rate or changing spatial scale.

For the death inequality, the change of variable u=1/a is exact:
the mixed ratio is H^(-1) integral b(u)du, and the death ratio is
H^(-1) integral u b(u)du, with 0<=b<=1. The mass Hr cannot exceed
1/h-1, so the proposed saturated comparison interval fits within the
actual u interval. Integrating the signed product with u-(1+Hr)
proves the minimizing first moment and hence d>=r+(H/2)r^2.
Multiplication by the nonnegative log(1+r) preserves the inequality.
Joint age representatives follow from the underlying measurable actual
path weights, rather than unrelated age-by-age null-set choices.

The remaining source coefficient is still (1/h-1)/H. The displayed
effective ratio scale 1/(H sqrt(h)) is a calibration of that source
against the quadratic death, not a proved estimate after discarding
the signed current. The upper age-cutoff recursion and the target
current bound remain unproved.

## Additional audit of nonlinear entropy coercivity

Checked LAM13 in source `2f31cc70d7e5ab7c11a09535abd760733d0c145b`.
Under n/N, z=log(1+r) has mean at least F/N. The function
z(exp(z)-1) is increasing with second derivative (z+2)exp(z)>0.
Jensen gives the exact lower bound F(exp(F/N)-1) for the quadratic
death integral. The linear part is at least F. This proves LAM13,
also directly on spacetime with total N; N=0 is correctly separated.
No source or current bound follows merely from this coercivity.

## Audit of the actual logarithmic-mixture path benchmark

Exact source: `stable_diagnostic_log_age_path_entropy.md`, blob
`50db93a09b3bf497b0008e111e0a7e6b49f523b7`.
Result: NO GAP FOUND in LPE1--3.

The law A times an independent unit exponential has exactly the stated
kernel, and E log A=-H/2. The remaining log(1-exp(-c_h u)) integral
after rescaling is uniformly integrable at both zero and infinity.
This proves integral k_h log k_h=H/2-log H-c_log+O(1/H).
The fixed terminal-margin entropy tail is O((1+log H)/H), so it cannot
change either divergent term.

Pathwise convexity with the actual birth amplitudes b_i/B proves the
upper overlap estimate even on the finite observation horizon. The
superadditive lower estimate loses at most the uniformly bounded
geometric amplitude entropy. No independent-birth hypothesis is used.
Finally 1<=G<=2 and bounded integrated recent mass pay the difference
between raw path entropy and its whole-reference psi perspective.
The leading coefficient L_source/2 and the term -L_source log H are
therefore justified. This remains a path-information benchmark and
does not supply a rate for the observed spatial entropy.

## Audit of the actual fixed-lag Palm payment

Checked LAM8 in final source blob
`057dc61ada6991415f8614c9bda68db20d20949e`.
Result: NO GAP FOUND under the explicitly inherited PRV law and
conditioning conventions. The compensator RATE g, rather than the raw
future birth sum, is bounded. Its single L2(dr)-valued conditional
martingale has total squared jump energy at most a_*^2 T. The moving
terminal time does not require a different martingale for each s:
only the deterministic restricted kernel k_h(s+ell-r) changes in the
inner product. Cauchy--Schwarz therefore uses the same one global
Hilbert energy. PRV's exact fresh-seed reclassification and dominated
REST bracket transfer the bound to the incoming Palm term without a
phase-Markov assumption. Its common-old Bregman is a relative-entropy
perspective and its squared conditional upper bound survives the
stated observation/coarsening. LAM15 then gives C T/(h H^2).

This completes the claimed actual Palm payment for the logarithmic age
mixture. It does not pay its signed current or replace its exact
age-weighted terminal death by a scalar reaction rate.
