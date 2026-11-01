# Finite Frostman crossing traces need not respect source occupation

Date: 2026-11-01. Author: `/root/carrier_packing`.
Status: complete kinematic and martingale diagnostic. The jump row is
zero, so this deliberately lacks the stable lower floor. It is not
a counterexample to the target or to a lower-active source estimate.

## FCS1. A nonatomic initial law of small dimension

Fix an integer R>16 and let

    C={sum_(n>=1)(R-1) xi_n R^(-n):xi_n in {0,1}}.

Let m be its equal-weight Bernoulli probability and put
d=log(2)/log(R)<1/4. The set C has covering number O(r^(-d)), and
m(B_r(x))<=C_R r^d. Take independent X_0,V_0 with law m, and define

    V_t=V_0,       X_t=X_0+tV_0,       0<=t<=2.       (FCS1)

This is an actual adapted kinetic law with a bounded martingale
velocity, X'=V, and an increment-even zero jump compensator. Every
stable upper bound holds, while no positive stable lower bound holds.
Both X_t and V_t are nonatomic.

More generally, all normalized linear phase projections have a
uniform positive Frostman exponent on this time interval. Indeed

    A X_t+B V_t=A X_0+(At+B)V_0.

For |A|+|B|=1 and 0<=t<=2, at least one of |A| or |At+B| is at least
1/4. Conditioning on the other initial coordinate and applying the
bound for m proves a uniform O(r^d) concentration estimate. This is
an unconditioned estimate; after retaining the full initial history,
the future is deterministic and the conditional lower-floor estimate
is absent.

## FCS2. A deterministic null set contains every crossing time

Let A=C x C be the initial phase support. Define

    E={ (x'-x)/(v-v'):
             (x,v),(x',v') in A, v!=v'} intersect [1/2,2].      (FCS2)

On each compact subset |v-v'|>=1/n, the displayed ratio is Lipschitz.
The domain A x A has covering exponent 4d<1, so each such image
has Hausdorff dimension at most 4d. Their countable union E is Borel
(a countable union of compact images intersected with the closed time
strip), has dimension at most 4d, and is Lebesgue null.

For t in [1/2,2] outside E, the projection (x,v)->x+tv is injective
on A. The joint map

    (t,x,v)->(t,x+tv)

is therefore Borel and injective on ([1/2,2] minus E) x A. Its inverse
on its Borel image is Borel. Recovering v with this inverse and
extending by zero defines a deterministic finite Borel b(t,x) such
that

    V_t=b(t,X_t) for every t outside E, almost surely.         (FCS3)

Thus this diagnostic even has a whole time-occupation monokinetic
graph. It solves the free kinetic equation, so all bounded smooth
velocity entropy currents are conserved. Neither fact creates the
missing stable lower activity.

## FCS3. Its pair trace is singular relative to source occupation

For independent copies put D=X-X' and W=V_0-V'_0. On W>0 the unique
crossing time is tau=(X'_0-X_0)/W. The spatial-tube trace measures
on the interior time strip satisfy

    delta^(-1) E[1_(0<D_t<delta) W_+^p]dt
       weakly -> nu(dt)
       :=E[W_+^(p-1) 1_(tau in [1/2,2]) delta_tau(dt)]        (FCS4)

for every p>1. This follows by integrating a continuous test over
(tau,tau+delta/W) and using the bound W^(p-1)<=1. Boundary crossing
times have probability zero, since the independent nonatomic initial
positions make their difference nonatomic conditional on velocities.

The limit has strictly positive mass. For example, with probability
1/16, X_0 and V'_0 lie in the left first-generation interval while
X'_0 and V_0 lie in the right one. On that event

    W>=1-2/R,      tau in [1-2/R,(1-2/R)^(-1)] subset (1/2,2).

All nonzero mass of nu is carried by E, because E contains every
crossing time. Nonetheless nu has a positive time Frostman exponent:
a crossing in an interval of length h requires its initial relative
position to lie within h of the corresponding level, since 0<W<=1.
The uniform m concentration bound, after conditioning on all other
initial variables, gives nu(I)<=C_R |I|^d.

Let rho denote ordinary one-particle occupation. The deterministic
source set E x R x [0,1] has rho mass zero but the limiting pair
source trace has positive mass there. To avoid evaluating prelimit
dt measures on a null time set, choose open O_n containing E with
|O_n| tending to zero and put F_n=O_n x [0,3] x [0,1]. All relevant
paths lie in this bounded phase box. Then

    rho(F_n)<=|O_n| -> 0,
    liminf_(delta->0) nu_delta(F_n)>=nu(E)>0.         (FCS5)

The second assertion is Portmanteau for the open time set. Thus no
uniform modulus of source-occupation absolute continuity, in
particular no C rho(F)^theta bound, follows from the bounded pair
trace, its time Frostman estimate, kinetic chronology, monokinetic
occupation, bounded martingale velocity, and unconditioned phase
projection bounds alone.

## FCS4. The actual remaining input

This example fails exactly the positive stable lower compensator and
its conditional future-innovation estimates. It cannot be substituted
for the actual law in the original problem. It shows why PCT and PTF,
whose finite-crossing part uses only upper activity and whose first
crossing uses an unconditioned marginal estimate, do not by themselves
prove the requested arbitrary-source domination. A positive result
must use lower-active conditional chronology in an additional way.

