# Root reconstruction of affine source-residual pressure sharpness

Date: 2026-11-17 UTC. Auditor: /root.
Verdict: **NO_GAP_FOUND for the literal-source statement.**
Target: AFP26 v1,
`notes/challenge_affine_source_residual_pressure_sharpness.md`,
blob `4f729c9142cf22278f37aa93cb7effd100c28c0f`.

I read the complete AFP candidate. The complete RFP26 v2 construction
`f67e67480d9e9815382e05c13ab6a86faa0cd997` was already reconstructed
in my separate RFP audit. I proposed checking this affine extension;
that involvement is disclosed. The inequalities below were checked
against the exact source law, not an arbitrary fitted snapshot.

## Source coefficient and risk lower bound

The literal source is B_t=mu_t^X tensor eta. Thus the conditional
velocity mean is zero and covariance is the constant positive
Sigma_eta at every noisy raw-position output. The unchanged fixed
Student observation depends only on X.

For y in a fixed compact output ball, RFP's compact parent mass
bounds m_t(y) below. Its global weighted source estimate with k=1
bounds the numerator of c_D(y) by C D^(1-P_*).
Consequently b_D(y)=O(D^(1-P_*)) on this compact output region.
On the actual remote receiving velocity ball |v| asymp D,
the fitted value is O(D^(-P_*)+D^(2-P_*)), hence tends to zero.
The actual fixed-gap harmonic reward is bounded below there.
Integrating the positive residual over the compact parent/output
region and the eta receiving ball gives R_aff>=c D^(-P_*) and
M_aff>=c D^(2-P_*). This uses only P_*>2; the stated P_*>4 is
retained for the global upper estimates.

Projection gives R_aff<=E U_D^2<=E U_D<=C D^(-P_*).
There is no illicit global posterior coefficient estimate.

## Global upper bounds and retained damping

Conditional Schur and the fixed positive Sigma_eta give
int m|b_D|^2<=C E U_D<=C D^(-P_*); also int m u_D^2<=E U_D.
Expand e_D=U_D-u_D-b_D.V. Product independence of V and Y
under B_t gives the three terms in AFP10 exactly, up to the
ordinary factor-three square inequality. The U_D term uses RFP's
k=2 pressure estimate. The other terms use finite eta second
and fourth moments. Since P_*>4, both moments exist, and
M_aff<=C D^(2-P_*).

The complete natural row has tr Gamma_Q(V)(v)<=C<V>^2.
Product independence and the same global slope bound then give
D_aff<=C D^(-P_*). This includes all physical marks; no truncation
or surrogate damping is used. Dividing the positive lower bound
for M_aff by the two upper bounds proves the stated c D^2 ratio.

## Scope

The construction has an actual fixed positive future spatial reward
gap, a fixed row and fixed observation width. Its remote reward
location and scale vary with D. It is a one-color source example.
It refutes the displayed generic SOURCE inequality even with
finite fourth moments and constant source covariance.

It does not refute an inequality for the evolved ordinary prior,
a signed current estimate, or an estimate using an additional paid
instantaneous receiving energy. In particular no bound on that
instantaneous Gamma_Q U_D is claimed. The source is not silently
assigned to the ordinary law. The exact unrestricted Holder target
and its native two-color communication obligation remain open.

This is a scoped internal mathematical reconstruction, not formal
verification or an externally certified counterexample.
