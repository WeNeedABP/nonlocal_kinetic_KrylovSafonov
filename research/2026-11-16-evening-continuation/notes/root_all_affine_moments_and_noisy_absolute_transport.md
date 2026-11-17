# All affine moments and absolute transport under the actual noisy spatial law

Date: 2026-11-17 UTC. Author: /root.
Identifier: **APD26**, version 1, frozen for independent audit.
Status: complete extension of the physical annular argument to every
fixed positive affine-moment exponent. Exact-X transport and native
source traces remain separate obligations.

## 1. Statement and exact law

Keep KCS26 v2 and MAL26 v1's SAME constructed smooth ordinary full
natural law. Its original multiplier is increment even and between
lambda and Lambda relative to nu_d(dw)=|w|^(-d-sigma)dw; the natural
receiving measure is q g(v+w)/g(v) nu_d(dw), g=c<v>^(-d-sigma).
Keep all canonical drift, all physical marks, and a fixed positive
elapsed-time buffer. Observe raw position through

    Y=X_t+epsilon Z,
    k_epsilon(z)=c_b epsilon^(-d)<z/epsilon>^(-b), b>d.

For a fixed p>0 define

    Psi_(p,sigma)(epsilon)=
       epsilon^(p/(1+sigma)),       p<1+sigma;
       epsilon log(1/epsilon),     p=1+sigma;
       epsilon,                   p>1+sigma.         (APD1)

There are c_p>0 and epsilon_p>0 such that, at EVERY output y,

    E[|xi dot V_t-a|^p |Y=y]
       >=c_p Psi_(p,sigma)(epsilon)|xi|^p             (APD2)

for all vectors xi, all scalar centers a, and epsilon<epsilon_p.
The displayed integral may be extended nonnegative. No moment is
needed to prove the inequality; a finite actual p moment makes all
its posterior affine moments finite at every output. Constants
depend on the fixed p and are not uniform as p varies.

For p=2 this is MAL's covariance floor. For p=1 it gives the
absolute directional dispersion

    inf_a E[|xi dot V_t-a| |Y=y]
                       >=c epsilon^(1/(1+sigma))|xi|. (APD3)

The inherited NML eta-born law has a finite first moment for every
d>=1 and every sigma>0. Thus APD3 needs no higher-dimensional lift.
This does not identify a noisy conditional law with the exact-X fiber.

## 2. Single-window affine-p inputs, including the full receiver hole

Fix r<=1/4 and h satisfying

    h r^(-sigma)<=c_t,       h r/epsilon<=c_t.         (APD4)

Use the EXACT killed small-mark and last->r decomposition of KCS.
The small velocity process retains its canonical drift
O(r^(2-sigma)), jumps bounded by r and quadratic rate
O(r^(2-sigma)). Its scaled supremum has all fixed polynomial moments;
its probability of leaving a delta r tube is at most C c_t/delta^2.
The no-large killing is state dependent and lies between e^(-C c_t)
and one. These facts and the Student ratios are inherited KCS inputs,
not new physical truncations.

For a parent (x,v), remaining age s<=h and output y, the baseline
full receiving weight is

    rho(u)=q(t-s,x,v,u-v)g(u)/g(v)
       |u-v|^(-d-sigma)1_(|u-v|>r)
       k_epsilon(y-x-s u).

For every u outside the hole, KCS's ball
B_u=B_(r/4)(u+(r/2)(u-v)/|u-v|) lies outside the hole, has
|u'-u|<=3r/4, and satisfies rho(u')>=c rho(u) for u' in B_u.
This uses only the row ratio, ground ratio and s r/epsilon<=c_t.

For ANY p>0, the affine-moment integral on a radius-r/4 ball obeys

    int_(B_u) |xi dot u'-a|^p du'
                             >=c_p r^(d+p)|xi|^p.   (APD5)

One proof takes a fixed positive fraction of that ball on which the
affine scalar is separated from zero by c r|xi|, irrespective of a.
Equivalently scale to a unit ball and minimize its positive continuous
affine-moment integral over the scalar intercept. Convexity in that
intercept is not required, so the proof includes 0<p<1.

Multiply APD5 by rho(u), integrate, reverse nonnegative integrals and
use the overlap volume at most C r^d. This gives

    int rho(u)|xi dot u-a|^p du
                       >=c_p r^p|xi|^p int rho.      (APD6)

Every receiving tail is retained. On a good small suffix use FIRST

    |xi dot V_end-a|^p
       >= (|xi dot u-a|-delta r|xi|)_+^p >=0.

This nonnegative expression may be multiplied by lower bounds for
the kernel, killing and good-event probability. Only afterwards use

    (|z|-e)_+^p >= 2^(-p)|z|^p-e^p,  p>0.            (APD7)

For |z|>=2e the first term is valid directly; for |z|<2e the right
side is nonpositive. Choose delta small relative to the APD6 constant,
then c_t small enough for the good-event bound. This proves, for the
ENTIRE last->r output component,

    L_big,p,r(y;xi,a)>=c_p r^p|xi|^p m_big,r(y),      (APD8)

where L denotes the corresponding unnormalized affine-p loss.
Its terminal output mass is bounded above by the baseline mass using
the scaled small-supremum moments, exactly as in KCS.

In particular, if L_p=E[|xi dot V_t-a|^p k_epsilon(y-X_t)] is finite
and xi!=0, then

    m_big,r(y)<=C_p L_p/(r^p|xi|^p).                 (APD9)

The SAME arbitrary affine center a remains throughout.

## 3. Actual one-annular events and their losses

Use precisely MAL's actual event E_r: in [t-h,t] there is exactly
one mark >r, its time is in the middle third, its size is in (r,2r),
and its small prefix/suffix stay in their delta r velocity tubes.
This event is represented by the positive killed-small/annular/
killed-small term with both actual killing factors.

On E_r, the terminal position differs from the same parent's
free-flight point x+h v by at most C h r, so its observed kernel
is comparable to K_free=k_epsilon(y-x-hv). The original even
multiplier and ground give a lower annular receiving density
c |w|^(-d-sigma)dw, without asserting receiving symmetry.

The radial annulus has the elementary affine-p estimate

    int_(r<|w|<2r) |xi dot(v_s+w)-a|^p nu_d(dw)
                         >=c_p r^(p-sigma)|xi|^p,    (APD10)

uniformly in the arbitrary prefix velocity v_s and intercept a.
This follows from the same fixed-volume separation argument as
APD5. Use the nonnegative positive-part bound and APD7 to retain
it through the good suffix, choosing the fixed delta smaller if
needed. The good prefix has uniformly positive killed mass.
Integration over the middle-third time interval gives

    L_Er,p,parent >=c_p h r^(p-sigma)|xi|^p K_free.

The no->r output from that SAME parent is at most C K_free.
After integration over the actual mu_(t-h),

    L_Er,p(y;xi,a)
            >=c_p h r^(p-sigma)|xi|^p m_0,r(y).      (APD11)

This is a positive submeasure of the full law; no resampling of the
actual parents or later fields has occurred.

## 4. Disjoint scales and the exact moment transition

Set r_min=epsilon^(1/(1+sigma)), r_j=8^j r_min up to the last
r_j in (r_*/8,r_*], with fixed 0<r_*<=1/8. Put
h_j=c_t epsilon/r_j. Both APD4 inequalities hold, and all windows
fit the positive elapsed-time buffer when epsilon is small.

The events E_j are pairwise disjoint by MAL's exact argument:
a coarser annular mark occurs in its shorter middle-third window,
strictly later than the finer event's prescribed jump, and would
constitute a forbidden second >r_j mark in the finer longer window.
Good-prefix/suffix restrictions only shrink the events.
Consequently their nonnegative affine-p losses sum to at most L_p.

Apply APD11 and m_0,j=m-m_big,j:

    L_p>=c_p epsilon |xi|^p
               sum_j r_j^(p-1-sigma)[m-m_big,j].

For finite L_p use APD9 at every scale. After moving the resulting
nonnegative multiple of the SAME L_p to the left,

    (1+C_p epsilon sum_j r_j^(-1-sigma))L_p
       >=c_p epsilon |xi|^p m sum_j r_j^(p-1-sigma). (APD12)

The geometric coefficient on the left is bounded independently of
epsilon because epsilon r_min^(-1-sigma)=1. It need not be small.
If L_p is infinite, the desired lower bound already holds.

The remaining sum is dominated by the finest scale if p<1+sigma,
has logarithmically many equal terms if p=1+sigma, and is dominated
by the fixed coarsest scale if p>1+sigma. This proves APD1--2
after division by the strictly positive m(y). The case xi=0 is
immediate. This proof uses no finite actual p moment in the lower
bound itself.

## 5. Absolute transport for a common field on the noisy observation

Realize the independent Student vector Z ONCE on an augmented actual
probability space, keep it fixed in physical time, and set
Y_t=X_t+epsilon Z. Its one-time observation laws are exactly those
above, and Y'=V. A velocity jump leaves Y unchanged. Therefore,
for a C^1 field theta(t,y),

    D theta(t,Y_t)
       =partial_t theta(t,Y_t)+V_t dot grad_y theta(t,Y_t).

The full velocity jump generator, including its canonical drift,
annihilates this field because it has no velocity dependence.
At each output with nonzero gradient, apply APD3 with direction
grad theta and affine center -partial_t theta. It gives

    E[|partial_t theta(t,Y)+V dot grad theta(t,Y)|]
       >=c epsilon^(1/(1+sigma))
                         int m(t,y)|grad theta(t,y)|dy. (APD13)

Integrate in any fixed buffered physical interval. Use finite actual
first moments if a finite left side is required; otherwise the
inequality is valid as an extended nonnegative statement.

This is a precise application of inherited FVC to the AUGMENTED
noisy observation. It does not apply the same constant to theta(t,X),
does not differentiate a merely close value approximation, and does
not supply the unpaid literal-source full-generator trace. A physical
or observation scale varying in time would create its own derivative
and is outside APD13.

Original birth-measurable color sublaws obey the same estimates by
homogeneity and unchanged future row. Arbitrary conditioning on a
future reward is excluded. No live-harmonic-error weight is substituted
for an immutable-color mixture.

## 6. Provenance and target-facing limit

KCS26 v2, 0122ccf44a308c0f833da3ceb8aa4bbbf0fd6cf9:
exact full-row finite deletion, killed small segments, exterior-hole
geometry, and same-parent no-large remainder.

MAL26 v1, 4bd95f84378fc3ca3fcc761321a4869808fe7cfd:
exact ratio-8 disjoint annular events and same-affine-loss absorption
for p=2. Its complete frozen proof was read before writing APD.

FVC v1, research/2026-11-14-continuation/notes/conditional_velocity_fiber_dispersion_and_exact_transport_coercivity.md,
51672f7ed7c6f88610ddb4c0b660290f45356397:
the exact median/absolute-dispersion and common-field transport
formulations, read completely. FVC's exact-X premise remains distinct.

The extension here is the explicit p-dependent affine-moment transition
at p=1+sigma and the complete noisy absolute-transport corollary.
Root proposed the p=1 fixed-slab variant after KCS, then derived the
full p summation from the same actual event ledger. This is not a
claim of a new intrinsic velocity scale. Native communication and the
authoritative Holder theorem remain unresolved.

Storage: GitHub blob only while the local runtime is unavailable.
Root owns publication. Fixed deadline: 2026-11-17 05:39:07 UTC.
