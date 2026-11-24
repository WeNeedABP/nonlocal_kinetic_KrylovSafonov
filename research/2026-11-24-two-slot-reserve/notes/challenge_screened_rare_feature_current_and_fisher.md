# A screened three-atom rare feature: exact optimizer, Fisher, and full current

Date: 24 November 2026 UTC. Author: /root/challenge.
Identifier: **SRO38**, version 2.
Status: written auxiliary calculation; independent review pending.
This is a finite-prior static statement, not an actual native history.
Version 2 corrects the constant source-power prefactor in Section 4
from s_0^(m-2) to s_0^(2-m), as identified by /root/two_slot_reserve.
All relative derivative estimates are unchanged. Exact version 1 is
preserved at ../versions/challenge_screened_rare_feature_current_and_fisher_ba42d4f0.md.

## 1. Exact geometry and source problem

Work in two-dimensional whitened phase coordinates, with physical
jump map L h=(h,0), observer covariance Gamma=p I, and kappa^2=1/p.
Take

    z_0=(0,2), z_- =(-1,0), z_+=(1,0),
    w=1/k, mu=w delta_(z_0)+(1-w)(delta_(z_-)+delta_(z_+))/2,

where 0<p<=1/2, k>=2, and c=(k+1)/k.
Let the original feature have native value delta at z_0 and zero at
both common atoms, with 0<delta<1 fixed. On the rare physical sheet
it equals delta on a true physical collar |h|<=R; on the two common
physical sheets it is identically zero. The same cutoff is used
at the two common atoms because they lie on one physical sheet.

Write K_j=K_(pI)(.-z_j), P=sum_j w_j K_j, and

    rho=w K_0/P, m=2/p,
    A_p=int P rho^p,
    s_0=delta/(1+A_p), s_-=s_+=0.                    (1)

These are the exact simultaneous source minimizers. Indeed the
power objective with only one nonzero source is N_p(s)=A_p s_0^2,
and k w=1, so its complete scalar objective is

    A_p s_0^2+(delta-s_0)^2.

Every claim below uses the canonical receiver for this old source
and old output. The receiver is not refitted as a new source problem.

## 2. The colored mass has a nonzero limit

Put D=exp(-5/2). Gaussian power affinity gives

    int K_0^p K_j^(1-p)=exp(-(1-p)|z_j-z_0|^2/2).

Since |z_+-z_0|^2=|z_--z_0|^2=5, subadditivity and the
two-term reverse concavity estimate yield the explicit bounds

    w^p(1-w)^(1-p)exp(-5(1-p)/2)
       <=A_p
       <=w+2^p w^p(1-w)^(1-p)exp(-5(1-p)/2).          (2)

For the lower bound, discard the rare term in P and use
(x+y)^(1-p)>=2^(-p)(x^(1-p)+y^(1-p)).
For the upper bound, apply subadditivity to all three terms in P.

Consequently, whenever k=p^(-a) for fixed 0<a<1,

    A_p -> D, s_0/delta ->1/(1+D).                   (3)

No asymptotic minimizer has been substituted for the exact one.

## 3. Exact Fisher limit

Let pi_j(y)=w_j K_j(y)/P(y). Since the rare source has physical
coordinate zero and the common sources have coordinates +/-1,

    partial_x log rho=-(pi_+-pi_-)/p,
    |partial_x log rho|<=1/p,
    partial_xx log rho=-Var_pi(z_j,x)/p^2.            (4)

Here the variance lies between zero and one. For R=s_0^m rho,
define the QSE physical Fisher including the common factor c by

    V=c p(1-p) int P R^p |partial_x log R|^2.

Then

    p V=c(1-p)s_0^2 int P rho^p(pi_+-pi_-)^2
           -> delta^2 D/(1+D)^2.                    (5)

To justify the limit, first note that the integral is at most A_p.
For each common atom, restrict to a fixed small ball about that atom.
The other two Gaussian likelihoods are exponentially smaller there
(up to the polynomial prior factor k), hence pi_j tends uniformly to
one on a slightly smaller such ball. Moreover

    P rho^p >= w^p w_j^(1-p) K_0^p K_j^(1-p).

The density on the right is a Gaussian of covariance p I centered
at p z_0+(1-p)z_j, multiplied by its explicit affinity. Its mass
in the chosen ball tends to D/2. Summing the two disjoint balls
gives a lower limit D, matching (2). This proves (5).

Thus, for all sufficiently small p,

    V>=c_delta/p,  c_delta>0.                        (6)

The Fisher remains in an ORIGINAL color. No gray Fisher is used.

## 4. Canonical receiver derivatives

For a receiver z+hL define

    B_z(h)=s_0^(2-m) K_(pI)[rho^(p-1)](z+hL),
    J_z(h)=s_0^2 K_(pI)[rho^p](z+hL).

On the rare true collar the canonical source f=f_z(h) solves

    f+(B_z(h)/k) f^(m-1)=delta.                      (7)

At a common physical receiver its native feature is zero and f=0.

Equation (4), Gaussian differentiation, and positivity imply

    |J_z|<=s_0^2,
    |J_z'|<=s_0^2,
    |J_z''|<=C s_0^2/p,
    |(log B_z)'|<=1/p,
    |(log B_z)''|<=C/p^2.                            (8)

The derivative bounds can be taken globally in the receiving
center before applying the native collar. For example, differentiating
rho^p gives a first derivative bounded by rho^p and a second derivative
bounded by (1+1/p)rho^p. Differentiating rho^(p-1) gives relative
first and second derivative bounds of orders p^(-1), p^(-2);
the same bounds survive positive convolution.

Set ell=(log B_z)' and

    q(f)=f(delta-f)/[f+(m-1)(delta-f)].

Implicit differentiation of (7) gives

    f'=-q(f)ell,
    0<=q(f)<=delta/(m-1),  |q'(f)|<=1.

For the last inequality, put t=f/delta. The numerator of q'(f)
is (m-1)(1-t)^2-t^2, while the positive denominator is
[(m-1)(1-t)+t]^2. Since m>=2, its absolute value is at most
that denominator. Therefore

    |f'|<=C delta, |f''|<=C delta/p.                 (9)

These estimates are uniform in k; they do not differentiate an
asymptotic receiver or assume a frozen negative-power convolution.

## 5. Whole matched current and full stable integral

The exact matched source test is

    Psi_z(h)=c[(1-p)J_z(h)
                    +p k f_z(h)(b_z(h)-f_z(h))
                    +k(b_z(h)-f_z(h))^2].

The completion includes the material term
-pi_eff(z)[b_z(h)-b_z(0)], with
pi_eff(z)=2c k[b_z(0)-s_z].
Inside a true collar this material increment is zero.

At the rare sender its prior weight is exactly 1/k. Therefore
the weighted last two terms are the polynomial

    F(f)=p f(delta-f)+(delta-f)^2,

whose first derivative is bounded by 2 delta and whose second
derivative is bounded by two. Equations (8)--(9) give weighted
first and second derivative bounds C delta^2 and C delta^2/p.
At either common sender only the J term remains and satisfies
the same bounds. Their weighted sum is bounded in absolute
value by C delta^2.

It follows that the paired whole completion, summed against the
prior, obeys

    sum_j w_j |[completion_j(h)+completion_j(-h)]/2|
        <=C delta^2 min(h^2/p,|h|,1),   |h|<=R.      (10)

For marks outside the collar, the actual feature takes values
in [0,delta]. The source equation bounds the receiving terms by
C k delta^2, while the material subtraction is also bounded by
C k delta^2. Multiplying by the rare weight 1/k restores
C delta^2. The common physical sheet stays at feature zero.
Thus a bounded tail bound continues to hold; no exit value is
discarded.

Let q_j(h) be any source-dependent even row with
0<=q_j(h)<=Lambda. With the full one-dimensional stable measure
nu_sigma(dh)=c_sigma |h|^(-1-sigma)dh, 0<sigma<2, (10) yields

    |P_original|<=C delta^2 I_sigma(p)
                                  +C delta^2 R^(-sigma),        (11)

where

    I_sigma(p)=1                    if 0<sigma<1,
               log(e/p)             if sigma=1,
               p^(1-sigma)          if 1<sigma<2.

This estimate includes the entire singular small-mark layer.
The harmless tail term may be absorbed into the first term for
R>=1. If the native field is exactly constant on the rare sheet,
there is no tail correction, although that noncompact model is
used only as a preliminary calculation.

For a smooth cutoff varying only outside |h|<=R, the actual
native physical energy satisfies

    k E_original<=C delta^2 R^(-sigma).              (12)

Only the rare prior atom contributes. Every full-tail term can
therefore be made arbitrarily small after p is fixed.

## 6. Screening identity relevant to the gray coordinate

The same geometry has a feature absent from a two-atom pair.
At every observation point y=(x,y_2),

    w K_0/[(1-w)(K_++K_-)/2]
      =[w/(1-w)] exp[-3/(2p)+2 y_2/p]/cosh(x/p).    (13)

Consequently the rare source's ordinary posterior cell stays
a positive transverse distance from the common physical sheet
y_2=0. Its Gaussian influence along that entire sheet admits
a uniform exponentially small fractional-moment bound:
for any fixed theta in (0,3/4),

    E_(N((x,0),pI))[min(alpha,1)]
       <=E alpha^theta
       <=[w/(1-w)]^theta
          exp[-(3theta-4theta^2)/(2p)],               (14)

where alpha is the ratio in (13). The bound is uniform in x
because cosh(x/p)>=1. In particular theta=3/8 gives a fixed
positive exponential rate.

For the mixed gray power eta=pk, a gray source-amplitude ratio
with logarithm O(1/eta) only multiplies (14) by exp(C/(pk)).
Since k tends to infinity, this is absorbed by the fixed
exp(-c/p). This is the precise geometric reason the ordinary
two-source gray annulus mechanism need not survive adding a
second common source. The complete canonical gray current,
including the rare sender and true native cutoff, is treated
in the companion screened-gray lemma and full obstruction note.

## 7. Scope

The calculations hold at one fixed prior, Gaussian observer,
source optimum, and native feature profile. They use actual
canonical receiving values and full receiving tails. They do
not construct the original temporal native particle history,
verify its source feasibility, or refute the kinetic Hölder
target. Their purpose is to test an auxiliary universal static
current inequality before it is used in that proof.

