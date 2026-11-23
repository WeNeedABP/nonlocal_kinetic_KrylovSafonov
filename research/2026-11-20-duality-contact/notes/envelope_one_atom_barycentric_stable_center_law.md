# OAC35 — A full stable center law for one-atom convex-envelope moves

20 November 2026. Author: `/root/envelope`.
**Auxiliary theorem under the explicit global classical hypotheses below;
independent audit requested.** The unrestricted target remains open.

This note makes the one-atom barycentric jump suggestion concrete. A
transported convex penalty with linear-minus-logarithmic growth avoids the
divergent full-tail quadratic variance price at EVERY `0<sigma<2`.
The resulting center row is continuous and uniformly stable elliptic.
Its law pays genuine original-contact heights, source reserves, and the
literal one-atom receiving gaps. Its selected contact mean need not itself
be a kinetic process or a pure colour.

Prior-state check: the current approaches index, integrated catalog and
20 November source index were searched for one-atom/barycentric stable
laws and linear-growth/recession penalties. RAP31, exact blob
`fb217c8fcd68b05fd27c8e870c62a6fc3f8f8e52`, was reread in full. Its
continuous extremal-row/finite-annulus construction is used here with
explicitly different convex-envelope geometry. The existing JPF/ACI and
PFK results supply barycentric kinetic calculus, but do not supply the
one-atom law or the combined full-tail price proved below. A copy of RAP31
is retained under `provenance/envelope_sources/` at its original path.

## O1. Scope, signs, and conclusions

Let `m=2d`, `N=m+1`, `0<sigma<2`, and `nu(dw)=|w|^(-d-sigma)dw`.
On a fixed finite interval `[0,T]`, write

    D=partial_t+Bz dot grad_z,    Bz=(epsilon v,0),
    epsilon in {1,-1},
    L_k F=(1/2) integral delta_w^2 F k(t,z,w)nu(dw).

Here `delta_w^2` shifts the velocity by `+w,-w`. The sign `epsilon=-1`
allows an original backward-time experiment after reversing physical
time. All signs below refer to this displayed `D+L` convention.

Assume ONE original field `F` satisfies

    0<=F<=M,
    D F+L_k F<=A-R,
    lambda<=k(t,z,w)=k(t,z,-w)<=Lambda,                  (O1)

globally in phase, where `A>=0`, `R>=0` is continuous, and `k` is only
Borel. Assume `F` is C1 in time/position and C2 in velocity, with the
first phase derivatives and velocity Hessian jointly continuous and
globally bounded. Local continuity of the time derivative suffices;
the source inequality bounds its positive free-flow combination. All
finite-stage derivative constants may depend on this ONE field. This
is an auxiliary global hypothesis, not an automatic globalization of a
native expanding-box field.

Choose an invertible matrix `A_t=A_0 exp(-tB)` and `c>0`. Set

    s(u)=sqrt(1+|u|^2),
    psi(u)=s(u)-log(1+s(u)),
    q(t,z)=c psi(A_t z),
    Gamma=conv(q+F),       K=Gamma-q.                   (O2)

The convex envelope is the lower closed convex envelope in the FULL
phase at each time. It has compact genuine active representations on
every compact set of centers, and

    0<=K<=F<=M.                                         (O3)

For an active representation `a=(theta_i,a_i)_(i=1)^N`, with zero
weights allowed, define the literal one-atom gap

    G_i(t,z,w;a)
      =sum_(l!=i) theta_l(q+F)(t,a_l)
         +theta_i(q+F)(t,a_i+(0,w))
         -Gamma(t,z+(0,theta_i w)) >=0.                 (O4)

The convention is `G_i=0` when `theta_i=0`. Define

    C_a=sum_i theta_i R(t,a_i)
                      +lambda sum_i integral G_i(t,z,w;a)nu(dw),
    ell(t,z)=min_(a active) C_a,
    A_K(t,z)=integral |delta_w^2 K(t,z)|nu(dw).          (O5)

Every integral in (O5) is finite at this fixed classical stage.
The function `ell` is nonnegative and lower semicontinuous; `A_K`
is bounded and continuous.

Put

    lambda_*=lambda N^(-(sigma-1)_+),
    Lambda_*=Lambda N^((1-sigma)_+),
    r_0(w)=min(|w|^2,1),
    a_w=delta_w^2 K(t,z),
    k_K=(Lambda_*+lambda_*)/2
          -(Lambda_*/2) a_w/sqrt(a_w^2+eta^2 r_0(w)^2), (O6)

where `eta>0` is an arbitrary smoothing margin. This row is even,
continuous in `(t,z)` for each `w!=0`, and

    lambda_*/2<=k_K<=Lambda_*+lambda_*/2.                (O7)

There exists an actual full stable kinetic center law with this row,
with `X'=epsilon V`, and any prescribed compact initial law. For every
bounded honest stopping time `tau` whose sending states lie in a fixed
compact phase region `U`, it satisfies

    E K(tau,Z_tau)
      +E integral_0^tau [ell+(lambda_*/4)A_K](t,Z_t)dt
    <=E K(0,Z_0)
      +E integral_0^tau [A+C_eta
          +C_U c(1+log(1+K(t,Z_t)/c))]dt,              (O8)

where

    C_eta=(Lambda_* eta/4) integral r_0(w)nu(dw).

`C_U` depends on the fixed time strip, transported linear metric,
`d,sigma,lambda,Lambda`, and `U`, but not on `M` or the finite-stage
derivatives. The true receiving value at a jump exit is retained in
`K(tau,Z_tau)`. The actual law is not the possibly discontinuous pulled
original-row mixture. The original rows enter the exact comparison;
the continuous row (O6) is the explicitly constructed compatible row.

The expectation in (O8) is finite. A useful elementary consequence is a
bound independent of `M`: since `c log(1+r/c)<=r`, Gronwall gives

    sup_(t<=T) E K(t wedge tau,Z_(t wedge tau))
      <=[E K(0,Z_0)+(A+C_eta+C_U c)T] exp(C_U T).       (O9)

Substitution in (O8) pays the same full contact cost. Sharper logarithmic
ODE estimates may be used, but are not required for the theorem.

## O2. Why this linear-growth penalty still has compact genuine contacts

The derivatives of `psi` are

    grad psi(u)=u/(1+s),
    D^2 psi=I/(1+s)-u tensor u/[s(1+s)^2].             (O10)

Its tangential eigenvalue is `1/(1+s)` and its radial eigenvalue is
`1/[s(1+s)]`. Thus it is smooth, strictly convex, globally Lipschitz,
and has globally bounded Hessian. Moreover

    psi(u)-|u| -> -infinity logarithmically,
    psi(u)>=s(u)/2-C.                                  (O11)

The effective domain of its conjugate is the OPEN unit ball. Indeed,
for slopes of norm less than one, linear coercivity makes the supremum
finite. At a slope of norm one, the ray in its direction gives a
quantity growing like `log r`; larger slopes also give infinity.

Since `0<=F<=M`,

    q^*(p)-M<=(q+F)^*(p)<=q^*(p).                      (O12)

Consequently the conjugate domain of `Gamma` is exactly the open
transported ellipsoid `|A_t^(-T)p|<c`. Every subgradient `p` of the
finite convex `Gamma` at a finite center has finite conjugate value,
so it lies strictly inside that ellipsoid. On any compact center/time
set the subgradients stay a positive distance from its boundary:
`Gamma^*(p)=p dot z-Gamma(z)` is uniformly bounded there, whereas
`q^*(p)` tends to infinity at the boundary, by (O11)--(O12).

For every such supporting normal the minimizers of
`q+F-p dot a` form a compact nonempty set. The center belongs to their
convex hull. One direct proof is to separate it from that hull if not;
the resulting directional derivative of `(q+F)^*` would contradict
the subgradient relation for the center. Removing affine dependences
reduces a convex representation to at most `m+1` points. Each positive
atom is a genuine contact with the common supporting normal.

The preceding compactness is uniform on compact center/time sets.
One may pad a shorter representation by zero-weight points in the same
compact contact set. The resulting active-array set, including its
common normal, has a locally compact closed graph. This convention
avoids arbitrary escaping zero-weight locations.

The logarithmic recession correction is material. A purely linear-growth
convex penalty with a finite conjugate value on its boundary can admit
representations attained only after a point escapes to infinity. The
present penalty excludes that boundary phenomenon.

## O3. Regularity and the exact kinetic derivative

At a contact of `Gamma` with the C1 obstacle, every supporting normal
equals the obstacle gradient. An active representation at any center
then shows that two supporting normals at that center must agree at
each positive atom. Thus `Gamma` is C1 in phase. Its gradient is
continuous by convexity. No position Hessian of `F` has been used.

Translate every atom in an active representation by the same vertical
increment. The global velocity Hessian bound of `F` and (O10) give a
uniform upper bound for `delta_w^2 Gamma` by `C|w|^2`. Convexity gives
the lower bound zero. Therefore `Gamma`, and hence `K`, is C1,1 in
velocity with a finite global bound. Since `K` is bounded, this proves
the boundedness and continuity of `A_K` by dominated convergence.

The function `K` is globally Lipschitz in phase: it is bounded and
globally semiconvex, because `Gamma` is convex and `D^2 q` is bounded.
The elementary one-dimensional semiconvex lower inequality in the
gradient direction gives a bound of order `sqrt(c M)` with the fixed
metric constant. Local time Lipschitz regularity follows by comparing
active representations on their common local compact and using the
continuous time derivative of the obstacle.

Along any finite free-flight segment `z'=Bz`, `K` is absolutely
continuous. Transport every point of a fixed active representation
by the SAME free flow. Its mean follows the center flow and `Dq=0`.
At every time where the center derivative exists, the two one-sided
touching inequalities give, for EVERY active representation,

    D_flow K(t,z)=sum_i theta_i D F(t,a_i).              (O13)

This differentiates fixed smooth competitors. It neither differentiates
an arbitrary selected contact map nor assumes its temporal BV.

## O4. One-atom jumps and the structural pulled mixture

Fix an active array. Moving only its i-th atom by `(0,w)` changes the
center by `(0,theta_i w)`. The definition of the actual gap gives

    Delta_(theta_i w) K(t,z)
      =theta_i Delta_w F(t,a_i)
        +theta_i Delta_w q(t,a_i)-Delta_(theta_i w)q(t,z)
        -G_i(t,z,w;a).                                  (O14)

The corresponding full center row is

    k_hat(t,z,u;a)
       =sum_(theta_i>0) theta_i^sigma
                            k(t,a_i,u/theta_i).         (O15)

Change of variables in the stable mark measure gives the power
`theta_i^sigma`, with no additional weight. Since at most `N` weights
sum to one,

    lambda_*<=k_hat<=Lambda_*.                          (O16)

Pair (O14), multiply by each ORIGINAL row, and sum. Keeping the
combined penalty increment inside its integral yields the exact identity

    D_flow K+L_(k_hat)K
      =sum_i theta_i[D F+L_(k_i)F](t,a_i)
         +P_q(t,z;a)
         -sum_i integral G_i(t,z,w;a)k_i(w)nu(dw),       (O17)

where

    P_q=(1/2)sum_i integral
       [theta_i delta_w^2 q(t,a_i)
                  -delta_(theta_i w)^2 q(t,z)]k_i(w)nu(dw). (O18)

For `sigma<=1`, the separate full operators of `q` generally diverge.
Equation (O18) is a convergent combined integral, not the subtraction
of two divergent quantities. The next section proves this convergence
and its upper price directly, also for nonscalar original rows.

## O5. Full-tail cancellation and the logarithmic price

Write `s_a=s(A_t a)`, `s_z=s(A_t z)`, and
`b=A_t(0,w)`. For any `theta in [0,1]`, (O10) and convexity give

    theta delta_w^2 q(a)-delta_(theta w)^2 q(z)
                         <=C c theta |w|^2,  |w|<=1.   (O19)

For arbitrary marks, the Lipschitz bound for `s` and the positivity of
the receiving logarithms give

    delta_w^2 q(a)<=2c|b|+2c log(1+s_a).

On the other hand, `s(A_tz+theta b)+s(A_tz-theta b)>=2theta|b|`
and each receiving `s` is at most `s_z+theta|b|`. Hence

    delta_(theta w)^2 q(z)
      >=2c theta|b|-2q(z)-2c log(1+s_z+theta|b|).

Subtracting gives the pointwise upper bound

    theta delta_w^2 q(a)-delta_(theta w)^2 q(z)
      <=2q(z)+2c theta log(1+s_a)
                         +2c log(1+s_z+theta|b|).        (O20)

The leading linear tail cancels BEFORE integration for each original
row separately. This cancellation does not require two rows to agree.

At an active array, Jensen and (O3) imply

    sum_i theta_i q(a_i)-q(z)
          =K(z)-sum_i theta_i F(a_i) in [0,K(z)].       (O21)

By (O11) and concavity of the logarithm,

    sum_i theta_i log(1+s_(a_i))
       <=C+log(2+[q(z)+K(z)]/c).                       (O22)

For the last term in (O20), use
`log(1+s_z+|b|)<=log(1+s_z)+log(1+|b|)` and
`log(1+s_z)<=C+q(z)/c`. Integrating the NONNEGATIVE upper bounds
(O19)--(O20), using `k_i<=Lambda`, gives

    P_q<=C[q(z)+c+c log(2+[q(z)+K(z)]/c)].              (O23)

The integral of `log(1+C|w|)` over `|w|>1` against `nu` is finite
for every `sigma>0`. On a compact center region this becomes

    P_q<=C_U c[1+log(1+K(z)/c)].                       (O24)

This argument remains valid if, separately for each i, any inner mark
region is deleted: the same nonnegative integrable majorants apply.
This fact is needed in the actual finite-annulus construction.

For absolute convergence of (O18), the reverse estimates give an
absolute bound by `C[1+log(2+|w|)]` on each local active-array compact;
at small marks use the bounded Hessian. Constants in this convergence
statement may depend on that compact and on `c`. Similarly (O14),
`0<=K,F<=M`, and cancellation of the leading linear increment give a
logarithmic integrable outer bound for EACH `G_i`, uniformly over the
local active-array compact, including `theta_i` tending to zero.
At small marks the common supporting normal cancels the first
derivative of (O4); the velocity C1,1 bounds give `G_i<=C|w|^2`.
Thus `sum integral G_i nu` is continuous in all active-array variables
by dominated convergence. This proves the cost properties in (O5).

## O6. Continuous compatible row and the strict curvature reserve

For every real `a`, every `k_hat in [lambda_*,Lambda_*]`, and
`r>=0`, the smoothed extremal scalar choice in (O6) satisfies

    k_K a<=k_hat a-(lambda_*/2)|a|
                                      +(Lambda_* eta/2)r. (O25)

For `a>=0` use `k_hat>=lambda_*`; for `a<=0` use
`k_hat<=Lambda_*`. In both cases the remaining error is bounded by
`(Lambda_*/2)[|a|-a^2/sqrt(a^2+eta^2r^2)]<=Lambda_* eta r/2`.

Combining (O1), (O17), (O23), and (O25) proves at free-flow
differentiation points

    D_flow K+L_(k_K)K
      <=A+P_bound(t,z,K)+C_eta
           -ell(t,z)-(lambda_*/4)A_K(t,z).             (O26)

This holds for every active array before taking the minimum. The
original gap coefficient may be lowered to `lambda` because the
gaps are nonnegative. No original row is replaced inside a source
evaluation. The compatible row is deliberately different from (O15).

## O7. Actual finite-annulus laws and the small-weight cutoff issue

For `r>0`, construct the compound-Poisson kinetic law with the full
finite row `k_K 1_(|u|>r)` by constant-rate thinning and free flights.
The ordinary path chain rule applies to the bounded, free-flight
absolutely continuous `K`. There is no unproved infinite-activity
Dynkin formula for the envelope at this step.

There is a real weight issue in using (O17) after truncation: the center
condition `|u|>r` becomes `|w|>r/theta_i` at atom i. It cannot be
replaced by the same original cutoff r. The omitted ORIGINAL smooth
field has the uniform bound

    sum_i theta_i integral_(|w|<=r/theta_i)
                              |delta_w^2 F(t,a_i)|nu(dw)
                    <=C_F r^gamma,                     (O27)
    gamma=min(1,2-sigma)>0,       0<r<=1.

To verify it, use `|delta_w^2 F|<=C_F min(|w|^2,1)`.
For `theta_i>=r` the contribution is bounded by
`C_F r^(2-sigma)theta_i^(sigma-1)`; for `theta_i<r` it is at most
`C_F theta_i<=C_F r`. If `sigma<1`, the former expression is at
most `C_F r`; if `sigma>=1`, it is at most `C_F r^(2-sigma)`.
There are at most N terms. The convention at zero weights is zero.

Fix a second center mark threshold `rho>r` and set

    C_(a,rho)=sum_i theta_i R(t,a_i)
          +lambda sum_i integral_(|theta_i w|>rho) G_i nu,
    ell_rho=min_(a active) C_(a,rho).                   (O28)

The active-array cost in (O28) is continuous, including at a zero
weight: its omitted tail moves to infinity, and the logarithmic
majorant in O5 is integrable. Thus `ell_rho` is nonnegative and
lower semicontinuous. As `rho` decreases to zero,

    ell_rho increases to ell.                           (O29)

Compactness of minimizing arrays proves interchange with the monotone
limit: a convergent subsequence of minimizers must dominate every fixed
truncated cost at its limiting active array.

The truncated counterpart of (O26) therefore gives

    D_flow K+L_(k_K,>r)K
      <=A+P_bound+C_eta+C_F r^gamma
            -ell_rho-(lambda_*/4)A_K^(>r).             (O30)

The penalty bound is valid for the atom-dependent deleted inner
regions by the last paragraph of O5. Every original large mark is
retained. The only discarded original-field source contribution is
the quantified vanishing error (O27).

## O8. Full law, conditional passage, and honest local stops

The rows in (O7) are bounded and continuous in state/time at each
nonzero mark. For every smooth compact phase test, their full
generator is continuous and bounded by dominated convergence, and
the finite-annulus generator differs uniformly by `O(r^(2-sigma))`.
The upper stable-row bounds give compact containment and stopping-time
increment bounds: jump rates above a are at most `C a^(-sigma)` and
brackets below a are at most `C a^(2-sigma)`. The usual truncation of
the large-jump sum and these small-jump brackets give tight velocity
laws; position is their time integral. Equivalently this is precisely
the continuous-generator annulus passage proved in RAP31, Section 4.

Every tight subsequential limit solves the full `k_K` martingale
problem. The vanishing small-mark bracket excludes an additional
Brownian part, and the jump compensator is `k_K nu dt`. The law has no
fixed deterministic-time jumps. It is a genuine full stable law with
the structural bounds (O7), not a fixed censored approximation.

For clarity, localization in (O8) need not be justified by convergence
of first-exit times. At this fixed stage, `D_flow K<=A+C_F` by (O1)
and the bound on the original full operator. Also the velocity C1,1
and boundedness of K bound `L_(k_K,>r)K` uniformly in r and phase.
Thus there is a finite stage-dependent GLOBAL upper bound `C_stage`
for the left side of (O30), without a retained cost.

Choose a smooth compact cutoff `chi`, equal to one on the entire
desired sending region U. Multiply (O30) by chi and the crude
global inequality by `1-chi`. This is a convex combination of scalar
inequalities; no derivative of chi is being applied to K. It gives
a bounded continuous source

    S=chi[A+P_bound+C_eta]+(1-chi)C_stage

and nonnegative costs `chi ell_rho` and
`chi(lambda_*/4)A_K^(>r)`, with the error `C_F r^gamma`.
Take chi supported in a slightly larger fixed region, so the compact
bound (O24) can be used in S. Its source expression is continuous in K.

Apply the finite-jump chain rule, including its conditional version
between deterministic times. The bounded K and S terms pass along a
Skorokhod subsequence. Fatou passes the lower semicontinuous cost
`chi ell_rho`; first keep a fixed positive mark cutoff in the continuous
curvature cost. Then let the cutoffs decrease, using (O29) and monotone
convergence. Continuous cylinder multipliers in the past pass in the
same way because there are no fixed-time jumps. Monotone class and
right-continuity give the supermartingale

    K(t,Z_t)+integral_0^t chi[ell+(lambda_*/4)A_K]ds
                              -integral_0^t S(s,Z_s)ds. (O31)

It is of class D on the fixed horizon: K and S are bounded, and the
nonnegative increasing cost has integrable terminal value. Optional
stopping at every bounded honest tau whose sending states lie in U
therefore gives (O8). The post-jump value is the actual global K.
There is no discarded jump overshoot or reassignment of its tail.

A Borel minimum-cost active array realizes ell. Its existence follows
from the locally compact closed active graph and continuous array cost;
nested countable compact-ball selections give a measurable minimizing
choice. It can be evaluated predictably at the sending center. Thus
(O8) pays the original R and all one-atom gaps at actual genuine atoms
of that ONE selected array on the constructed law.

## O9. Actual marked receiver records and what is not yet a label law

At a center jump u, choose an auxiliary atom index with conditional
probabilities

    pi_i(t,z,u)=theta_i^sigma k(t,a_i,u/theta_i)
                                         /k_hat(t,z,u;a), (O32)

for positive weights. Lift the jump to the original mark
`w=u/theta_i` at that atom. This is an actual predictable marking of
the continuous-row center law; it does not claim its row equals k_hat.
Since `k_K<=q_+ := Lambda_*+lambda_*/2` and `k_hat>=lambda_*`,

    E sum_(s<=tau) G_(I_s)(s,Z_(s-),w_s;a_s)
       <=[q_+ Lambda/(lambda_* lambda)]
                    E integral_0^tau ell(s,Z_s)ds.     (O33)

This follows from positive jump compensation, (O32), the stable
change of variables, and the `lambda sum integral G_i nu` part of
the same contact cost. It is not an independent reserve.

The post-jump candidate array retains all other atoms and moves only
the selected atom. Its genuine original field values obey

    sum_l theta_l F(a_l^post)
       +[sum_l theta_l q(a_l^post)-q(Z_post)]
                          =K(Z_post)+G_selected.       (O34)

The bracket is nonnegative by convexity. Thus weighted original
receiver height is controlled by the actual center height and paid
gap. A tiny-weight atom is NOT individually bounded by (O34).

For a bounded label `ell_0 in [0,1]`, define the selected center mean
`b=sum theta_i ell_0(a_i)`. At the marked jump its candidate mean
changes by

    d_i=theta_i[ell_0(a_i+(0,w))-ell_0(a_i)].            (O35)

If the ORIGINAL contact estimate is

    integral (|Delta_w ell_0|+|Delta_w ell_0|^2)k_i nu
                              <=epsilon_label R(t,a_i), (O36)

then compensation gives on this ACTUAL center law

    E sum_(s<=tau) (|d_(I_s)|+|d_(I_s)|^2)
      <=[q_+/lambda_*] epsilon_label
                    E integral_0^tau ell(s,Z_s)ds.     (O37)

For the squared term use `theta_i^2<=theta_i`. PSG's plateau
estimate has `epsilon_label=C alpha` when R is chosen as a structural
continuous lower representative of the same union birth, for example
the unweighted full square increment integral times lambda.

The actual selected post-jump mean is generally different. Its exact
decomposition is

    b(Z_post)-b(Z_pre)=d_selected+S_selected,
    S_selected=b(Z_post)-sum_l theta_l ell_0(a_l^post). (O38)

The switch term changes the optimal representation. It is not an
original label increment. Neither (O37) nor plateau derivative
vanishing estimates it. A separate successor note tests this term
with a concrete smooth flat-face example. Temporal reselection along
free flight is also not assigned a derivative here.

## O10. Native application gate and supported gain

OAC supplies an actual uniformly stable center law, full receiving
gap compensation, and source-paid literal label work for a global
bounded nonnegative original source field. The finite-state law and
contact calculation are valid for ALL orders `0<sigma<2`; this relies
on the combined linear-tail cancellation, not on a nonexistent
finite full operator of q at low order.

To apply it quantitatively to a native expanding-box union field,
one must still supply a global nonnegative source field agreeing on
the entire active compact, preserve its original full receiving
fibers, and pay its actual exterior source/tail errors. The large
native box alone is not that globalization. A source barrier may be
added only with its own stated source cost and contact localization.
No uniform native contact compact is inferred merely from the fixed-
stage bound M used in O2.

Even after that gate is supplied, (O38) is a distinct unresolved
selection term. The source-paid original candidate label variation
does not yet prove that the selected barycentric mean has small
variation or that two native colours communicate.
