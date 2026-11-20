# A pointwise Student-observed deficit gap on the honest killed cohort

Date: 2026-11-19. Author: `/root/adjoint_duality`.

Status: auxiliary functional theorem candidate; independent audit
requested. This is an every-output version of the new scalar perspective
gap for the SAME original no-large-mark cohort. It uses the truncated
generator plus SENDING killing, after recording its exact equivalence
with the original full generator minus the true receiving exit.

The geometric Student covariance/spread mechanism has antecedents in
KCS26/MAL26, read in full and reconciled in
`duality_student_observed_relative_cohort_moments.md`, blob
`53de48491cca197fec21a7b1fc1d045650522173` (SM). No novelty of every-
output Student covariance is claimed here. The new use is a pointwise
conditional perspective inequality compatible with the bounded entropy
and with the honest original killed-source ledger.

The scalar point profile, Bregman alpha transfer, and stable Gaussian
minorant are the audited inputs in
`challenge_adaptive_normal_forecast_collision.md`, blob
`6131e5f1148e904ea850258aa46e565b4fc030ab` (ANC). The same-history
killed source identity is KG K3--K4 in
`challenge_large_mark_killing_relative_gap_and_affine_pressure.md`,
blob `53f86b5832e0701e60a8f23cdbc1385388faf3ae`.

## 1. Kernel properties, retained under additional spatial heat

Fix N>d and use SM's Student kernel P_delta and
`Q_delta,a=G_(2a)*P_delta`, a>=0. Besides the polynomial translation
comparison, these kernels satisfy uniformly in a

    |grad log Q|<=N/(2delta),
    D2 log Q>=-N delta^(-2)Id,
    |D2 Q|<=C_N delta^(-2)Q.                         (J1)

For P the formulas follow by differentiating
`-(N/2)log(1+|x|^2/delta^2)`. For Q, the score is a posterior mean
of P's score, and its log Hessian is the posterior mean log Hessian
plus a nonnegative score covariance. The absolute Hessian bound also
passes by positive convolution. In particular

    exp[-N|z|/(2delta)]Q(x)<=Q(x-z)
                                  <=exp[N|z|/(2delta)]Q(x).    (J2)

Only bounded displacements are compared exponentially below. No
exponential factor is integrated against the full stable tail.

## 2. A deficit test at one fixed output

Fix h,epsilon,m with epsilon^sigma=h and m epsilon^2<=1. Use scalar
q=1+a_q in (1,2] and ANC's W,C0,F_delta,r0. To avoid confusing the
heat age a with q-1, this note writes `a_q=q-1`.

Choose delta=Lh epsilon and |c|<=h. Fix an output y and a unit
direction eta; eta may be selected differently at every output.
For a finite positive original phase measure mu, write

    P_z=Q_delta,a(y-X-cV),
    nu_y(dV)=int P_z mu(dX,dV), rho_y=nu_y(R^d),
    e_y=E(nu_y), D_y=F_delta rho_y-e_y,
    u_y(V)=first variation of E at nu_y,
    d_y(V)=F_delta-u_y(V)>=0,
    d(z)=P_z d_y(V).                                 (J3)

Here E is the scalar Gaussian/Bessel perspective. Exactly

    d=first variation of D_y with respect to mu,
    int d dmu=D_y,        rho_y>0.                    (J4)

The field y is a fixed parameter in the following source calculation;
no derivative of eta as a function of y is taken.

There are structural S>=1, L>=1, nu_*>0 and B_*<infinity such that,
for EVERY physical truncation radius R>=S and every original even row,

    L_(k,|w|<=R epsilon) d(z)
       >=epsilon^(-sigma)[nu_* C0 P_z-B_* d(z)].      (J5)

The constants nu_*,B_* can be uniform for all L above the specified
lower bound and all R>=S. The reference-density estimate below will
also choose L large relative to the final fixed R. We prove (J5)
before using any killed law.

## 3. Pointwise relative alpha transfer

Fix the source z and set `E_z=d_y(V)/C0`. The scalar component
Bregman identity gives precisely the point-source Hellinger estimate
used in ANC. The spatial factor cancels from that identity.

For an original source shift w, the scalar Gaussian likelihood is
unchanged from ANC, while (J2) bounds its spatial likelihood by
`exp[N|cw|/(2delta)]`. For |w|<=S epsilon and L>=1 this is bounded
by exp(NS/(2L)). Conditional scalar Gaussian integration and Holder
therefore give, with constants depending on the declared finite S,

    qW|alpha(z+(0,w))-alpha_*(z+(0,w))|
       <=C_S C0 P_z(E_z/a_q)^(a_q/q),               (J6)

where alpha is the positive scalar part of the first variation,
including P at its receiving source, and alpha_* uses the point prior
at the original source velocity. For |w|<=epsilon, the same estimate
with source derivatives of order j<=2 has an extra epsilon^(-j).
Indeed spatial derivatives of P/P are bounded by J1, while scalar
Gaussian derivatives are the usual Hermite factors. No output-weight
Holder contraction or spatial density derivative is needed here.

The exact point alpha profile is

    alpha_*(z+(0,w))=P_(z+(0,w))A(eta.w),
    A(0)=F_delta/W,
    A(s)<=A(0),
    A(s)/A(0)<=C_A exp[-a_q s^2/(2(q+1)epsilon^2)].   (J7)

All constants are uniform over the unit direction and the actual
conditional prior.

## 4. A COMPACT Gaussian-mark positive deficit

Choose a structural R_0>=1 so that a Gaussian mark W_0 of covariance
`R_0^2 epsilon^2 Id` satisfies

    q E[A(eta.W_0)]<=A(0)/64                         (J8)

for every unit eta. The scalar Gaussian formula in J7 permits this.
Choose S>=R_0 with `P(|W_0|>S epsilon)<=1/16`, and then choose

    L>=4NS.                                         (J9)

On the compact mark ball |w|<=S epsilon, J2 gives
`exp(-1/8)P_z<=P_(z+(0,w))<=exp(1/8)P_z`.
Consequently the receiving reference mass on that ball is at least
`exp(-1/8)(15/16)P_z`, whereas the point alpha integral there is at
most `exp(1/8)F_delta P_z/(64qW)`.

Using J6, choose e_*>0 so small that

    C_S(E_z/a_q)^(a_q/q)<=2^(-1/2)/16,
    E_z<=2^(-1/2)/8                                  (J10)

whenever E_z<=e_*. The receiving beta term in d is nonnegative.
Subtracting the sending deficit times the retained Gaussian mass
therefore gives the generous lower bound

    int_(|w|<=S epsilon) G_(R_0^2 epsilon^2)(w)
                         [d(z+(0,w))-d(z)]dw
                               >=(F_delta/2)P_z.     (J11)

The numerical constants above leave more than the stated margin:
the receiving reference is greater than 0.82 P_z, the point-alpha
debit is below 0.018 F_delta P_z, the transfer debit at most
F_delta P_z/16, and the sending deficit at most F_delta P_z/8.

This positive work uses ONLY marks in the fixed compact ball. It is
therefore available inside every actual truncated generator with
R>=S. No Student likelihood ratio is integrated over absent outer marks.

## 5. All adverse paired parts before the original row is used

Since d>=0 globally,

    (delta_w^2 d(z))_-<=2d(z)                        (J12)

for every w, including all marks in the physical truncation.
For |w|<=epsilon, decompose

    d=F_delta P-qW alpha+a_q W beta.

The point alpha comparison A(s)<=A(0) gives

    delta_w^2(F_delta P-qW alpha_*)(z)
                                >=-a_q F_delta delta_w^2P_z.

The positive part of the last spatial second difference is bounded
by `C_N P_z|w|^2/epsilon^2`, using J1--J2 and |c|/delta<=1/(L epsilon).
The alpha-transfer Hessian in J6 pays its error. The source kernel
`P_z phi_epsilon(s-eta.V)` has a uniform lower log Hessian in the
source velocity, by J1. Its positive convolution beta therefore
satisfies the same Gaussian-type lower paired comparison as ANC.
Finally the exact source identity gives

    a_q W beta(z)<=C0 P_z[(3/2)a_q+E_z].

Combining these facts yields

    (delta_w^2 d(z))_-
       <=C_N C0P_z[a_q+E_z+(E_z/a_q)^(a_q/q)]
                                          |w|^2/epsilon^2,
                                                |w|<=epsilon. (J13)

Split the adverse stable integral at r_s epsilon, 0<r_s<=1.
J13 pays the core by
`C Lambda r_s^(2-sigma)[a_q+E_z+(E_z/a_q)^(a_q/q)]`;
J12 pays all exterior marks by `C Lambda E_z r_s^(-sigma)`,
after factoring out `C0P_z epsilon^(-sigma)`. These are bounds on
the NEGATIVE PART before using the original row.

The stable measure dominates `k_(R_0)epsilon^(-sigma)G_(R_0^2epsilon^2)`
on the compact mark ball, with the same explicit k_(R_0)>0 as ANC.
Apply the lower row bound to positive paired parts, J11 to the signed
Gaussian comparison, and the adverse estimates above. Choose r_s
first to absorb the baseline a_q, and then shrink e_* to absorb the
other two terms. This proves a positive near-maximum lower bound

    E_z<=e_* implies L_tr d(z)>=nu_* C0P_z epsilon^(-sigma). (J14)

For larger E_z, write

    d=qW(r0^a_q P-alpha)+a_q W beta-c_a P,
    c_a=qC0-F_delta<=(3/2)a_q C0.

The first two terms are positive convolutions of the source kernel.
Their lower paired bound and J1 pay the small core by
`C Lambda[a_q C0P_z+d(z)]epsilon^(-sigma)`. J12 pays every
remaining negative mark by `C Lambda d(z)epsilon^(-sigma)`.
This yields a global affine lower bound and combines with J14 exactly
as in ANC, proving J5. The proof never uses an upper bound depending
on the outer physical radius R; only its inclusion of the compact
positive mark ball is required.

## 6. Actual killed law: sending debit, not an unproved receiving-tail comparison

Now take KG's original no->R epsilon cohort on [s,s+h], with a fixed
R>=S, and choose c(t)=s+h-t. The exact alive equation may first be
written with the FULL original generator minus the TRUE postjump exit.
Canceling those large-mark receiver contributions gives the EQUIVALENT
equation with generator |w|<=R epsilon and sending killing
`-kappa_t`, where

    0<=kappa_t<=C_(d,sigma)Lambda R^(-sigma)/h.        (J15)

Use this latter representation for the present pointwise-output tests.
The killing acts on d at its sending state. By J4 it costs at most
`C Lambda R^(-sigma)D_y/h`. It does not require comparison of a
Student output likelihood at arbitrarily large receivers.

The instantaneous theorem and the same-history finite-min chain rule
give, for the minimum deficit over unit directions at this fixed y,

    (D_y^star)'>=h^(-1)[nu_* C0 rho_y
                            -(B_*+C Lambda R^(-sigma))D_y^star]. (J16)

The kernel/reference bound is also pointwise. Choose in addition
`L>=NR`. On the ACTUAL retained marks, J1--J2 imply

    |delta_(cw)^2 Q(y-Y)|
       <=C_N(c/delta)^2|w|^2 Q(y-Y), |w|<=R epsilon.

Its truncated stable integral is bounded by
`C_N Lambda R^(2-sigma)L^(-2)rho_y/h`. Sending killing is favorable
for the upper reference derivative. Hence

    rho_y'<=A_R rho_y/h,
    A_R=C_(N,d,sigma)Lambda R^(2-sigma)L^(-2).        (J17)

The full finite-scale chain identities are legitimate without any
phase density: use the original retained-mark approximations and
unchanged alive event, positive segment derivatives, and bounded
continuous tests at this fixed y. Surviving mass is positive and Q
strictly positive. A dense countable set of directions gives the
adaptive minimum; finite endpoint minimizers have the correct lower
chain direction. The argument is uniform in the direction.

## 7. Every-output terminal perspective and geometric consequences

The quotient `z_y=D_y^star/(F_delta rho_y)` obeys

    z_y'>=h^(-1)[nu_*-(B_*+C Lambda R^(-sigma)+A_R)z_y]. (J18)

After the full time h this gives a structural gamma>0 with

    D_y^star(s+h)>=gamma F_delta rho_y(s+h)
                                                   for EVERY y. (J19)

At the terminal time c=0, this is the ordinary Student/heat observation
of current X. All constants are uniform in its additional spatial
heat age a>=0. The statement can first be obtained on a countable dense
set of y and then extended by continuity of the kernel observations
and compact-direction supremum; this removes exceptional-y choices
in time differentiation.

For q=2, the scalar point-deficit estimate gives at every output

    inf_(|eta|=1,b in R)
       E[min(|eta.V-b|^2/epsilon^2,1)|alive, observed X=y]
                                                      >=c gamma. (J20)

If the birth velocity is in the declared epsilon cell, SM gives all
conditional moments at this SAME observation. In particular its
conditional covariance obeys

    c epsilon^2 Id<=Cov(V | alive, observed X=y)<=C epsilon^2 Id. (J21)

The upper bound is around the fixed incoming center and therefore
also bounds covariance. The lower bound follows from J20 by choosing
the conditional mean as each affine center. Both hold uniformly
through the additional spatial heat convolution.

This pays a genuine every-output lower/upper conditional-moment
interface for the selected small-mark cohort. It does not remove
the base Student blur delta=Lh epsilon, extend its h-long history
without new source costs, or yield the target Holder conclusion.
