# Transport-compatible velocity smoothing leaves a sharp score barrier

Date: 2026-11-09 UTC. Author: `/root`.
Abbreviation: SSB.
Status: **exact auxiliary commutation identity and a sharp derivative obstruction; independent audit requested.**
The target and the signed temporal current bound remain unresolved.

## 1. Why this alternative is being checked

SCS, `positive_smoothed_core_complement_source.md`, frozen blob
`176e26ec590b4dd831d8177e4dd8cd16b7e81a69`, gives a genuine positive
source whose smooth receiving posterior has good vertical scores and
whose true receiving refit is paid. Comparing a live population with a
fixed vertical convolution introduces a transport commutator. The
workers' ongoing temporal comparison keeps that commutator explicitly.

There is a natural alternative: shear the added velocity noise with the
remaining copy time so that the directed transport commutes exactly.
This note verifies that alternative, and proves that its apparent
advantage does NOT preserve the improved vertical scores. The argument
is independent of coefficient regularity and holds in every dimension
and every order `0<sigma<2`.

The copied kinetic kernel below is the SAME reflected joint additive
stable copy used in GSB/EAS, not a separately added vertical stable
copy. Let `L_r` be an isotropic symmetric sigma-stable Levy process with
characteristic exponent `A |eta|^sigma`, where A is fixed and positive.
The reflected copy is

    G_tau=(-int_0^tau L_r dr, L_tau).                 (SSB1)

It has the usual smooth joint density for positive tau. Its characteristic
function follows directly by stochastic integration:

    E exp[i(xi,eta).G_tau]
       =exp[-A int_0^tau |eta-(tau-r)xi|^sigma dr].  (SSB2)

These formulas fix all signs and scaling conventions used here.

## 2. Exact directed transport commutation

Let `chi_H(w)=H^(-d)chi(w/H)` be any even probability density, with H
fixed. For smooth p define

    (S_(tau,H)p)(x,v)
       =int chi_H(w)p(x+tau w,v-w)dw.               (SSB3)

Thus the added observation mark is `(-tau W,W)`. This is an auxiliary
observation convolution; at positive tau it is not a physical velocity
jump at fixed position.

Write `D=partial_t-partial_tau` and `T=D+v.grad_x`. Direct differentiation
gives

    T S_(tau,H)p = S_(tau,H) T p.                   (SSB4)

Indeed the `-partial_tau` derivative of the argument contributes
`-w.grad_x p`, while replacing the incoming transport velocity `v-w`
by the observed velocity v contributes `+w.grad_x p`. They cancel.
The same identity holds for distributions by testing and a change of
variables; finite-moment cutoffs may be used before removing them.

In free-flight coordinates `y=x-t v`, the added mark becomes

    (delta y,delta v)=(-(t+tau)W,W)=(-L W,W),
    L=t+tau.                                      (SSB5)

It is fixed along each directed diagonal. This is the geometric reason
for SSB4. No derivative of an incoming measurable coefficient is taken.

At tau zero, SSB3 reduces to ordinary vertical convolution. Hence it
has the same limiting vertical observation as the fixed smooth birth,
whenever that limit and its native fine-face estimate have separately
been justified. This fact does not identify the sheared observation at
positive tau with an actual source birth or its actual future.

## 3. Which derivatives the added noise actually controls

Assume, for m=1,2, that

    |D^m chi_H|<=C_m H^(-m)chi_H.                  (SSB6)

Stable and suitable Student-tail densities are examples. Define the
direction along the added noise by

    E_tau=grad_v-tau grad_x.

Integrating by parts in w in SSB3 gives

    |E_tau S_(tau,H)p|<=C_1 H^(-1)S_(tau,H)p,
    |E_tau^2 S_(tau,H)p|<=C_2 H^(-2)S_(tau,H)p
                                                     (p>=0).   (SSB7)

The actual physical jump direction is `grad_v` at fixed x. It differs
from this controlled direction by `tau grad_x`. A bound for SSB7 is
therefore not the relative vertical derivative bound used in the
literal-birth CBR estimate.

The next calculation shows that this distinction is sharp even for
the simplest incoming prior.

## 4. An invariant observation marginal retains the fine kinetic scale

Take the incoming phase prior to be the unit point mass at `(0,0)`.
Let p_tau be the density of SSB1, and let

    P_(tau,H)=S_(tau,H)p_tau.

Equivalently P is the law of `G_tau+(-tau W,W)`, with W independent.
The linear observable

    Y=x+tau v                                      (SSB8)

is unchanged by the added W. Its distribution under P is therefore
exactly that of

    -int_0^tau L_r dr+tau L_tau
                   =int_0^tau r dL_r.              (SSB9)

Consequently its characteristic function and density are

    E exp(i xi.Y)
      =exp[-A tau^(sigma+1)|xi|^sigma/(sigma+1)],

    m_tau(y)=ell_tau^(-d)m_1(y/ell_tau),
    ell_tau=(A/(sigma+1))^(1/sigma)
                                      tau^(1+1/sigma),         (SSB10)

where m_1 is the isotropic stable density with exponent `|xi|^sigma`.
The marginal is independent of H and of the entire choice of chi.

For any unit direction e, m_1 has a point with nonzero first derivative
in e and a (possibly different) point with nonzero second derivative
in e. For example, if either derivative vanished identically, the
positive integrable density would be constant or affine along that
direction, which is impossible. Smoothness and strict positivity make
the corresponding logarithmic derivative ratios finite and positive
at those chosen points. No asymptotic tail claim is needed.

## 5. Lower bounds for every proposed vertical relative-score constant

Use coordinates `(y,v)` with `x=y-tau v`, and put

    Ptilde(y,v)=P_(tau,H)(y-tau v,v).

Then

    partial_(v,e) at fixed x
            =partial_(v,e) at fixed y+tau partial_(y,e).

Integration over the v fiber yields the exact identities

    int [partial_(v,e)P_(tau,H)](y-tau v,v)dv
                                   =tau partial_(y,e)m_tau(y),

    int [partial_(v,e)^2 P_(tau,H)](y-tau v,v)dv
                                =tau^2 partial_(y,e)^2m_tau(y).
                                                               (SSB11)

These can be proved with compact v cutoffs and then distributional
limits. At positive tau the smooth stable copy also gives the needed
integrability of its derivatives. Convolution with a probability
preserves that integrability, so no boundary derivative is lost.

Suppose a nonnegative constant B_1 satisfies the pointwise bound

    |partial_(v,e)P_(tau,H)|<=B_1 P_(tau,H).

Integrate on each fiber and use SSB11. At a scaled point where the
first derivative from Section 4 is nonzero, SSB10 gives

    B_1 >= c_(d,sigma,A) tau/ell_tau
                         =c_(d,sigma,A) tau^(-1/sigma).         (SSB12)

Likewise, any pointwise second-derivative bound

    |partial_(v,e)^2 P_(tau,H)|<=B_2 P_(tau,H)

necessarily has

    B_2 >= c_(d,sigma,A) tau^2/ell_tau^2
                         =c_(d,sigma,A) tau^(-2/sigma).         (SSB13)

In particular there cannot be uniform bounds of order `H^(-1)` and
`H^(-2)` as `tau/H^sigma` tends to zero. Even the cusp-relaxed second
score `C/[H tau^(1/sigma)]` fails uniformly in that regime. These
obstructions hold for every choice of the broad added velocity density,
including one with arbitrarily good relative derivatives.

## 6. Exact interpretation and remaining action

The sheared convolution commutes with directed kinetic transport and
retains the same vertical zero-copy observation. Its broad smoothing
acts along `grad_v-tau grad_x`; the unaffected marginal SSB8 forces the
full copy scale to remain in the physical velocity derivatives. Thus
one cannot remove the smooth-prior transport commutator by this shear
and simultaneously reuse the improved literal vertical-birth score
estimate.

This is a DERIVATIVE obstruction. A point prior with identical tags has
zero binary information current, so SSB12--13 are not a lower bound for
every tagged current. Nor do they show failure of a different signed
temporal estimate. The current may still possess cancellations that
its separate relative derivatives do not capture.

The remaining task is to control the actual signed transport/refit
balance, or to prove a different current estimate that exploits the
correlated observation directly. The fine-face native payment, the
actual source law, and every other current face must still be checked
for that estimate. SSB4 alone supplies none of those missing inequalities.

