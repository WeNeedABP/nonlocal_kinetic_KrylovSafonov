# Root audit: fine endpoints of the unnormalized scale-mixture difference

Date: 2026-11-13 UTC. Auditor: /root.
Candidate: UFE v1, exact blob 3e3b5398f07696099a00a3eedcc3d5de07c4d42d.
Source: notes/fine_endpoints_of_unnormalized_scale_mixture_difference.md.
Verdict: **NO_GAP_FOUND for the exact risk-difference identity, its same-field bound, and the logarithmically averaged endpoint consequence.** This audit does not certify any current closure or a comparison with nonconstant clock weights.

## 1. Same actual field and observation

I read the complete candidate and reconstructed its argument using QSM v1
50a030406fc80379be6cd7842c950f0928539442, with the SAME observation and
SAME bounded field G under the ordinary law mu and the actual unrevealed
mixture nu_bar=rho mu. The two posterior functions are allowed to differ.
The density rho is the actual path-prefix average A_Z/Z, not the
rate-weighted density in USL12. QSM's chi-squared estimate is precisely
the one that is available for this rho.

Conditional least squares under nu_bar gives

    V_bar=E_mu[rho (G-u_mu)^2]-E_nu_bar|u_bar-u_mu|^2.

Subtracting V_mu proves UFE1 exactly. Keeping the favorable refit until
this step is necessary. There is no comparison of posteriors under the
wrong prior.

Since G and u_mu lie in [0,1], the fourth power of G-u_mu is at most
its square. Cauchy--Schwarz therefore bounds the possibly positive
first term after subtraction by

    (E_mu|rho-1|^2)^(1/2) V_mu^(1/2)
        <=C sqrt(V_mu/Z).

Nonnegativity of V_bar gives the opposite inequality
V_bar-V_mu>=-V_mu. Thus UFE3 follows with no additional C/Z term.
The same proof is homogeneous for a fixed finite cohort mass, with
the mass included in the constant. The proof requires the same G
on both priors; it does not compare separately fitted Bellman fields.

## 2. Horizon and fine-floor averaging

Let B_mu(Z) be the integral of V_mu over the fixed finite horizon strip.
Integrating UFE3 in the horizon and using Cauchy--Schwarz gives

    Z int |V_bar-V_mu|dL
         <=Z B_mu(Z)+C sqrt(Z B_mu(Z)).

Write D_alpha=log(Z_+/Z_-). Against dZ/(D_alpha Z), the first
right-hand term has average at most C/D_alpha by the ordinary
same-field fine budget. Jensen or Cauchy--Schwarz gives at most
C/sqrt(D_alpha) for the second term. This reconstructs UFE5.

For the immutable bit, the input is the original LFB estimate.
For the SAME harmonic or Bellman field, the linear ordinary
near-bit error contributes at most C alpha times the admitted
Z interval; this is bounded when Z_+<=c_f/alpha. Classical and
exit errors are removed on a fixed positive-floor family at each
fixed alpha. No rate j(alpha) is assumed.

Restricting the final horizon integral to a common good-clock set
does not change the estimate because its left side is nonnegative
and the whole-strip bound remains available.

At the genuine first source, every seeded L_z(0) equals one.
Consequently rho(0)=1 and the two risks coincide exactly. This
uses the original seed rather than a propagated product-law claim.

## 3. Scope of the signed derivative statement

The statement about the complete derivative of
P_L=Z(V_bar-V_mu) is a distributional algebraic identity on a fixed
positive floor. It includes every derivative of the actual laws,
posteriors through the envelope, source parameters, and normalization.
Without an extra varying weight, its integral is its endpoint
difference. The fine endpoints are paid only after the displayed
logarithmic averaging; no pointwise-in-Z convergence is asserted.

A nonconstant multiplier introduces its own pairing with P_L.
Endpoint smallness alone does not pay that pairing. In particular,
the proof does not bound USL's rate-weighted remainder, discard
the exact kinetic/row commutator, or prove a sign for the physical
covariance current. UFE correctly retains those restrictions.

The exact target remains unresolved. This is a scoped written
mathematical audit, not formal verification.
