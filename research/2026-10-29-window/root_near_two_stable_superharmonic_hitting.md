# Near-order-two stable superharmonic profiles and actual phase-origin hitting

Date: 2026-10-29. Author: `/root`.
Status: proved auxiliary theorem, independent review requested.
This retains the EXACT autonomous scalar coefficient of NSA, at one
fixed nonlocal order. It does not produce a classical counterexample.

## NSH1. Frozen inputs and statement

The following files were read in full and their relevant calculations
reconstructed before this proof:

- NSA, `coupling_nonlocal_adjoint_non_l2_stationary_density.md`,
  Git blob `292227a25792001eea041490b653049cc5182ca5`.
- ASN, `coupling_local_adjoint_non_l2_stationary_density.md`,
  Git blob `e0634a8be2224f59bc04179863bde509efe1697f`.
- LHH, `coupling_local_harmonic_origin_hitting.md`,
  Git blob `8b6d92dc0c40aa7438c561655c2caec07efb39fd`.
- HSP, `coupling_harmonic_sign_and_strict_concave_profile.md`,
  Git blob `a339148d39f3ab6fa692fca6f2f86d726425fbe6`.

Fix gamma=11/4, kappa=gamma-2=3/4, theta=1/2 and q=theta kappa=3/8.
Let a_0(z) be ASN's local angular coefficient. HSP supplies a positive
C2 profile K with the following properties, for C_0=C_H^theta>0:

    B_(2,q)K := a_0 K''+(z/3)(qK-zK')
                         <=-c(1+|z|)^(q-2),             (NSH1.1)
    K''(0)<0,
    K^(j)(z)=D_z^j[C_0|z|^q+D_pm'|z|^(q-3)]
                      +O(|z|^(q-4-j)), j=0,1,2.        (NSH1.2)

It equals H^theta outside a compact negative interval. Here H is the
exact LHH profile and D_pm'=theta C_H^(theta-1)D_pm. In particular

    (z/3)(qK-zK')=
       a_pm C_0 theta kappa(1-kappa)|z|^(q-2)
                                      +O(|z|^(q-3)).   (NSH1.3)

For all sigma sufficiently close to two, put p=1+sigma and use the
EXACT a_ang,sigma=G_sigma/phi_sigma of NSA. Then

    B_(sigma,q)K := a_ang,sigma L_sigma K
                       +(z/p)(qK-zK')
                      <=-c_1(1+|z|)^(q-sigma),        (NSH1.4)

where L_sigma has NSA's normalization 2-sigma. Constants can be chosen
uniformly for sigma in a sufficiently short interval ending at two.

Consequently the phase function

    F_sigma(x,v)=|x|^(q/p)K(sign(x)v/|x|^(1/p)), x!=0,
    F_sigma(0,v)=C_0|v|^q,

extended by F_sigma(0,0)=0, is positive off the origin and comparable
to r^q for r=(x^2+|v|^(2p))^(1/(2p)). It satisfies

    A_sigma F_sigma <=-c_2 r^(q-sigma)                 (NSH1.5)

off the origin for A_sigma=v partial_x+a_sigma(x,v)L_sigma, including
any admissible value of a_sigma on x=0. Every actual law with this
coefficient hits the phase origin with positive probability in any
positive horizon when started sufficiently near it. Every global
such law hits the origin almost surely. No uniqueness, strong Markov
selection, or excursion theory is used.

## NSH2. What coefficient convergence is actually available

NSA gives a_ang,sigma -> a_0 uniformly on each compact set away from
z=0. Indeed G_sigma -> g uniformly there; the weighted integral
formulas give uniform convergence of phi_sigma; its positive lower
bound permits division. This remains true across the moving
second-derivative interface of g: the coefficient itself is continuous
there. The root translation tends to zero and L_sigma -> L_*.

Uniform convergence at z=0 must NOT be assumed. The local phi may
have different one-sided traces, whereas the nonlocal profile is
continuous. All that is needed there is the uniform positive lower
and finite upper bound from NSA.

On either tail the explicit ASN formula and NSA's tail estimate give,
for some fixed delta_0>0 and uniformly near sigma=2,

    a_ang,sigma(z)=A_pm(L_sigma)/C_sigma
                                    +O(|z|^(-delta_0)),
    a_0(z)=a_pm+O(|z|^(-delta_0)).                    (NSH2.1)

For example delta_0 can be any sufficiently small positive number
below min(1,sigma_0+2-gamma), with sigma_0>gamma-1. The translated g
tail changes its relative error by O(1/|z|). Since
A_pm(L_sigma)/C_sigma -> a_pm>0, this proves the precise tail fact:
given e>0, first choose R large and then sigma close enough to two
so that |a_ang,sigma/a_0-1|<e for every |z|>=R. It does not silently
assert a uniform coefficient approximation through z=0.

## NSH3. Fractional power and the full receiving tail

For 0<q<sigma, homogeneity gives

    L_sigma(|.|^q)(z)=c(q,sigma)|z|^(q-sigma), z!=0,
    c(q,sigma)=L_sigma(|.|^q)(1).

This integral is finite: near departure 1 the function is smooth,
near receiving zero |.|^q is integrable, and infinity is integrable
because q<sigma. Splitting small marks from their complement shows

    c(q,sigma) -> q(q-1)<0 as sigma ->2.             (NSH3.1)

The same split shows L_sigma K -> K'' uniformly on compact source
sets: K is C2 with locally uniformly continuous second derivative,
and K grows only as |z|^q.

Set E(z)=K(z)-C_0|z|^q. It belongs to L1(R), is bounded near zero,
and for |z|>=R_0 has |E^(j)(z)|<=C |z|^(q-3-j), j<=2.
At a large departure z, split the marks at |z|/2. The small part,
using its tail Hessian, is bounded by C |z|^(q-3-sigma).
In the large part, the receiving integral of |E| is bounded by
C(2-sigma)|z|^(-1-sigma)||E||_1; the departure term is at most
C(2-sigma)|z|^(q-3-sigma). Therefore, uniformly near two,

    L_sigma K(z)=C_0 c(q,sigma)|z|^(q-sigma)
       +O(|z|^(q-3-sigma)
                         +(2-sigma)|z|^(-1-sigma)).  (NSH3.2)

The nonsmoothness of |.|^q at receiving zero has not been
differentiated: it is paid by the L1 receiving estimate. In particular
no finite-mark approximation has replaced the full stable operator.

## NSH4. A strict margin on tails, compacts, and the angular boundary layer

Divide the leading full expression in NSH1.4 on a large tail by
C_0 a_0(z)|z|^(q-sigma). By NSH1.3 and NSH3.2 it equals, up to an
error tending uniformly to zero when R tends to infinity and then
sigma tends to two,

    [a_ang,sigma(z)/a_0(z)] c(q,sigma)
       +(3/p)theta kappa(1-kappa)|z|^(sigma-2).      (NSH4.1)

The second coefficient is positive and |z|^(sigma-2)<=1 when
|z|>=1. Its limiting upper value is

    q(q-1)+theta kappa(1-kappa)
                      =-theta(1-theta)kappa^2<0.    (NSH4.2)

The error from NSH3.2 after division is bounded by
C[R^(-3)+(2-sigma)R^(-1-q)]. The transport and coefficient tail errors
are uniformly small by NSH1.3 and NSH2.1. This proves a uniform strict
negative margin on both tails.

On a compact annulus e<=|z|<=R, coefficient convergence and compact
L_sigma K -> K'' transfer the strict local margin NSH1.1. At zero,
K''(0)<0 gives a fixed small interval where K''<=-b<0. Compact
operator convergence gives L_sigma K<=-b/2 there. The transport
term (z/p)(qK-zK') is O(|z|), uniformly. Shrinking this interval
and using a_ang,sigma>=a_*>0 proves a strict negative margin even
through the nonuniform coefficient layer. Together these three
regions prove NSH1.4.

## NSH5. Phase regularity and the original generator

Stable scaling and the reflection z=sign(x)v/|x|^(1/p) give, on x!=0,

    A_sigma F_sigma
      =|x|^((q-sigma)/p) B_(sigma,q)K(z).

This is NSH1.5 by comparability of the kinetic radius. The tails in
NSH1.2 imply, for j<=2, the appropriate differentiated phase traces,
and qK-zK'=O(|z|^(q-3)). In particular, near x=0 and v!=0,

    F_sigma=C_0|v|^q+O(|x|^(3/p)|v|^(q-3)),
    partial_x F_sigma=O(|x|^(3/p-1)|v|^(q-3)) ->0.

Since p<3, F_sigma is C1 in x and C2 in v off the phase origin,
with jointly continuous indicated derivatives, and

    |F_x|<=C r^(q-p), |F_v|<=C r^(q-1),
    |F_vv|<=C r^(q-2).                              (NSH5.1)

On x=0, v!=0 the transport derivative is zero and the full velocity
row is C_0|v|^q. Equation NSH3.1 therefore proves NSH1.5 directly
there, for every admissible positive axis value of a_sigma.
All stable receiving integrals are finite because q<sigma.

## NSH6. A stopped supermartingale inequality without an origin Ito formula

Write F=F_sigma, and start with 0<F(z)<R_level. For e<F(z), let

    tau_e=inf{t:F(Z_t)<=e}, tau_R=inf{t:F(Z_t)>=R_level},
    tau=tau_e wedge tau_R.

Before tau the path lies in a compact phase annulus. Choose nonnegative
smooth inner and outer cutoffs, values at most one, equal to one on
this annulus, and multiply F by them to obtain G. The inner cutoff
removes the phase origin, the outer one gives compact support. G
belongs to the actual test domain by ordinary approximation, using
the C1_x C2_v regularity just proved. At every departure before tau,
G=F in a neighborhood and G<=F everywhere. Thus

    A_sigma G<=A_sigma F<=-c_2 r^(q-sigma).

This inequality retains every receiving jump, including exit overshoots.
The stopped bounded-test identity and nonnegativity give

    E G(Z_(t wedge tau))
       +c_2 E integral_0^(t wedge tau) r(Z_s)^(q-sigma)ds <=F(z).

Let the inner cutoff shrink to zero and the outer cutoff increase
to infinity. Pointwise convergence and Fatou suffice; no unproved
singular Ito formula or uniform integrability of an exit overshoot
is needed. We obtain

    E F(Z_(t wedge tau))
       +c_2 E integral_0^(t wedge tau) r(Z_s)^(q-sigma)ds <=F(z).
                                                               (NSH6.1)

While F<R_level, r<=C R_level^(1/q), and q-sigma<0. Hence

    E(t wedge tau)<=C F(z)R_level^((sigma-q)/q)
                             <=C R_level^(sigma/q),             (NSH6.2)
    P(tau_R<=tau_e, tau_R<=t)<=F(z)/R_level.                      (NSH6.3)

These conclusions hold under the original actual law and conditionally
at an actual stopping base time, without a Markov assertion.

## NSH7. Shrinking inner levels really hit the phase origin

For a globally available law, NSH6.2 makes tau finite uniformly in e.
The event of reaching every decreasing inner level before the outer
level has probability at least 1-F(z)/R_level. On it the inner
hitting times increase to a finite limit S. If they eventually equal
S, F(Z_S)=0. Otherwise their values tend to the phase origin from
the left, by comparability F~r^q and cadlag paths.

A possible velocity jump at this accumulating time must be excluded.
For every fixed mark threshold h>0, the count of jumps larger than h
has compensator at most C_h dt. On a bounded horizon, for increasing
stopping times S_n tending to S,

    E N_h((S_n,S])<=C_h E(S-S_n) ->0.

The stochastic interval (S_n,S] is predictable. On the event where
S_n<S for every n, a jump at S would be counted in all these intervals,
so no such jump exists. Localize S to finite horizons and take a
countable sequence h decreasing to zero. Thus V_S=V_(S-), and X
is continuous. The limit state is genuinely Z_S=(0,0), rather than
a pre-jump approach to it. It cannot coincide with the outer exit.

It follows that P(tau_0<tau_R)>=1-F(z)/R_level. Let R_level tend to
infinity to get eventual origin hitting with probability one for any
globally defined actual law. On a law available only until T, first
use NSH6.2 to bound the event tau_e wedge tau_R>T and then make the
same inner-level passage. In particular

    P(tau_0<tau_R, tau_0<=T)
       >=1-F(z)/R_level
                     -C F(z)R_level^((sigma-q)/q)/T.             (NSH7.1)

Using T/2 in this bound ensures a hit strictly before the horizon T.
Choose R_level sufficiently small and then F(z)<=R_level/4, for
example; the right side is bounded below by a positive constant.
The same estimate integrated over an initial density charging that
neighborhood gives positive finite-horizon hitting probability.

## NSH8. Scope and the next composition

At each fixed sigma sufficiently close to two, this is an admissible
full stable kernel with positive finite ellipticity constants
(2-sigma)a_* and (2-sigma)a^*. All final equations are nonlocal.
The local profile supplies a comparison function, not a substituted
local equation. The coefficient is the original NSA coefficient.

The function F is singular at the phase origin and is NOT a bounded
classical solution of the requested equation. Origin hitting is a
probabilistic auxiliary result. Its useful next composition is OCE's
cutoff clock theorem with an actual finite law retaining NSA's
spatial singular density. Here q=3/8 exceeds sigma-gamma+1 near two,
so the required clock exponent inequality has a strict margin.
