# Separate reconstruction of OCL27 and OGC27

Date: 2026-11-17 UTC. Reviewer: /root/alternative_route.
Review mode: separate worker reconstruction from the frozen written arguments;
not blind review, external expert review, or formal verification.

CANDIDATE_VERSION:
- OCL27 v1, `../notes/audit_pressure_original_color_fixed_noise_linear_current.md`,
  Git blob `7417a4a8ebde2ba4b9e402d8b987d89401b688bc`.
- OGC27 v1, `../notes/audit_pressure_original_color_global_moment_clock.md`,
  Git blob `afcce394657fe527c86dc3b62dce0d50c6df2ed9`.

VERDICT: **NO_GAP_FOUND in the stated auxiliary theorems.**
The ordinary same-prior and fixed-noise restrictions are essential.
Neither result closes the target or supplies a bounded shrinking-noise clock.

## Scope checked

The complete two candidate notes were read. The relevant complete proofs in
NML v2, MAL26 v2, ZAF26 v2, and ARS26 v2 were read and the uses listed below
were reconstructed. Their deeper inherited law-existence and natural-sector
dependencies were treated as the repository's stated inputs; this audit does
not independently rebuild the entire historical native construction.

Exact dependency blobs checked against the materialized files:
NML `4e3c82f3e99140dcb5623cce6f500514d923e758`;
MAL `339fb2fb8f461747a991a78c011f0af2b1660066`;
ZAF `d2c5c15fb8a85feff665ae64adb598835bb55ad9`;
ARS `1d6a1b228045c2575974a15936762c43e79e1c7d`.

## Fragile step 1: the conditional score really carries residual risk

For any fixed latent target I, write A=V-E_y V, e=I-E_y I-b.A,
and Sigma b=E_y[(I-E_y I)A]. Differentiating only the positive Student
kernel gives

    partial_j b=Sigma^(-1) E_y[e A s_j],

because the differentiated means cancel under E_y A=E_y e=E_y(eA)=0.
The affine projection of e s_j is

    E_y[e s_j]+A^T Sigma^(-1) E_y[e A s_j].

Orthogonality and Bessel therefore give

    (partial_j b)^T Sigma(partial_j b)
       <=E_y[e^2 s_j^2]<=C epsilon^(-2)R(y).

Thus this derivative estimate is in the ACTUAL residual R(y), not merely
the scalar Brier variance. The covariance floor is used only afterward.
All derivatives are at the same current optimizer.

## Fragile step 2: OCL's third moments and binary cancellation

Let p=P(I=1|Y), r=p(1-p), Delta=mu_1-mu_0, and
W=(1-p)Sigma_0+p Sigma_1. Rank-one inversion yields

    tau=(1+r Delta^T W^(-1)Delta)^(-1),
    b=r tau W^(-1)Delta, R(y)=r tau,
    e=tau(I-p)-b.(V-mu_I).

Consequently R(y)=r tau^2+b^T W b and
|b|<=sqrt(R(y)/kappa). The exact first pressure term is

    tau E_y[(I-p)A tensor A]
       =R(y)[Sigma_1-Sigma_0+(1-2p)Delta tensor Delta].

With each color's conditional third moment at most L, its magnitude is
C R(y)L^(2/3). The remaining term is bounded by
C sqrt(R(y)/kappa)L by conditional Holder. Multiplication by the
score derivative bound yields

    C epsilon^(-1)[kappa^(-1/2)L^(2/3)R(y)^(3/2)
                      +kappa^(-1)L R(y)].

The first term is absorbed by the second since R<=1/4, L>=1, and
kappa<=1. The required conditional third moment uses the JOINT
path moment beta+3<d+2sigma; together with beta>d this indeed forces
sigma>3/2. OCL does not evade that restriction by increasing dimension.

The Student comparisons were checked with their actual powers:
upper epsilon^(-d)<x>^beta<y>^(-beta), lower
epsilon^(beta-d)<y>^(-beta) on a fixed compact x ball.
Their ratio loses epsilon^(-beta), as stated.

## Fragile step 3: OGC does not secretly use beta+3 moments

Only separate global moments at beta and at three are used.
The normalized original-color output likelihoods obey

    c epsilon^(beta-d)<y>^(-beta)
        <=f_i(y)<=C epsilon^(-d)<y>^(-beta).

Hence p_i(y)<=K pi_i, K=C epsilon^(-beta), and
r(y)<=2K pi_0 pi_1. These bounds hold without a lower birth-color mass.

Let B=int m r. The identity
B=pi_0 pi_1 int f_0 f_1/(pi_0 f_0+pi_1 f_1)
and the denominator's being at most max(f_0,f_1) give
B>=c epsilon^(beta-d) pi_0 pi_1.
The rank-one risk lower bound and weighted Cauchy give

    R>=kappa B^2/[kappa B+int m r^2|Delta|^2].

Because r|Delta|^2<=tr Sigma, the denominator is at most
C K pi_0 pi_1, using the GLOBAL second moment. This verifies OGC2
including its linear rare-color dependence.

For H_0=E_y[(I-p)A tensor A], separate original-color second moments
and p_(other)<=K pi_(other) give int m |H_0|<=C K pi_0 pi_1.
For H_1=E_y[(b.A)A tensor A], preserve both small factors:

    |b| |grad b|<=C epsilon^(-1)kappa^(-1)r.

The remaining integral of the centered third moment is at most
C E|V|^3 by conditional Jensen. This gives OGC3 with no conditional
third-moment assertion. Division by OGC2 gives exactly OGC4.

## Scope and remaining obligations

The immutable original color is essential: after normalization its velocity
still has the original eta-product birth, so the path moments are uniform
independently of rare-color mass. A future-selected reward color need not
have this property. MAL is used on original sublaws with a fixed positive
elapsed-time buffer. The full receiving row and canonical drift remain in
ZAF's collision term; the negative feature work is not spent twice.

Both clocks contain positive inverse powers of epsilon. The usual fixed-time
Gronwall factor is exponential in an inverse power and cannot be inserted
into PFF's logarithmic fine bound as a tight amplification. Changing widths
or adding a recent source requires its own exact derivative/refit terms.

There is a separate improvement, derived during this audit and recorded in
`../notes/alternative_compact_core_affine_risk_and_improved_clock.md`:
dominating the nonnegative affine loss on a structural compact core improves
OGC's coarse lower bound. That new theorem is not part of this frozen-v1
audit and needs its own reconstruction.
