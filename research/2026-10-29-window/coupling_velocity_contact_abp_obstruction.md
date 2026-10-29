# A projected ABP obstruction for velocity-only positive-gap contacts

Date: 2026-10-29. Author: /root/coupling.
Status: analytic countertest, independent review requested.

Inspected inputs: the complete `../../kinetic_abp_20261025.md`, Git blob
`6d530444482eacf598b0fe22195f4840d23d2feb`, and its full audit
`../../kinetic_abp_audit_20261025.md`, Git blob
`875adda1f706dc66a668bff1cd5fc2451a0fc781`. The construction below builds
on the smoothed-tent mechanism in KABP6, but adds spatial concentration
and checks EVERY velocity contact in the precise KABP1 height window.

## VCA1. Statement and scope

Fix velocity radius R=2 and 0<sigma<2 in dimension one. There are
smooth nonnegative u_n on [0,1] times [-1,1] times R, zero near the
initial time and spatial boundary and zero for |v|>=2, and smooth
nonnegative projected sources g_n(t,x), such that:

1. sup u_n=1.
2. At every upper contact of the velocity Legendre envelope

       F_n(t,x,p)=max_(|v|<=2)[u_n(t,x,v)-pv]

   satisfying F_n>6|p|, the FULL KABP1 inequality, with its exact
   centered collision gap and unchanged projected source, holds.
   KABP2's convex-dual lower bound therefore holds as well.
3. For every finite p>0,

       ||g_n||_(L^p(dt dx)) <= C_p n^(-1/p) B_sigma(n),

   where

       B_sigma(n)=1,                    0<sigma<1,
                   1+log n,             sigma=1,
                   n^(sigma-1),         1<sigma<2.       (VCA1.1)

In particular, when sigma<=1 these positive-gap velocity-contact
inequalities cannot imply ANY finite projected Lp maximum estimate
whose right side tends to zero with ||g||_p and whose initial and
spatial/velocity boundary data vanish. This includes a positive power
or any other modulus of that source norm. At sigma>1 the same example
excludes such estimates for p<1/(sigma-1).

This is NOT a counterexample to a maximum estimate using the full
subsolution inequality at all velocities, nor to the exact Holder
target. The discarded noncontact information is precisely where the
large transport term survives.

## VCA2. Smooth tent and contact localization

Let T(v)=(1-|v|)_+. Fix an even nonnegative standard smooth mollifier
rho, supported in [-1,1], with integral one. For

    epsilon_n=1/(8n),
    psi_epsilon=T*rho_epsilon,
    m_epsilon=psi_epsilon(0),

we have 1-epsilon<=m_epsilon<=1, 0<=psi_epsilon<=1,
||psi_epsilon'||inf<=1, support inside [-1-epsilon,1+epsilon], and

    psi_epsilon(v)=1-|v|
              when epsilon<=|v|<=1-epsilon.      (VCA2.1)

The last equality follows because T is affine on each corresponding
receiving interval and the mollifier has mean zero. Also
psi_epsilon(v)<=2epsilon when |v|>=1-epsilon.

Choose fixed nonnegative smooth eta(t), phi(x), both bounded by one,
with eta zero near t=0 and equal to one on an interior time interval,
and phi supported in (-1/4,1/4), with phi(0)=1. Set

    A_n(t,x)=eta(t)phi(nx)/m_(epsilon_n),
    u_n(t,x,v)=A_n(t,x)psi_(epsilon_n)(v).         (VCA2.2)

The supremum is exactly one. At a state with F_n>6|p|, write A=A_n.
Since |v|<=2 and psi_epsilon<=1,

    F_n<=A+2|p|,       so |p|<A/4.               (VCA2.3)

In particular A>0. Every maximizing velocity then lies in
[-epsilon,epsilon]. To check this, on
epsilon<|v|<1-epsilon the derivative of A psi_epsilon(v)-pv
has the strict sign pointing toward zero, by VCA2.1 and |p|<A/4.
On 1-epsilon<=|v|<=1+epsilon its value is at most

    2A epsilon+(A/4)(1+epsilon)<A(1-epsilon)
                                      <=A psi_epsilon(0),

using epsilon<=1/8. Outside that support its value is at most
2|p|<A/2, again less than the value at zero. Thus no maximizer can
lie outside the central smoothing interval. This conclusion holds
for all points in the height window, before requiring an upper test.

At an upper contact in (t,x,p), KABP1's elementary uniqueness argument
identifies the unique maximizer v_* and the envelope derivatives.
We have now proved the uniform localization

    |v_*|<=epsilon_n.                            (VCA2.4)

## VCA3. The exact equation is uniformly inexpensive at these contacts

At every such maximizing point,

    |partial_t u_n+v_* partial_x u_n|
      <=C[1+n epsilon_n]<=C,                    (VCA3.1)

because eta, phi and their first derivatives are fixed and
m_epsilon>=7/8. No spatial derivative is suppressed outside the
specified contact set.

For the velocity second difference, the Lipschitz bound and the
mollified cusp give

    |psi_epsilon(v+w)+psi_epsilon(v-w)-2psi_epsilon(v)|
          <=C min(w^2/epsilon, |w|, 1).          (VCA3.2)

The Hessian bound used in the first term follows either by
differentiating the tent's finite second-derivative measure after
mollification, or from ||psi_epsilon''||inf<=C/epsilon.
Integrating VCA3.2 against |w|^(-1-sigma) and splitting at epsilon
and one yields

    sup_v |L_k psi_epsilon(v)|
          <=C_sigma,Lambda
             [1, 1+log(1/epsilon), epsilon^(1-sigma)]  (VCA3.3)

in the three respective order ranges. This bound holds for every
even row with the stated upper stable bound; one may in particular
fix the constant admissible row k=lambda throughout the example.
Multiplication by 0<=A_n<=8/7 preserves the same estimate.

Choose a fixed smooth nonnegative chi, supported in (-1/2,1/2),
equal to one on [-1/4,1/4], and put

    g_n(t,x)=C B_sigma(n)chi(nx),                 (VCA3.4)

where C covers VCA3.1--3.3. Every contact in the height window has
A_n>0, hence |nx|<1/4. Therefore at its maximizing velocity,

    T u_n-L_k u_n<=g_n(t,x).                     (VCA3.5)

Apply exactly the proof of KABP1 at this one contact. It uses the
subsolution inequality only at that maximizing velocity, and uses
global receiving values only to identify the nonnegative centered
gap. Consequently the ENTIRE KABP1 gap inequality holds for F_n,
including the finite receiving integral and the positive outer tail.
KABP2 is a convex-duality fact about the same envelope, so it remains
valid without modification. This is not an example formed by
discarding the gap term after the contact calculation.

## VCA4. Projected norms and the missing information

The projected support of g_n has measure at most C/n in the fixed
time interval. Its height is at most C B_sigma(n). This proves
VCA1.1. Thus all finite projected Lp norms tend to zero when
sigma<=1, while sup u_n remains one. For 1<sigma<2, the same happens
exactly in the claimed range p<1/(sigma-1).

The functions fail the full subsolution inequality with these sources.
Choose a fixed velocity v_0 in (0,1/4) and an x-argument xi with
phi'(xi)>0; take a time with eta=1. At x=xi/n, transport includes

    n v_0 phi'(xi)psi_(epsilon_n)(v_0)/m_(epsilon_n),

which is of order n. The stable operator at this fixed velocity stays
bounded as epsilon decreases to zero: v_0 stays a positive distance
from the tent's three corners, the near-mark second differences are
zero for sufficiently small fixed marks, and the remaining stable
integral is uniformly bounded. Meanwhile B_sigma(n)=o(n) for every
sigma<2. Hence VCA3.5 fails at these noncontact velocities.

The countertest identifies the exact repair required of a positive
ABP approach: for sigma<=1, retaining the velocity-only positive
contact gap still does not retain enough of the original equation.
A successful projected estimate must use additional information
away from those contacts or a different contact mechanism. The
example does not settle whether such a full-PDE estimate exists.
