# Centered hinge moments, optimizer source control, and the raw L2 boundary

Date: 19 November 2026 UTC. Author: `/root/receiving`.
Identifier: **CMM32**, version 1.
Status: auxiliary moment/source lemmas and an exact moment-interface
countercalibration. No native signed-current or target closure is claimed.

Root suggested the centered-decision binomial improvement. Receiving
independently derived the optimizer source consequence, the no-overshoot
gradient moment, and the raw countercalibration below. Exact native inputs
are FGH30 `e61dc208dbad20ff12859e70775cae676b2cba4b`, NPF31
`d44cd255e1b42db325046ea44cac471035b684b2`, and RHI28
`7b8cb6108da54d0dbe763823c233e2c02f381f58`; all were read completely.

## 1. Uniform moments at the one centered admissible decision

Write O=dist(W,[0,1]), and assume the actual overshoot moments

    E O^k <=(C alpha k)^k,       1<=k<=4Q,             (CMM1)

where Q>=3 is an integer. At native stages this is understood after
the fixed-alpha classical limit, with all original true box errors
retained until that limit. The AHB/NPF moment range permits 4Q for
Q of order log(1/alpha).

Set c_Q=2^(Q-1), and use the same normalized raw hinge A_a as LHE32.
The decision a=delta/2 is admissible in the expanded RHI range, and

    A_(delta/2)(W)<=1/2+O/delta.                       (CMM2)

For every integer n<=4Q, the binomial estimate gives

    E(1+2O/delta)^n
       <=1+sum_(k=1)^n binom(n,k)(2C alpha k/delta)^k
       <=sum_(k=0)^n (2eC alpha n/delta)^k.           (CMM3)

Consequently if `8eC alpha Q/delta<=1/2`, then

    E(1+2O/delta)^n<=2,                    n<=4Q,
    c_Q E A_(delta/2)^Q<=1,
    c_Q(E A_(delta/2)^(rQ))^(1/r)<=2^(1/r-1),
                                                   r=2,3,4.     (CMM4)

No factor alpha^(-omega) is necessary for this FIXED decision.
The schedule `Q=ceil(c log(1/alpha))`, `delta=D alpha log(1/alpha)`
satisfies the condition for sufficiently small fixed c/D. Ceilings
do not change the native parameter order. The moment range is fixed
at each alpha before j tends to infinity.

## 2. A uniform bound for the actual optimized source

Let mu be the actual live subprobability and K any probability
observation kernel, independent of its input. Define

    B(y)=min_a int K(y-z)c_Q A_a(W(z))^Q mu(dz),
    Bcal=int B(y)dy.

The centered competitor and CMM4 imply Bcal<=1. For a measurable
actual minimizing decision a_y, Holder on the SAME joint measure
`K(y-z)dy mu(dz)`, whose total mass is at most one, gives

    int dy int mu(dz)K(y-z)c_Q A_(a_y)(W)^(Q-1)
       <=c_Q^(1/Q) Bcal^((Q-1)/Q)<=2.                (CMM5)

Thus RHI's actual same-output source has integrated debit at most

    (2Q/delta)int e_j(t)dt,                          (CMM6)

when its nonnegative e_j is deterministic in t. For the native
e_j=h_j+O(alpha^2), Q/delta=O(1/alpha), this is O(alpha) after
the classical limit, without the former alpha^(-omega) loss.

This argument controls the first variation of the OPTIMAL loss, even
though CMM4 was proved at a fixed competitor. It uses only its Q-th
moment through Holder. It does not transfer the centered 2Q or 4Q
moments to the optimizer, nor bound the worst-decision cost of a
rare genuine receiver. Those require separate estimates.

## 3. A stronger optimizer bound when there are literally no overshoots

Assume now W is in [0,1] pointwise. A minimizing decision may be
chosen in [0,delta]. If the risk is positive the active condition
is interior; a zero-risk boundary case has all the following
quantities zero. Put

    u=a_y/delta in [0,1],     p=Q-1,
    Z=1_(W<a_y)A_(a_y)^p
                   -1_(W>a_y+1-delta)A_(a_y)^p.

Under the actual posterior at output y,

    E[Z|y]=0,
    -(1-u)^p<=Z<=u^p.                                (CMM7)

For any mean-zero random variable in [-b,a],
`Z^2<=(a-b)Z+ab` gives `E Z^2<=ab`. Hence

    E[A_(a_y)^(2Q-2)|y]
       <=[u(1-u)]^(Q-1)<=4^(-(Q-1)),
    c_Q^2 E[A_(a_y)^(2Q-2)|y]<=1.                    (CMM8)

In particular the conditional L2 norm of the genuine raw-loss
derivative is at most Q/delta. Equivalently, if r=2-2/Q, the
conditional Lr norm of the normalized optimal loss c_Q A^Q is
at most 1/2. This is an ACTUAL-optimizer fact, not the centered
competitor estimate. Its pointwise no-overshoot premise is essential.

## 4. All unconditional native-type overshoot moments do not extend CMM8

Here is an exact countercalibration to a uniform raw version based
ONLY on CMM1. Fix c,D,C>0 with

    rho=D/(C c)>=64,

and let p tend to infinity through integers. Set

    alpha_p=exp(-p/c),     Q=p+1,
    delta=D alpha_p p/c,
    z=rho^(-2),           epsilon=exp(-rho p z).

At one observation output take the raw conditional law

    W=-delta z  with probability epsilon,
    W=1         with probability 1-epsilon.           (CMM9)

Its overshoot is O=delta z on the first atom and zero otherwise.
With x=rho p z=O/(C alpha_p), for EVERY integer k>=1,

    E O^k=(C alpha_p)^k x^k exp(-x)
             <=(C alpha_p k/e)^k<=(C alpha_p k)^k.   (CMM10)

Thus the example satisfies more moments than the native finite-range
assumption demands. The centered competitor has uniformly bounded
moments CMM4, since rho>=64 and p is large.

The unique Q-hinge minimizer is interior. Writing A_L=u+z and
A_R=1-u, its first-order equation and total available gap are

    epsilon A_L^p=(1-epsilon)A_R^p,
    A_L+A_R=1+z.

For S=epsilon^(1/p)+(1-epsilon)^(1/p), explicitly

    A_L=(1+z)(1-epsilon)^(1/p)/S,
    A_R=(1+z)epsilon^(1/p)/S.                         (CMM11)

For the fixed z above and large p, u=A_L-z lies strictly between
zero and one; the ordinary admissible range already contains it.
At this TRUE optimizer,

    c_Q^2 E A^(2Q-2)
       =4^p(1+z)^(2p)epsilon(1-epsilon)/S^(2p).       (CMM12)

Its normalized logarithm tends to

    lim_(p->infinity)(1/p)log[c_Q^2 E A^(2Q-2)]
        =2log(1+z)-2log cosh(rho z/2)>0.             (CMM13)

For z=rho^(-2), use log(1+z)>=z-z^2/2 and
log cosh(s)<=s^2/2. The right side is at least
`7/(4rho^2)-1/rho^4`, hence positive. The optimizer's normalized
gradient L2 moment therefore diverges exponentially in p despite
ALL the moment bounds CMM10 and the uniform centered moments.

This does not contradict CMM5: the optimized Q-th risk remains
uniformly bounded, while the stronger 2Q-2 moment need not. The
example also makes no claim to realize a complete native history,
a common kinetic observation, or balanced original color submasses.
It disproves a moment transfer based solely on unconditional
overshoot moments and pointwise minimization. An actual-history
argument may have additional information unavailable in CMM9.

## 5. Consequence for the active endpoint problem

The uniform centered and actual first-variation estimates CMM4--6
are legitimate improvements in the NPF/LHE source ledger. CMM8 is
available only when the raw input really lies in [0,1]. A clipped
replacement changes the original hinge field and its source/receiving
ledger. CMM13 shows that unconditional high overshoot moments alone
do not justify doing so at the quadratic optimizer level.

The remaining signed endpoint/receiving-current comparison must
retain either a proved raw higher-moment bound with its actual loss,
or a native history identity that does not need that false transfer.
