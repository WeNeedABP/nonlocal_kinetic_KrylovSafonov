# Uniform near-two fractional tails for a growing angular power

Date: 2026-10-29. Author: `/root/coupling`.

**Status:** elementary auxiliary estimate, independent review requested.
It records the full-tail estimate needed when transferring HSP's
positive local profile to a near-two fractional collision operator.

## FGT1. Statement

Fix 0<q<1 and q<sigma_0<2. Use the normalization

    L_sigma f(z)=(2-sigma)/2 integral_R
       [f(z+h)+f(z-h)-2f(z)] |h|^(-1-sigma)dh.

Let K be C2 on R, and suppose that, for some c>0 and every |z|>=R_0,

    |D^j[K(z)-c|z|^q]|<=C |z|^(q-3-j),   j=0,1,2.

Then, uniformly in sigma_0<=sigma<2 and |z|>=2R_0+2,

    L_sigma K(z)
       =c c_(q,sigma)|z|^(q-sigma)+E_sigma(z),
    |E_sigma(z)|<=C_1 |z|^(q-sigma-3)
                  +C_2(2-sigma)|z|^(-1-sigma),     (FGT1.1)

where

    c_(q,sigma)=(2-sigma)/2 integral_R
      [|1+h|^q+|1-h|^q-2]|h|^(-1-sigma)dh,
    c_(q,sigma)=q(q-1)+O(2-sigma) as sigma->2.       (FGT1.2)

In particular this leading coefficient is strictly negative for all
sigma sufficiently close to two. The error divided by the leading
power is bounded by

    C_1 |z|^(-3)+C_2(2-sigma)|z|^(-q-1).

Thus the tail threshold can be chosen independently of sigma in a
fixed sufficiently small left neighborhood of two. In addition,
L_sigma K converges to K'' uniformly on every compact interval.

## FGT2. Exact power and its local limit

The integral defining c_(q,sigma) converges: centered Taylor
expansion gives an O(h^2) numerator at zero, the cusps at h=+/-1
are locally integrable, and sigma>q pays infinity. Scaling h by
|z| proves the exact power identity for z!=0.

On |h|<=1/2 the numerator is q(q-1)h^2+O(h^4). The normalized
integral of its leading term equals

    q(q-1)(1/2)^(2-sigma)=q(q-1)+O(2-sigma).

The normalized fourth-order remainder is O(2-sigma), uniformly
near two. On the complementary region the unnormalized integral
is uniformly bounded for sigma in a sufficiently small fixed
left neighborhood of two, including both finite cusps and the
power tail. Its normalized contribution is again O(2-sigma).
This proves (FGT1.2), including its sign.

## FGT3. The remainder imports are controlled globally

Set J=K-c|z|^q. Then J belongs to L1(R): it is locally integrable,
and q-3<-2 pays both tails. No differentiability of J at zero is
needed. Fix r=|z|>=2R_0+2 and split the integral at |h|=r/2.

For the smaller marks every intervening point has absolute value
at least r/2, so Taylor's theorem and the tail assumption give

    |J(z+h)+J(z-h)-2J(z)|<=C r^(q-5)h^2.

Its normalized integral is bounded by C r^(q-sigma-3), because
the factor 2-sigma cancels the small-mark power integral.

For larger marks, the departure term contributes at most
C(2-sigma)r^(q-sigma-3). For either receiving term, use
|h|^(-1-sigma)<=C r^(-1-sigma) and integrate |J(z+/-h)| over
the whole real line. This gives at most
C(2-sigma)r^(-1-sigma)||J||_1. These bounds prove (FGT1.1).
In particular the long jumps importing the compact angular core
are retained explicitly; they are the second term of that estimate.

## FGT4. Compact convergence and scope

On a fixed compact interval, uniform continuity of K'' controls
the small-mark Taylor remainder. The normalized small-mark second
moment tends to one. A fixed-away-from-zero mark region contributes
O(2-sigma), uniformly in the departure point on that compact set;
the growth |K(z)|<=C(1+|z|)^q and sigma_0>q pay its unbounded tail.
This proves compact uniform convergence to K''.

HSP's K satisfies the hypotheses with q=theta kappa and
c=(3/C_adjoint)^theta. FGT gives only the collision asymptotics.
A nonlocal superharmonic conclusion must additionally check the
changed kinetic transport coefficient 1/(1+sigma), convergence
of the actual scalar coefficient, and the angular region near
zero where that coefficient may have a boundary layer.
