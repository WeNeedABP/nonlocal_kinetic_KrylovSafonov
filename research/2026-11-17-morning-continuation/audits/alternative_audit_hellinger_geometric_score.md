# Independent audit of HSC27 version 1

Date: 2026-11-17 UTC. Auditor: `/root/alternative_route`.
Verdict: **NO_GAP_FOUND in the stated scalar auxiliary scope.**

Exact target read in full:
`../notes/root_hellinger_geometric_score_and_coefficient_potential.md`,
Git blob `74dc261aae2f3241feed7219812d251b64e96b85`.

## 1. Gaussian geometry and the sharp Fisher constant

Both P_i and N_i are positive Gaussian convolutions of finite measures;
positivity of the actual bounded coefficient is used for N_i. Their
directional log-Hessians are at least -kappa. Therefore the geometric
density h=sqrt(P_0P_1) has the same lower bound on its log-Hessian.

I checked the cutoff argument in HSC4. With a squared cutoff, its
boundary term is at most half the truncated Fisher integral plus a
vanishing multiple of int h. This first proves integrability. Reusing
the integration-by-parts identity then removes the boundary term and
gives the SHARP coefficient int h g^2<=kappa int h. No latent second
moment or Lebesgue density of the original phase law is required.
The positive part of g' is integrable after this second passage, since
g'>=-kappa and the cutoff identity supplies its finite limit.

The same reasoning applies to sqrt(N_0N_1). It does not apply with
h replaced by the Brier ambiguity density P u(1-u), so the proof does
not contradict the BSC countertest.

## 2. Independent reconstruction of the general affinity identities

For alpha=1-beta, h_beta=P_0^alpha P_1^beta, its two color derivatives
are alpha h_beta/P_0 and beta h_beta/P_1. Differentiating them in the
physical direction gives beta d and -alpha d respectively. Pairing
the two physical diffusion fluxes and integrating once reconstructs
the first HSC7 identity with the reverse coefficient
beta A_0+alpha A_1.

For f_beta=alpha A_0+beta A_1-G_beta, its Hessian applied to coefficient
gradients is alpha beta G_beta l^2. Under common auxiliary heat,
the geometric density has source alpha beta h_beta d^2, and the two
coefficient posteriors have drifts 2(log P_i)'A_i'. Combining them gives
the cross term 2d(G_beta l-Delta') and the negative f_beta d^2 term.
This independently reconstructs the second HSC7 identity.

At beta=1/2, subtracting half that heat identity from the physical
current cancels Delta'd exactly. The remaining terms complete as
-(G/2)(l+d)^2-(D/2-theta)d^2-Delta g d, with the common outer factor
1/4. Thus every factor and sign in HSC8 is correct.

## 3. Full score payment and retained positive energies

If theta<=lambda/4, then D/2-theta>=lambda/4. Applying
|Delta g d|<=lambda d^2/8+2Delta^2 g^2/lambda inside HSC8 leaves
the stated -lambda/32 relative-score square. The geometric Fisher
bound pays the remaining term with
(Lambda-lambda)^2 kappa H/(2lambda). This proves HSC9 at every fixed
contrast. The leverage clock is explicit and has not been called a
small or telescoping error.

The coefficient-tilted affinity H_a has log color-score difference
d+l. Its heat derivative is exactly (1/4)int hG(d+l)^2. The ordinary
affinity derivative is (1/4)int h d^2. Substitution therefore proves
HSC10--11. Their Fisher matrices are positive semidefinite in every
declared constant observation direction. The potential Q itself need
not be heat-monotone, and the note does not use such a claim.

## 4. Faces, exits, and scope

HSC12 is Cauchy--Schwarz with total mass at most one. Its fine-face
statement consequently needs only the SAME observation's Brier risk
to tend to zero; it has no hidden division by a density exponent.
The individual hard-exit derivative is indeed
(1/2)sqrt(P_(1-i)/P_i), which total killed mass alone does not bound.
A bounded hazard is a separate assumption and has its own clock.

The theorem is a scalar fixed-direction local-flux calculation. It
does not replace the complete nonlocal operator with a diffusion,
discard the other marks, or move a label/covariance without its
additional derivative. The note expressly retains these obligations,
the critical kappa H integral, the source chronology and all rectangle
faces. They remain outside this audit's positive verdict.

Related-work disclosure: I independently reconstructed HSC7--9 before
the freeze and identified the H_a heat-energy interpretation, as the
note credits. For this audit I reread the complete frozen text and
reconstructed the Gaussian cutoff, exact coefficients, source signs,
and scope again. No numerical experiment is used as proof.
