# A weighted interval risk has exactly zero true middle-gray sink

Date: 2026-11-17 UTC. Author: `/root/receiving_exit`.
Identifier: **ZGR28**, version 1.
Status: exact same-law zero-sink and endpoint lemmas. The full live
Gaussian current remains open. No unrestricted Holder conclusion.

## 1. Remove the actual parent-mass factor, not the receiving point

Use the actual unnormalized posterior label measure mu_y and the
interval losses from BIR28. It is convenient to normalize the losses:

    L_a(f)=[(a-f)_+ +(f-a-(1-delta))_+]/delta,
                                      0<=a<=delta,
    Q_a(y)=int L_a(f) dmu_y,
    B(y)=inf_a Q_a(y).                                  (ZGR1)

The reference omega(y) is any fixed positive probability density
independent of the actual population. It may be a predeclared evolving
nominal stable reference convolved with the SAME actual Gaussian, as
in EPT28. Its changes belong to its own explicit current and it is
not refitted after a receiver or a kill. Define

    E_(p,delta)^omega=int omega(y)^(1-p) B(y)^p dy,
                                             0<p<1.    (ZGR2)

There is no actual parent density P factor in this expression.
The functional is finite, concave, monotone and degree p in the actual
label measure. Holder gives E<=mu(1)^p because B<=P and int omega=1.
The reference is a deterministic weight in the functional; it does
not replace the original kinetic prior or any of its conditional laws.

## 2. Literal zero debit at every middle-gray receiver

Every candidate loss vanishes on the SAME middle interval:

    L_a(f)=0 for all a in [0,delta]
                       whenever delta<=f<=1-delta.      (ZGR3)

Let nu be any actual positive receiver submeasure supported on those
label values, with its true phase coordinate, time and overshoot
retained. For every output y and every candidate a,

    int L_a(f) g_C(y-z) dnu(z,f)=0.                     (ZGR4)

Consequently deleting nu from the actual pre-deletion population
changes NONE of the Q_a, changes neither B nor ZGR2, and has exactly
zero entropy debit. This is a literal finite-difference identity, so
it remains valid at time atoms, for a singular receiver measure, and
where B=0. It does not multiply an infinite derivative by zero or
use a normalized receiving posterior.

The same assertion holds when a physical jump is treated as its true
arrival followed by killing: its tentative arrival has zero weight
in every Q_a whenever its actual post-jump F is in the middle interval.
The actual physical jump current and all other signed source terms
are still retained. The assertion is only that the subsequent sink
is identically zero for this functional.

Choose the loss parameter delta strictly below the lower end of a
native gray-threshold averaging band. Then every continuous first-gray
entry and every jump whose actual receiver is in that middle band
satisfies ZGR3. Overshoots to the OPPOSITE endpoint region need not
satisfy it and are not discarded. True spatial-box exits need not
satisfy it either. Those obligations remain exactly as in the native
stopping ledger. The loss parameter is fixed before the observation
horizon is varied; a moving loss parameter would add its own term.

For contrast, the degree-one BIR perspective is P^(1-p) B^p. Its
actual mass derivative at a zero-loss receiver is
`(1-p)(B/P)^p`, which is generally positive. Thus the zero-sink identity
is a property of the precisely declared ZGR functional, not of every
powered interval risk or of an independently renormalized live law.

## 3. The actual coarse and fine faces survive this normalization

For the original immutable bit I,

    B^I(y)=min(P_0(y),P_1(y)).                          (ZGR5)

The same Lipschitz argument as BIR gives, for live F and original I
on one joint actual population,

    |E^omega(F)-E^omega(I)|
       <=[int |F-I|dmu /delta]^p.                      (ZGR6)

Indeed the pointwise risk difference is bounded by the Gaussian
backprojection of |F-I|/delta. Apply |x^p-y^p|<=|x-y|^p and Holder
against the fixed probability density omega. No phase density of mu
or posterior normalization is used.

At the coarse face, fixed compact original color cores and a fixed
positive reference on a compact output box imply E^omega(I)>=c_p>0.
With native error O(alpha) and delta=c alpha log L,
`L=log(1/alpha)`, the difference in ZGR6 is O_p((log L)^(-p)).

At a fine Gaussian face, suppose the same-time sharp modulus implies
that all true-box latent points with standard Gaussian noise at most M
have label diameter less than 1-delta. The single optimal interval at
each output then contains those labels, and B is bounded by the BAD
posterior mass. Its integral is at most

    e_bad<=C exp(-cM^2)+e_box.

Holder with omega now gives the particularly simple exact bound

    E^omega_fine<=e_bad^p.                             (ZGR7)

Taking `R_f=L^(-K_f)` and `M^2=B_0 log L` gives an arbitrary fixed
polynomial-log rate `C_p L^(-c B_0 p)` after the fixed-alpha classical
and true-box limits, with delta chosen below the sharp gap as in BIR.
The fixed reference does not reduce that rate.

## 4. The remaining source is real and has not been paid

At a differentiable active interval a_y with B(y)>0 the actual
population derivative is

    ell_y(f)=p omega(y)^(1-p) B(y)^(p-1) L_(a_y)(f).    (ZGR8)

It vanishes for a middle-gray receiver, but its derivative in the
live label need not vanish at a sender. Let
`beta_y=p omega(y)^(1-p) B(y)^(p-1)`. The SAME-sender live correction
on an actual mark is exactly

    beta_t [L_(a_t)(f+D)-L_(a_t)(f)-D L'_(a_t)(f)]
        +D[beta_t L'_(a_t)(f)-beta_s L'_(a_s)(f)],      (ZGR9)

in addition to the signed drift
`int beta_y L'_(a_y)(f)b_F dmu_y dy`.
The first term is the nonnegative true receiving convex remainder.
The second is the still-unpaid shifted active-loss gradient. The
reference's own physical and Gaussian derivatives must be retained.
The differentiability/regularization conventions of BIR v2 apply;
an a-penalty must be part of the regularized loss itself.

In particular zero receiving debit does not prove a complete current,
and endpoint continuity ZGR6 does not bound the integrated source.
An ordinary positive floor or positive padding of each loss destroys
the exact zero in ZGR3 unless the padding is kept outside the actual
population and its resulting contribution is accounted for explicitly.
This is the next precise current/source interface, not a hidden
regularization claim.

Sources: BIR28 v2 `8b97810a7ae47aa189bde262b54da20a8afab857`;
EPT28 v2 `26f10ae6d60fdf826302cda310551bfc3f53124a` for the separately
specified nominal reference; CPB v2 `9c264371414cff9e6206dfe9c9abb6c36147c00d`
and GEC27 v1 `7adf0764a24d1fc4ee58d9aa92308c91dd8d2b50` for the exact
native limit order and true receivers. All zero-sink identities above
are derived directly from the losses and do not require a new law.

Fixed authorized window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
