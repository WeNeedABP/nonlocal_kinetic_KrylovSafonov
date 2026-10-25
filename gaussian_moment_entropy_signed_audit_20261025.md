# Whole review of the Gaussian moment-entropy Fisher identity

Reviewer: `/root/uniform_switching`, 2026-10-25.
Verdict: **NO_GAP_FOUND** for GMS1--GMS4 in
`gaussian_moment_entropy_signed_20261025.md`, frozen Git blob
`212afd9888c6dbc2e5a824e18e0809621522a75c`.
This is an auxiliary retained-jump, non-killed-law statement at positive
smoothing, with its stated entropy and boundary-flux qualifications.

## Provenance

The reviewer authored the earlier physical moment cancellation US2 and
knows its separate instantaneous flux obstruction. The Gaussian Fisher
identity and the sixth-moment closure in GMS were not supplied by this
reviewer and were reconstructed from the written source. The shared US2
provenance is disclosed; no target verdict follows from this review.

## Complete reconstruction

The non-killed retained-jump convention makes all polynomial moments used
here legitimate. The velocity process has zero symmetric drift and bounded
jumps. Its second-moment rate lies between the stated a_* and a^*; Gaussian
spatial averaging preserves these inequalities. A sixth-moment estimate
follows either from the bounded-jump martingale inequalities or directly
from the even expansion of (V+w)^6: its generator is bounded by
C(1+|V|^6). Gronwall and velocity localization give the claimed finite
time-window bound. This argument does not require a full stable sixth
moment and does not insert killing into the reference law.

At positive time the global velocity variance is strictly positive by its
second-moment martingale identity. Multiplication of the phase law by the
strictly positive Gaussian leaves the velocity null sets unchanged.
Consequently its normalized velocity posterior cannot have zero variance
unless the global velocity law is a point mass. This verifies S>0 at the
points where the entropy is evaluated. Local positive-time chain rules are
therefore justified in the stated positive variables. The integrated
statements remain conditional on finite entropy and the displayed flux
removal; these do not follow automatically from an arbitrary heavy-tailed
spatial initial law's sixth velocity moment, and the source does not claim
that they do.

From mass, momentum and pressure balance one obtains
D_t log m=-u_x and
D_t log S=A/(mS)-c3_x/(mS)-2u_x. The two compression terms in
log(m^2/S) cancel. Rewriting c3_x/S as
partial_x(c3/S)+c3 S_x/S^2 gives exactly GMS2.1, including the sign of
the flux u e-c3/S.

For the auxiliary heat equations of m,j,q, quotient differentiation gives
H u=(m_x/m)u_x and H S=(m_x/m)S_x+u_x^2. Applying H to
2m log m-m log S cancels the mixed m_x S_x terms and gives

    -m_x^2/m-m u_x^2/S-(m/2)S_x^2/S^2,

as stated. The corresponding Hessian quadratic form in arbitrary linear
moment directions is twice the negative of this heat defect. It is
nonnegative, proving convexity on the stated moment cone. The alternate
Gaussian minimum-entropy explanation has the same normalization up to a
linear mass term.

Cauchy--Schwarz gives (E Z^3)^2<=E Z^2 E Z^4 and
E Z^4<=sqrt(E Z^2 E Z^6). These imply precisely
c3^2/(mS^2)<=sqrt[(m/S)(mM6)]. The first Young inequality uses
the factors sqrt(m)S_x/S and c3/(sqrt(m)S), leaving theta/4 of the
S-gradient Fisher term. The second Young inequality absorbs a_*/2 times
m/S and leaves C mM6/(a_* theta^2). Combining the physical and auxiliary
identities leaves the positive S-gradient coefficient theta m/4, together
with the other two Fisher terms. Every coefficient and sign in GMS3.2
therefore checks.

The integrated estimate drops only nonnegative Fisher terms. Jensen's
inequality for u and |v-u|^6<=32(|v|^6+|u|^6) give the claimed bound of
int mM6 by a constant times the actual sixth velocity moment. Thus this
remainder is closed in the changed reference-law model and is not an
uncontrolled conditional moment.

Finally, m^(3/2)=sqrt[(m^2S)(m/S)] is exact. It explains why an actual
zero-smoothing trace bound for D would combine with the quadratic pair
budget to give a density power. GMS correctly does not infer that trace
from a positive-smoothing inequality: the a-transport has the unfavorable
direction, the entropy is unbounded, and its paid source grows as
theta^(-2). Killing and completed-history laws would add new terms and
are explicitly excluded from this certificate. No repair was requested.
