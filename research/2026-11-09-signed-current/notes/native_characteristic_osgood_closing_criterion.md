# An Osgood closing criterion on the native deterministic characteristic

Date: 2026-11-09 UTC. Author: `/root`.
Abbreviation: **NOC**.
Status: **proved conditional closing criterion; the full-current
hypothesis remains unproved**.

DCA16 asks for an integrable linear risk clock. JGR pays one component
with a risk-times-logarithm term instead. The native deterministic
faces also close under that weaker nonlinear form, with an explicit
power modulus and only an averaged error bound. This note records the
exact useful criterion. It does not transfer the hidden-age JGR
component to DCA or estimate the other terms of either full current.

## 1. Same actual risk and the two established faces

Use the DCA/NDC first-source law, observed birth time, and fixed
interval L in [L_0,2L_0]. Define

    r_L(tau)=Risk(M_(L-tau) C_tau),       0<tau<L.

The first-event cohort has mass at most one, so 0<=r_L<=1/4.
Both endpoint statements are those of DCA/NDC, for almost every L:

    limsup_(tau downarrow0) r_L(tau)<=f_L,
    lim_(tau upward L) r_L(tau)>=c_0>0,

    int_(L_0)^(2L_0) f_L dL<=4 L_0 D+D/f_H.       (NOC1)

Here f_L=Risk(M_L V_H), hence 0<=f_L<=1/4. The same native budget D,
fixed genuine observation-channel rate f_H, and fixed structural
coarse floor c_0 are kept. No cap, changed prior, or new stopping is
introduced. NDC makes these faces legal for every stable order with
the natural Student, under its exact same-prior hypotheses.

## 2. A sufficient nonlinear full-current bound

Fix M=8 and write Phi(r)=r log(M/r), with Phi(0)=0.
Suppose that the FULL same-prior current satisfies, in distributions
on each characteristic,

    d r_L <= [a_L(tau) r_L
                    +b_L(tau) Phi(r_L)] d tau +e_L,

    a_L,b_L>=0,
    int_0^L a_L<=K_a,        int_0^L b_L<=K_b,      (NOC2)

where e_L is a nonnegative finite measure. A signed error can be
replaced by its positive part. The constants K_a,K_b are uniform in
L and the native family, and the error is required only to satisfy

    E_D:=int_(L_0)^(2L_0) e_L((0,L))dL ->0
                                          as D ->0. (NOC3)

No inequality for the absolute current is required. In particular
its favorable physical square may be used in proving NOC2 and is
not discarded as part of this criterion.

Set theta=exp(-K_b), which is strictly positive and independent of D.
Then NOC1--3 imply the quantitative bound

    L_0 c_0 <= C L_0^(1-theta)
                 [4 L_0 D+D/f_H+E_D]^theta,
    C=M^(1-theta) exp(K_a).                       (NOC4)

This contradicts D tending to zero. Thus a full-current estimate of
form NOC2 would close the same native contradiction as DCA16. The
linear criterion is the special case b_L=0.

## 3. Proof with the entire positive error measure retained

Fix L and put E=e_L((0,L)). First suppose E<=1. On a positive
parameter strip introduce the future-error correction

    y(tau)=r_L(tau)+e_L((tau,L)).                   (NOC5)

Use compatible right-continuous representatives at atoms. Then
dy=dr_L-e_L, and the positive atoms of dr_L are canceled by the
corresponding tail drops. All remaining jumps of y are downward.
Since 0<=y<=5/4 and Phi is increasing on [0,5/4], NOC2 gives

    d y <= [a_L y+b_L y log(M/y)]d tau.             (NOC6)

The scalar comparison remains valid with downward jumps: integrate
the measure inequality on a positive strip and compare with the
absolutely continuous scalar supersolution. Equivalently regularize
positive initial data and use its monotone scalar flow. Its Osgood
modulus has divergent integral at zero, so the zero initial value
case follows by decreasing positive initial values to zero.

For positive values put z=log(M/y). The upper comparison equation
has z'=-a_L-b_L z. Solving that linear equation, or using it as a
lower comparison for z, gives on any positive strip [epsilon,tau]

    y(tau)<=M exp(int_epsilon^tau a_L)
            [y(epsilon)/M]^(exp(-int_epsilon^tau b_L)).
                                                        (NOC7)

Because y(epsilon)/M<1 and the latter exponent is at least theta,
the right side is at most C y(epsilon)^theta. Let epsilon decrease
to zero using NOC1 and the increasing full error tail. Then let tau
increase to L. This proves

    r_L(L-)<=C(f_L+E)^theta.                       (NOC8)

All endpoint passages use upper limits of the actual same-prior
risk. No uniform observation modulus or equality of risks under
weak convergence is assumed. The finite positive variation bound
from NOC2 supplies the appropriate one-sided representatives; the
already established coarse limit is unchanged.

If E>1, NOC8 holds directly from r_L<=1/4 and C>=1. Thus the same
bound is valid for almost every L without selecting a common good
age across different native laws. Concavity of x to the power theta
now gives

    int_(L_0)^(2L_0) r_L(L-)dL
       <=C L_0^(1-theta)
                  [int_(L_0)^(2L_0)(f_L+E)dL]^theta.

Insert NOC1 and the coarse lower bound to obtain NOC4.

## 4. Which clocks this permits, and what is still unproved

The criterion permits, for example, a coefficient proportional to
1+|log tau| in front of either r or r log(M/r), because that clock
is integrable over every fixed characteristic interval in the stated
compact range of L. It also permits any other nonnegative integrable
clock with the same uniform integral bounds. It does not permit the
unpaid critical 1/tau clock in BPC by calling its coefficient small.

JGR's separately proved oblique component has precisely an integrable
logarithmic copy clock and an Osgood risk dependence in its own
hidden-age setting. NOC does NOT identify that law with the DCA law,
extend JGR's split natural-Student formula below its stated stable
order, or assert that the remaining terms share its bound. It shows
that an Osgood full-current estimate, if established on the genuine
native characteristic with its own faces, would suffice.

The next executable mathematical task is still to estimate the
complete DCA/NDC current or a correctly reserved equivalent such as
FBC's residual. NOC2 is a less restrictive target than a uniform
linear risk bound; NOC3 still requires every positive error to vanish
after the prescribed native and age averaging limits.

Exact inputs:

- DCA, deterministic_first_source_ages_and_paid_copy_faces.md,
  e84ea6dec7d61ccef9a2b2b6c5cadbf5b229b646.
- NDC, natural_student_all_order_deterministic_characteristic.md,
  8051538753ced208baf029f70db0987ca50bc181.
- JGR, signed_stable_commutator_same_gamma_prior_and_oblique_payment.md,
  e6b9b6343f6c1e8cbc2a6dd952655fd29e34fde1, as motivation for the
  admissible nonlinear clock, not as a proof of NOC2.
