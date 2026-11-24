# The complete smoothed jump entropy current and a signed cancellation

Date: 24 November 2026 UTC. Author: `/root/repository_state`.
Identifier: **PEC38**, version 1.
Status: written exact finite-annulus physical identity, explicit scalar
coefficient-error inequality, and a fixed-prior cancellation diagnostic.
No occupation estimate or target regularity theorem is claimed.
Independent audit requested.

## 1. Scope and relation to RSV38

RSV38,
`occupation_resonant_shell_variance_telescope_obstruction.md`,
blob `6f0ee162f5a82684046ab1c6abddfc1b1d56fb71`, proves that a genuine
normalized radial Gaussian coefficient variance can lose a fixed amount
at every small age, even after natural shell centering. Its age integral
therefore need not have a bounded density-power boundary payment.

That is a coefficient-potential obstruction, not a computation of the full
physical entropy. This note retains that distinction and calculates the
physical current exactly. In the same example the oscillatory coefficient's
physical entropy current is zero. Consequently a proof that first replaces
the signed physical current by the positive coefficient variance can lose
a mathematically decisive cancellation.

The exact target remains the marked problem in `launch_message.txt`, blob
`524f80602f92cc3a7529e4dff5a6d3a849de0c50`. All rows below are even at their
own source; no symmetry between source and receiver is assumed.

## 2. Actual progressive rows and Gaussian smoothing

Consider the sheared kinetic state Z_t=(X_t-tV_t,V_t). A velocity mark w
acts on Z_t by h_t(w)=L_t w=(-tw,w). Let mu_t be its actual finite law.
For a progressively measurable even jump row a_t(w) in [lambda,Lambda],
define the coefficient-valued measure

    Q_(t,w)(E)=E[a_t(w) 1_(Z_t in E)].               (C1)

It is absolutely continuous with respect to mu_t, with a version q_t(z,w)
in [lambda,Lambda] that is even in w. The disintegration is with respect to
the actual law, not a Markov assumption on the original progressive row.
For the finite-annulus identity below, mu_t is the actual law of the common
finite symmetric mark-annulus approximation E, on intervals where its
ordinary weak forward identity holds. If mu_t instead denotes a full-mark
law, the literal complementary-mark current must be added to (C3). No
receiving tail is dropped from an identity asserted for the full law.
This distinction avoids any assertion of an unproved infinite-mark limit.

For a differentiable positive deterministic Gaussian covariance Gamma_t,
put

    P_t=K_(Gamma_t)*mu_t,
    A_(t,w)=K_(Gamma_t)*Q_(t,w),
    R_(t,w)=A_(t,w)/P_t in [lambda,Lambda].           (C2)

The weak jump generator identity followed by Gaussian convolution gives

    partial_t P_t(y)
      =int_E [A_(t,w)(y-h_t(w))-A_(t,w)(y)]nu_sigma(dw)
                         +(1/2) dot Gamma_t:D^2 P_t(y). (C3)

Evenness permits the paired interpretation. The shearing already removed
the original kinetic transport; no further transport commutator or derivative
of q in phase, time, or mark occurs in (C3). Formula (C3) also describes an
instantaneous frozen-prior current when no evolving law is being asserted.

## 3. Exact paired physical density-power identity

Fix 1<gamma<2 and set delta=gamma-1. For one time and one mark, abbreviate

    u=P(y),       v=P(y+h),
    r=R_w(y),     r'=R_w(y+h).

Pairing w with -w and translating y gives the exact physical contribution
to d int P^gamma/dt:

    J_gamma=(gamma/2) int_E int
                  (r u-r' v)(v^delta-u^delta)dy nu_sigma(dw). (C4)

To verify the coefficient, the unpaired expression is
gamma int r u[P(y+h)^delta-P(y)^delta]dy. Its paired translate is
gamma int r' v[P(y)^delta-P(y+h)^delta]dy. Their average is (C4).

The covariance contribution has its own exact identity

    Copy_gamma=-(gamma delta/2) int P^gamma
                 (grad log P)^T dot Gamma_t grad log P dy. (C5)

Thus the complete current is J_gamma+Copy_gamma. In a backward shrinking
Gaussian, dot Gamma is negative, so the corresponding copy term is positive;
it must not be silently discarded. Actual covariance, rather than half the
covariance, is the convention in (C3)--(C5).

For reference, symmetrizing only the row yields

    (r u-r' v)(v^delta-u^delta)
       =-[(r+r')/2](v-u)(v^delta-u^delta)
        -[(r'-r)/2](u+v)(v^delta-u^delta).           (C6)

The first term is favorable and the second is the exact signed coefficient
commutator. It uses the same physical receiver and the same smoothed original
law. Replacing it by a generic nonnegative coefficient-variance integral is
an inequality with potential loss, not an identity.

## 4. A contrast-localized scalar inequality with an explicit small-power factor

For any u,v>0, r,r' in [lambda,Lambda], and 0<delta<1, define

    C_*=(2Lambda-lambda)/(2lambda^2).

Then

    (r u-r' v)(v^delta-u^delta)
      <=-(lambda/2)(v-u)(v^delta-u^delta)
        +C_* delta (r-r')^2 max(u,v)^(1+delta).      (C7)

**Proof.** By exchanging endpoints it is enough to assume v>=u. Write
theta=1-u/v in [0,1). Adding the displayed Dirichlet reserve to the left gives

    v^(1+delta) [(r-r')-(r-lambda/2)theta]
                                      [1-(1-theta)^delta]. (C8)

If its first bracket is nonpositive there is nothing to prove. Otherwise
r>r' and

    theta<(r-r')/(r-lambda/2)
          <=(Lambda-lambda)/(Lambda-lambda/2)
          =:theta_*<1.

The mean-value formula gives

    1-(1-theta)^delta<=delta theta/(1-theta_*).

Also

    theta[(r-r')-(r-lambda/2)theta]
                 <=(r-r')^2/[4(r-lambda/2)]
                 <=(r-r')^2/(2lambda).

Since 1/(1-theta_*)=(2Lambda-lambda)/lambda, (C7) follows. This proof
uses neither a density lower bound nor a derivative of the coefficient.

Substituting (C7) into (C4) retains a genuine physical Dirichlet reserve:

    J_gamma <=-(gamma lambda/4) int_E int
                         (v-u)(v^delta-u^delta)
       +(gamma delta C_*/2) int_E int
                         max(u,v)^gamma (r-r')^2.    (C9)

All integrals have the same dy nu_sigma(dw) measure. In particular the
coefficient-square error has the small factor gamma-1. The difficulty found
by RSV is that a proposed *uniform age integral* for this kind of error can
still be false; the small factor alone does not make an infinite logarithmic
age budget finite.

There is a useful exact localization before taking this square bound. If
v>=u and the original left side of (C7) is positive, then ru>r'v and

    1<=v/u<r/r'<=Lambda/lambda.                     (C10)

If v/u>2Lambda/lambda-1, even the residual after retaining the lambda/2
Dirichlet reserve in (C7) is nonpositive. Thus very separated density levels
do not cause the adverse coefficient current. This is a density-pair
localization, not a source-coefficient regularity assumption.

## 5. The resonant row's oscillatory physical current is exactly zero

Use the same fixed Gaussian prior mu and row as RSV:

    q(z,w)=m+e sin(v_1/|w|).

Let Gamma be any centered positive Gaussian covariance, including the
kinetic family used there. The prior mu and P=K_Gamma*mu are even under
z->-z. The signed coefficient measure sin(v_1/|w|)mu(dz) is odd, so its
Gaussian convolution A_w^osc is odd. Its paired translation

    A_w^osc(y+h)+A_w^osc(y-h)-2A_w^osc(y)

is odd too. The entropy test P(y)^delta is even. Therefore, for every
physical mark, the oscillatory contribution to (C4) is exactly

    (gamma/2) int P(y)^delta
          [A_w^osc(y+h)+A_w^osc(y-h)-2A_w^osc(y)]dy=0. (C11)

The equality is valid for arbitrary h, not just small marks. It survives
integration on every symmetric annulus. The remaining constant-row part is

    J_gamma^constant=-(gamma m/2) int_E int
                         (v-u)(v^delta-u^delta)<=0. (C12)

RSV nevertheless proves that this same row has a strictly positive
normalized coefficient-potential amplitude drop at every sufficiently small
age. Natural shell centering leaves that drop unchanged at leading order.
Thus the divergent coefficient-variance budget is not the physical entropy
growth in this example. In (C6), the signed pieces needed for (C11) must be
kept together; passing immediately to (C9) loses their cancellation.

The example is a frozen-prior diagnostic. It does not assert that the
symmetric Gaussian prior stays symmetric or stationary under this odd
coefficient row. Its use here is to distinguish exact instantaneous currents
from auxiliary upper estimates, and to test a proposed universal comparison.

## 6. Remaining occupation interface

Equations (C3)--(C6) give the actual physical equation from which a progressive
jump occupation proof must start. Equation (C9) is a legitimate finite-annulus
small-power estimate, but combining it with the normalized radial variance
potential and a bounded fine-edge telescope is blocked by RSV.

A genuinely new route must retain enough of the signed relation between
the density increment and the coefficient increment to pay the radial
scale-replenishment term. Shell normalization, scalar centering, and natural
sourcewise shell centering alone do not do that. No mark derivative of q may
be assumed. Full-mark passage must retain the complete current and the
literal covariance copy, with any additional regularization estimates stated.

Next executable test: find a signed amplitude potential for the exact second
term of (C6), or a density-level decomposition exploiting (C10), whose boundary
is controlled by the *same* density-power fine edge. If that potential freezes
a coefficient or an entropy test that in fact changes with the auxiliary
covariance, its missing variation must be included explicitly.

