# Audit of the fixed-ground physical payment for the coevolving bridge

Date: 2026-11-15 UTC. Auditor: /root/lag_flux.
Verdict: **NO_GAP_FOUND for CVP version 2, in its explicitly conditional scope**.
This is an independent written mathematical audit, not formal verification.
The signed terminal-dilation estimate CVP5 and the exact target remain open.

## Exact object and dependencies

Audited source: `../notes/fixed_ground_physical_payment_for_the_coevolving_velocity_bridge.md`,
CVP version 2, Git blob `5af623dcc8e27e37fc38c7a88b33c495aadc1dc9`.
The proof was checked against the complete applicable sections of:

- KCO version 2, `7ea22b4fa7b4aa2a0b4716b7de911d9b9b84816e`;
- RKP version 1, `d2e192bdf1acc218c770f314434f07260a7b53a8`;
- RKR version 1, `bab46f6afa2c623590d1bcb012530cd2bbad71a4`.

The auditor authored KCO's kernel construction and moment proof. Thus this
review independently checks CVP's new physical transfer and integration;
it is not an independent second audit of all KCO premises. Root's separate
KCO audit is the appropriate written audit for those premises.

## 1. A genuine issue in version 1, and its precise repair

The original CVP version 1, blob
`00c12764b233ccd2b55ff1c27bd84c37a7b3dcb6`, appended the separate PRC
terms `-D_sm+C_sm-R_lg` to RKP7's complete frozen-row kernel representation.
RKP7 already equals the whole physical current. Appending those terms
double-counted part of the same current. The auditor identified and reported
this issue before accepting the reduction.

Version 2 deletes the extra terms and preserves version 1 at
`../versions/fixed_ground_physical_payment_v1.md`. Its retained negative
forms are obtained only by the constant-core/residual decomposition of RKR.
This is the valid argument: applying the whole-row RKP upper bound and then
appending already-spent dissipation would not prove CVP1.

## 2. Ground admissibility and parameter order

For the fixed normalizer `Z_*=K_(b_*)*k_*`, positive convolution gives
`|D^j Z_*|<=C_j Z_*`, j=1,2, with the same constants as the soft terminal.
Together with the Student ground this gives the required first two relative
derivative bounds for `b=g/Z_*`. Bounded-translation ratios follow by
integrating the log-gradient. The constants do not depend on `b_*`.
KCO17 also makes b bounded and positive; the absolute bound may depend on
`b_*`, as CVP states.

RKP's proof uses only the relative derivative/translation constants when
choosing its one-sided constants. The ground's absolute bound is used for
full-tail existence, not in a nonhomogeneous constant in RKP4. It is therefore
legitimate to choose the structural acceleration A first and then choose
`b_*>AH`. No circular dependence was found.

The coevolving `k_a` has the same first two relative derivative bounds as
`k_*`, uniformly in a, by its positive probability convolution. Hence RKR's
constant-core argument applies to the new ground
`G(v;y)=b(v)k_a(v+y)` and to the new experiment's own posterior.

## 3. Same-law receiving identity and full tails

At a positive symmetric physical cutoff, shifting only the reference
variable in the complete incoming integral gives precisely the displayed
kernel representation in CVP v2. The coefficient remains
`q(t,X,V,w)`, frozen at the actual original sender. Neither it nor the parent
law is shifted or differentiated.

For the full large-mark passage, positive Fubini and KCO14 give exactly

    b(V+w) int K_a(W-V-w)k_a(W)dW = g(V+w).

This is sufficient for receiving integrability because g is bounded and
the original large-mark rate is finite. It does not require the coevolving
terminal to retain a soft-exponential tail. At a fixed positive reference
floor the paired-small relative kernel and ground bounds give an integrable
`|w|^2` majorant against the original even stable row. KCO18 with p=1 is
available for every d>=1 and pays the first W moment used in transport.
These are the actual full receiving terms of the new experiment.

Splitting `q=lambda_0/2+(q-lambda_0/2)` is legal without changing its law,
reference measure, or posterior. RKR5 applied to the constant part and RKP4
applied only to the elliptic residual yield CVP1. Comparing each nonnegative
form with its full-q version gives exactly
`c_sm=lambda_0/(4 Lambda_0)` and `c_lg=lambda_0/(2 Lambda_0)`.
The original row's conditional coefficient/color covariance is not asserted
to vanish.

## 4. Characteristic signs, critical clock, and conditional implication

The parent normalizer is fixed in reference age. On `a=A tau`, the exact
lower-age derivative and kinetic dilation give `-(sigma+1)L/tau-D/tau`.
The actual backward terminal derivative is
`-A E_N[(A_a k_a)/k_a (I-u)^2]`. These agree with KCO20 and have the
signs displayed in CVP3. The literal positive birth derivative enters the
backward characteristic with sign `-S`.

KCO21 bounds the additional terminal term by
`c(tau)R`, with
`c(tau)=1/[tau exp(CA tau) E_1(CA tau)]`.
Because `E_1'(x)=-exp(-x)/x`, the stated integrating factor has

    omega'/omega = -c(tau)-C_0-C_2.

Choosing `A>=2C_1/(sigma+1)` leaves at least half of the lower-age
payment, so CVP4 follows. Its integrated algebra requires CVP5 for the same
posterior and the same full physical forms. If that estimate is supplied
with the stated native uniformity, the true zero-mass initial face and
buffered source floor produce the logarithmic lower-risk alternative.
KCO's constant native fine budget then provides the claimed contradiction
in the inherited fixed-prefix/native limit order.

That last implication is conditional. No estimate of D, hidden-X
cancellation, common observed-F channel, or target theorem was smuggled into
this audit. CVP5 is still the exact remaining mathematical obligation.

