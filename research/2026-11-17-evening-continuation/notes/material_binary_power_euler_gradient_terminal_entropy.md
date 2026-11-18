# Binary-power Euler tests have a terminal entropy bound without a reciprocal power loss

Date: 2026-11-18 UTC. Author: /root/material_time.
Identifier: **EGE28**, version 1.
Status: exact algebraic and terminal-test estimates; independent audit requested.
No identification with the moving native Gaussian current is asserted.

## 1. The actual degree-one entropy and its gradient

Let 0<p<=1/2, P_0,P_1>=0, P=P_0+P_1, and

    R(P_0,P_1)=P^(1-2p)(P_0 P_1)^p
             =P [u(1-u)]^p,  u=P_0/P.

On the positive quadrant write beta_i=partial_(P_i)R. Then, with
u_0=u, u_1=1-u and f=(u_0u_1)^p,

    beta_i=f[(1-2p)+p/u_i],
    sum_i P_i beta_i=R,
    r_i:=P_i beta_i/R=(1-2p)u_i+p.                  (EGE1)

The endpoint conventions below are limits from positive P_i; for a
positive Gaussian convolution of two nonzero populations the interior
formulas apply at every output.

At each output,

    sum_i P_i beta_i log beta_i <= -p log(4) R.     (EGE2)

Proof. The left side divided by R is

    log f + D_KL(r || u).

Here r=(1-2p)u+2p(1/2,1/2). Convexity of relative entropy in its first
argument gives

    D_KL(r || u)
       <=2p D_KL((1/2,1/2) || u)
       =-p log(4u_0u_1).

Adding log f proves EGE2. This calculation retains the whole Euler
gradient, including its nonsingular part. Estimating only the rare-color
singular summand would lose the cancellation.

## 2. A genuine terminal probability-space estimate

Let nu_i(domega,dy) be two finite joint source/output measures with
total mass M>0. Suppose their output densities are P_i(y), and take
the probability measure (nu_0+nu_1)/M on the disjoint union of the
two color spaces. Put

    X(omega,y,i)=beta_i(y),       E=int R(y)dy>0.

Then E_prob X=E/M, and EGE2 gives

    Ent_prob(X/(E/M)) <=log(4^(-p) M/E).             (EGE3)

In particular there is NO factor 1/p in this terminal relative-entropy
bound. The right side is nonnegative because E<=4^(-p)M.

There is a useful weighted version. Let 0<=a_i(omega)<=delta, let

    Q_i(y)dy=int a_i(omega) nu_i(domega,dy),
    R=R(Q_0,Q_1),       E=int R,
    X(omega,y,i)=a_i(omega) partial_(Q_i)R(y).

Again E_prob X=E/M, and

    Ent_prob(X/(E/M)) <=log(delta 4^(-p) M/E).        (EGE4)

Indeed X log X=a_i beta_i log a_i+a_i beta_i log beta_i.
The first integral is at most log(delta) E, with 0 log 0=0,
and the second is bounded by EGE2 applied to Q_i. The bound requires
no positive lower bound on the weights.

## 3. A critical positive moment, also without a risk floor

Let r=1/(1-p), so its Holder conjugate is 1/p. Directly from EGE1,

    sum_i u_i beta_i^r
       =sum_i u_(1-i)^(p/(1-p))
                   [(1-2p)u_i+p]^r <=2.            (EGE5)

The cancellation of the power of u_i is exact. Thus in the unweighted
terminal probability space,

    E_prob X^r<=2,

and in the weighted version,

    E_prob X^r<=2 delta^r.                          (EGE6)

For the weighted claim, a_i^r<=delta^(r-1)a_i and the output mass
sum_i int Q_i is at most delta M. The constant 2 is a convenient
uniform bound; no sharp constant is needed or asserted.

## 4. Exact conditional use with NTE, and what it does not provide

Suppose one has independently constructed a NONNEGATIVE genuine
submartingale test X_s whose terminal value is the X of Section 2
(on a probability space, hence M=1). Let K be the continuous native
increasing compensator from NTE28, with conditional remaining budget B
at every stopping time and mean epsilon=E K_H.

Then NTE6 and EGE3 give, in the unweighted version,

    E int X_(s-) dK_s
       <=2B E log(4^(-p)/E)+2E epsilon.             (EGE7)

For the weighted version replace 4^(-p) by delta 4^(-p).

There is also the floor-free Holder estimate

    E int X_(s-) dK_s
       <=C delta B p^(-1) (epsilon/B)^p,            (EGE8)

with delta=1 in the unweighted case. To verify it, use the first
inequality of NTE6, EGE6, and the NTE integer moments. Interpolating
between the adjacent integer moments gives

    ||K_H||_(1/p)<=C B p^(-1)(epsilon/B)^p.

All constants here are numerical and uniform for 0<p<=1/2.

The submartingale qualification is substantive. A fixed nonnegative
Gaussian output test has the PKC clocked phase continuation, but a
terminal Euler test selected from the final population must still be
related to the actual source test with its true receiving values.
Multiplying such a phase test by a live coordinate is NOT automatically
a submartingale: it introduces precisely the unresolved phase/label
cross term. Likewise killing at a near-cap threshold changes the
terminal population and contributes its actual receiving trace.

EGE3--8 do not identify terminal mass with a killed source-time risk,
delete a threshold receiver, or establish an all-prior/native current.
They provide exact entropy and moment bounds once that identification
and genuine future test structure have been proved.

Sources: GFC28's actual degree-one binary-power entropy, and NTE28 v1
`2e852ea208ba6e584b5c29e85033314994668c4b`. The Euler, KL and moment
calculations are reconstructed here.

Fixed project deadline: 2026-11-18 04:39:15 UTC.
