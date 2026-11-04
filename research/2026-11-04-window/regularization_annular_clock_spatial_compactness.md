# Strong spatial compactness from the annular clock phase estimate

Date: 2026-11-04. Author: `/root/kinetic_regularization`.
Abbreviation: ASC. Status: complete auxiliary candidate; independent
audit requested. The conclusion concerns one-dimensional finite-annulus
processes and does not extend the original stable target's scope.

Input APK: `regularization_annular_clock_phase_krylov.md`, frozen blob
`52ab23e3945f20880e2fae17bb09eb3d8a42176e`, independently audited in
`challenge_audit_annular_phase_clock.md`, blob
`b2c0e12eeaed3863b11de78432d99d2af68a506d`.

Primary averaging input, checked in full at the source:
B. Perthame and P. E. Souganidis, *A limiting case for velocity
averaging*, Ann. Sci. ENS 31 (1998), 591--598,
<https://www.numdam.org/item/10.1016/s0012-9593(98)80108-0.pdf>.
Theorem 2 gives compact velocity averages for L^p-bounded solutions
with compact L^p data inside one full spatial derivative and any fixed
finite number of velocity derivatives. Remark 4 following Theorem 1
explicitly permits a full time derivative in the source as well.
Below we reduce finite-measure sources to exactly that stated interface.
We do not silently invoke an averaging theorem with measure data.

## ASC1. A measure-source reduction for velocity averaging

Put `y=(t,x)` in R^2 and `T=partial_t+v partial_x`. Suppose f_n are
uniformly bounded in L^p(R^2_y x R_v), p>1, with support in one fixed
compact set. Suppose, in distributions,

    T f_n=sum_(j=0)^m partial_v^j nu_(j,n),            (ASC1)

where every nu_(j,n) is a finite signed measure supported in a fixed
compact set, with uniformly bounded total variation. Then for each
smooth compactly supported velocity test phi, the averages

    a_n(y)=int f_n(y,v) phi(v)dv

are strongly precompact in L^r_loc(R^2), for each
`1<r<min(p,2)`.

Here is a reduction to the cited theorem. Choose a smooth Fourier
cutoff chi on R^2, identically one near the origin, and let P_hi have
symbol `1-chi(xi)`. The averages of `(1-P_hi)f_n` are already compact
locally: convolution in y by the Schwartz low-frequency kernel gives
uniform bounds on their y derivatives, and the original averages are
bounded in L^r with compact support.

For each coordinate ell in {t,x}, let K_ell be the convolution kernel
whose y-Fourier symbol is

    -i xi_ell |xi|^(-2) [1-chi(xi)].                  (ASC2)

Then `sum_ell partial_(y_ell) K_ell=P_hi` as operators. Since the
low-frequency singularity was removed, K_ell decays rapidly at infinity.
Near the origin it has at most the order-one Riesz-potential singularity
`C/|y|` in dimension two. Therefore

    K_ell belongs to L^r(R^2),   1<r<2.              (ASC3)

Let `J(v)=exp(-|v|)/2`, so `(1-partial_v^2)J=delta_0`, and set

    H_(j,ell,n)=(K_ell tensor J)*nu_(j,n).            (ASC4)

The kernel `K_ell tensor J` belongs to L^r(R^3). Its translations are
continuous in L^r. Convolution with the uniformly bounded measures
therefore gives uniformly translation-continuous H_(j,ell,n) in L^r.
Their tails are uniformly small because the measures have a common
compact support and the fixed convolution kernel belongs to L^r.
The Frechet--Kolmogorov criterion proves that every such family H is
strongly precompact in L^r(R^3).

Applying P_hi to ASC1, which commutes with T and with velocity
derivatives, gives the exact identity

    T(P_hi f_n)
       =sum_(j,ell) partial_(y_ell)
             [partial_v^j H_(j,ell,n)
                         -partial_v^(j+2) H_(j,ell,n)]. (ASC5)

The high-frequency f_n are bounded in L^r, because the original f_n
are compactly supported and bounded in L^p, and P_hi is bounded on
L^r. The data H in ASC5 are compact in L^r. The cited Theorem 2 and
its time-derivative remark now apply. A finite sum of velocity derivative
orders is covered by its proof: the small-parameter decomposition has
one term for each summand, all bounded by the estimate at the largest
finite derivative order. Thus the velocity averages of P_hi f_n are
compact in L^r. Adding the low-frequency averages proves ASC1's claim.

This proof also explains the role of p>1. A phase measure concentrated
on a velocity graph does not supply the L^r-bounded f needed in ASC5.

## ASC2. Exact regular-occupation balance and its birth measure

Consider APK's process at scale epsilon. Let N_t count its actual
velocity jumps. Write

    r_epsilon(t,x,v)dt dx dv
       =E[1_{N_t>=2} delta_(t,X_t,V_t)]dt.            (ASC6)

APK gives a uniform L^p bound for this density. Define the nonnegative
chord measure G_epsilon by its action on nonnegative tests Psi:

    int Psi dG_epsilon
      =E int_0^1 1_{N_(t-)>=2}
         int w^2 int_0^1 (1-theta)
              Psi(t,X_t,V_(t-)+theta w)dtheta n_t(dw)dt. (ASC7)

It has uniformly bounded total mass, since the covariance rate is
uniformly bounded. Define the second-jump birth measure J_epsilon by

    int Psi dJ_epsilon
       =E int_0^1 1_{N_(t-)=1}
                     int Psi(t,X_t,V_(t-)+w)n_t(dw)dt. (ASC8)

Its total mass is `P(S_2<=1)<=1`. The exact actual-law forward equation
is

    T r_epsilon=partial_v^2 G_epsilon+J_epsilon       (ASC9)

on `(0,1)xR^2`. This follows from the jump formula applied to
`1_{N_t>=2} phi(t,X_t,V_t)`. J is the source where the indicator first
turns on. Subsequent jumps are represented by the exact second-order
segment identity; the linear term cancels because the row is even.
Neither J nor G is assumed to possess an L^p density.

For completeness, take smooth compact cutoffs chi(t,x), psi(v), with
chi supported inside `(0,1)xR`, and set
`f_epsilon=chi psi r_epsilon`. Multiplication of ASC9 gives ASC1 with

    nu_2=chi psi G_epsilon,
    nu_1=-2chi psi' G_epsilon,
    nu_0=chi psi'' G_epsilon+chi psi J_epsilon
                       +(partial_t chi+v partial_x chi)psi r_epsilon.

These are compactly supported measures with uniformly bounded total
variation. Thus ASC1 applies directly, including the second-jump birth.
There is no need to declare that birth measure an L^p function or to
condition on a future jump schedule.

## ASC3. Total-variation compactness of projected occupation

Let epsilon_n tend to zero and take any sequence of APK processes with
fixed structural constants and initial phases in one compact set.
Their projected spacetime occupation measures are

    mu_n(E)=E int_0^1 1_E(t,X_t^n)dt.

There is a subsequence and a nonnegative L^1 density m(t,x) such that

    ||mu_n-m(t,x)dt dx||_(total variation) -> 0.       (ASC10)

To prove this, first restrict to a compact subcylinder of `(0,1)xR`
and average ASC6 against a smooth velocity cutoff supported in |v|<2R
and equal to one in |v|<=R. ASC1--2 give strong L^r, hence strong L^1,
compactness for every fixed R. Uniform actual second moments imply

    E int_0^1 1_{|V_t|>R}dt<=C/R^2,

so the velocity cutoffs can be removed in L^1 uniformly. The occupation
before S_2 has mass at most `2epsilon_n^2/lambda`, by APK. Thus the
actual projected measure is an asymptotically negligible total-variation
perturbation of these strongly compact spatial densities.

Finally, time strips of total width delta have occupation at most
delta. Uniform second moments of X, obtained from `X'=V` and the
velocity moment bound, make the spatial tails uniformly small.
A diagonal compactness argument therefore upgrades local L^1 convergence
to global L^1 convergence on `(0,1)xR`, proving ASC10.

The total-variation convention only changes an inessential factor of
two; ASC10 asserts convergence of the finite measures in norm.

## ASC4. What this pays, and what it does not pay

Suppose two APK families carry tags i=0,1, and b_n(t,x) are common
measurable decoders with values in [0,1]. If both projected laws converge
as in ASC10, with limiting densities m_0 and m_1, and

    int b_n dmu_(0,n)+int(1-b_n)dmu_(1,n) -> 0,

then the limiting densities have disjoint supports up to null sets:

    int min(m_0,m_1)dt dx=0.                          (ASC11)

Indeed the same decoder risk against the limiting densities differs
from the old risk by at most the two total-variation errors, while any
[0,1]-valued decoder has risk at least `int min(m_0,m_1)`. This is the
strong transfer that a weak diffusion limit alone does not supply.

The martingale diffusion limit and a positive-overlap theorem for that
limit are separate interfaces. ASC10--11 do not silently assert either
a terminal-time density bound or a universal lower overlap. Their
application can use an appropriately checked local kinetic theorem,
but that theorem's exact law and time scope must be retained.

Most importantly, APK and hence ASC require a finite annulus with no
smaller inter-flight noise. This document does not pay the stable target's
infinite-core deletion or preserve an old decoder under such a deletion.
The unrestricted Holder target remains unresolved.

