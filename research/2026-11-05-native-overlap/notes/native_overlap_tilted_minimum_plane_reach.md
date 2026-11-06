# A finite-index tilted minimum reaches a prescribed spatial plane

Date: 2026-11-05. Author: /root/native_overlap.
Abbreviation: TPR.
Status: proved auxiliary source-sensitive reachability statement;
independent audit requested. It does not prove full-fiber overlap.

## 1. Scope and ancestry

PWS exhibits a spatial wall compatible with finite receiving fibers
and finite Brownian-proximal height/curvature moments, but incompatible
with the native source inequality at incoming receiving velocities.
This note checks a direct source-sensitive exclusion of that wall.

The conclusion is consistent with NET's source-paid endpoint tubes
and does not replace or strengthen them into spatial coverage.
The point here is a finite-index constrained-minimum proof, with a
literal same-fiber receiver seed and a fixed finite height. No
derivative of an infinite limiting wall is used.

Inputs retained:

* NET, \`../../2026-11-04-window/core_near_extremal_transport_envelope.md\`,
  blob \`a2df8ab8a4492258f59e4dff574ade80b5dc83b0\`.
* NED's essential-source extrema passage, used in GMT Section 3.
* GMT, \`native_overlap_global_minimum_time_budget.md\`,
  blob \`a06780d2e1010f836d7fdf24fc3ac23a3c4d737e\`.
* SPC positivity and coercivity on a fixed time strip.
* CFE or GMT/GBR for actual prelimit receiving-fiber L1 seeds.

Throughout, all centers, penalties, source compacts, receiving radii,
and height bounds are fixed before the native index tends to infinity.

## 2. Finite-index hypotheses and seed

Fix a time interval [0,tau], a unit vector e in R^d, and a plane

    Pi={x:x dot e=a}.

Let h_j be positive native classical fields with

    h_j>=0,
    T h_j+L_(k_j)h_j<=G+epsilon_j,  epsilon_j->0,         (TPR1)

on every required fixed source compact. G is a finite constant on
this strip; the decaying native source can be bounded this way on a
fixed strip. Rows are unchanged and increment even, with
lambda<=k_j<=Lambda. The source cap may hold essentially, and
distant receiving values may be Borel. Uniform coercivity on the
strip confines every fixed h_j sublevel to one common phase compact.

Suppose one actual time-zero spatial fiber x_j lies to the right
of Pi, with

    0<=x_j dot e-a<=D,                                  (TPR2)

and that for an incoming radius R to be fixed, there are actual
receivers c_j such that

    |c_j+R e|<=R/8,  h_j(0,x_j,c_j)<=K.                  (TPR3)

Here D and K are uniform finite numbers. An L1 bound on the actual
fiber in B(-R e,R/8) supplies such c_j, with K equal to its average
bound. Thus TPR3 does not require a pointwise recovery at one
prescribed receiver. CFE/GMT/GBR give exactly this sort of seed after
R has been fixed.

The statement and proof also allow actual starting times s_j in a
fixed compact interval, with s_j converging after extraction. One
then translates time separately for each j and uses the same
uniform strip bounds.

## 3. Constrained tilted minima and the negative curvature estimate

Increase the receiver bound K by one, retaining the same notation,
so that the actual bound in TPR3 is at most K-1. This supplies a
strict initial margin. Choose A>0 and write

    H=K+A D,  b=16 H/R^2.                               (TPR4)

Enlarge K slightly if necessary so H>0. Define

    m_j(t)=min_(x dot e>=a, v)
         [h_j(t,x,v)+A(x dot e-a)+b|v-c_j|^2].           (TPR5)

The seed gives m_j(0)<=H-1. Below H+1, uniform coercivity confines all
minimizers to the interior of one sufficiently large phase box.
Thus the minimum can first be taken in that fixed box, with the
native index chosen afterwards. While m_j<=H it is the true
constrained minimum, attained in a common compact.

At any minimizer with m_j<=H,

    h_j<=H,  |v-c_j|<=sqrt(H/b)=R/4,

and consequently

    v dot e<=-R/2.                                     (TPR6)

If x dot e>a, the source is spatially interior and

    grad_x h_j=-A e,
    partial_t h_j=m_j'(t)                              (TPR7)

at almost every differentiability time of the minimum. The
finite-index minimum is locally Lipschitz because the field is
classical on the fixed compact. As usual, at a differentiability
time the temporal identity holds for every active minimizer.

For all receiving marks at the same spatial fiber, the minimizing
inequality and positivity give

    delta_q^2 h_j>=-2b|q|^2,
    delta_q^2 h_j>=-2h_j.

Hence at this source

    L_(k_j)h_j
       >=-Lambda integral min(b|q|^2,h_j) nu(dq)
       >=-C_(d,sigma) Lambda b^(sigma/2)
                                     H^(1-sigma/2).    (TPR8)

For the radial measure nu(dq)=|q|^(-d-sigma)dq, one may take

    C_(d,sigma)=|S^(d-1)|[1/(2-sigma)+1/sigma].

The estimate uses the whole original receiving exterior through its
positive lower bound; no artificial zero exterior is introduced.

### Essential-source and Borel-tail version

For rigor one does not pass the full positive Borel tail to the
minimizer. Fix a receiving radius Q>=sqrt(H/b)=R/4 before j. At
nearby equation points the exterior |q|>Q is bounded below by

    -Lambda h_j(t,x,v) nu(|q|>Q),

because every original receiving value is nonnegative. This bound
is continuous in the classical source value. The finite-radius
lower Pucci expression is continuous on the chosen source/receiver
compact, by the local velocity Hessian near zero and continuity on
finite annuli. Passing essential equation points to the interior
minimum gives the finite-radius inequality plus this explicit tail
bound.

At the minimum, the lower bound for |q|<=Q is
\`-min(b|q|^2,h_j)\`; because Q>=sqrt(H/b), the exterior term is
exactly the same admissible bound \`-h_j\` used in the radial integral
in TPR8. Thus TPR8 enters the source inequality without a full
positive-tail passage, a row evaluation on a null source set, or
continuity of distant receiving values.

This is the same finite-radius/explicit-negative-tail order used
by NED/GMT, now at a tilted quadratic minimum.

## 4. The incoming source forces a boundary contact in finite time

At an interior minimizer, TPR1, TPR6--8 give

    m_j'(t)
       <=G+epsilon_j-A R/2+C_1 H R^(-sigma),             (TPR9)

where \`C_1=C_(d,sigma)Lambda 16^(sigma/2)\`.

The parameters can be chosen in the following order. First select
one finite R satisfying

    R tau>=8(D+1),
    R^(1+sigma)>=8 C_1(D+1),  R>=1.                     (TPR10)

Then obtain the finite receiving seed K at that R. Finally choose
one finite A such that

    A>=K,
    G+1+C_1 K R^(-sigma)<=A R/8.                        (TPR11)

The first term containing D in TPR9 is at most A R/8 by TPR10,
and the remaining source and K term is at most A R/8 by TPR11,
for all large j. Thus, while the minimum is interior and below H,

    m_j'(t)<=-A R/4.                                   (TPR12)

A first-crossing argument prevents m_j from exceeding H before
it has a boundary minimizer: it starts below H and has strictly
negative derivative whenever it could approach that level from
below. The strict initial margin excludes an immediate exit from
the threshold at time zero. If there were no boundary minimizer
on [0,tau], integration
would give

    m_j(tau)<=H-A R tau/4
       <=A(D+1)-2A(D+1)<0,

contradicting positivity of every term in TPR5.

Therefore for every sufficiently large j there exist

    t_j in [0,tau],  x_j^* dot e=a,  v_j^*,

with

    h_j(t_j,x_j^*,v_j^*)<=H.                            (TPR13)

All these phases lie in the common compact fixed before j.

For completeness, the first-boundary time is well defined after
restriction to that compact: the set of times admitting a boundary
minimizer below H is closed, by continuity and compactness. Prior
to that time all minimizing points are spatially interior. The
same argument can be formulated up to the first crossing of H+eta
and then eta decreased to zero.

## 5. Native limit and precise consequence

Pass to the SAME common epigraph subsequence used for the native
profiles, and then extract the compact phases in TPR13. The lower
half-relaxed/epigraph limit satisfies

    h(t_*,x_*,v_*)<=H,
    x_* dot e=a,  0<=t_*<=tau.                          (TPR14)

The actual finite height H was fixed before j. There is no
approximation whose heights are then sent to infinity.

In particular a limiting native field with the stated receiver seed
cannot be identically infinite on the entire plane Pi throughout
the time interval. This rules out PWS's persistent infinite wall
using the original source inequality, rather than a bare moment
budget.

The statement has important limits:

* It gives a finite phase on the plane at some time. It does not
  claim that the full receiving fiber is finite at that time.
* A boundary constrained minimum is not automatically an unrestricted
  spacetime lower contact of the limiting field.
* For d>1 it does not prescribe the transverse spatial coordinates.
* Applying it separately to two colors does not synchronize their
  hitting times or their finite receiving fibers.

In particular it does not resolve the trace obstruction at an
isolated crossing of two finite-height paths. NET already shows
why source-paid directional reachability is possible; TPR records
a direct finite-index incoming-contact proof and the exact
source premise that the PWS calibration lacks.

