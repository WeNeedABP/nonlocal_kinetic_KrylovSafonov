# A spatial dimension floor from the actual-law blurred occupation bound

Date: 2026-10-30. Author: /root/scalar_defect.
Status: complete deduction; independent audit requested.
The dimension consequence was suggested by /root after reviewing NGB.
The dyadic conditional-measure proof and exact scope are reconstructed here.

Input: scalar_noisy_position_arbitrary_hyperplane_bound.md (NGB),
4c9f15064d9f5327c4c54b5ef6d42d48163d9508; independent audit
current_audit_noisy_position_hyperplane_bound.md,
ad783134549d53c8547075a473b10928f28cbc21.

This is a lower bound on the dimension of spatial carriers. It does not
give a spatial density, overlap of two populations, regularity of their
conditional velocity graph, or the unresolved Holder estimate.

## NBD1. Statement and comparison with inherited concentration results

Let (X,V) be any existing actual conservative kinetic law in dimension d
with X'=V, cadlag V, no continuous velocity martingale, zero symmetric-
truncation drift, and predictable increment-even stable jump density
between lambda |w|^(-d-sigma) and Lambda |w|^(-d-sigma). Arbitrary initial
laws and dependence on retained past information are allowed. Fixed
additional receiving resets of predictable total rate at most Q<infinity,
with arbitrary marks and no moments, are also allowed. There is no other
continuous velocity drift.

Suppose 1<sigma<2 and put

    D=d(sigma-1)/(sigma+1)>0.                         (NBD1.1)

For almost every deterministic t>0, the spatial law nu_t=Law(X_t)
annihilates every Borel set of Hausdorff dimension strictly less than D.
The full-measure set of times can be chosen before selecting the spatial
set. In particular, if E is a Borel spacetime set whose spatial sections
E_t have dimension less than D for almost every t, then

    E integral_0^T 1_E(t,X_t)dt=0                    (NBD1.2)

on every finite time interval. The same applies to every dominated
initial-tag sublaw. No uniform normal/center selection premise is used.

The spacetime occupation itself annihilates every Borel set of Hausdorff
dimension strictly less than 1+D, for the ordinary Euclidean metric on
time and space. These conclusions remain local after restriction to
any finite observation strip away from the initial time.

The exponent D is independent of ellipticity contrast, although the
positive L^q exponent and quantitative constants used to prove it depend
on the structural parameters. There is no uniform bound at the endpoint
Hausdorff dimension D or 1+D.

Inheritance check: ATF, almost_every_time_spatial_frostman_20261027a.md,
83261773228dd5619a720576bc5ec6c7261f8c29, already proves an almost-every-time
spatial Frostman exponent theta>0 from the moving-slab estimate. Its
independent audit is 44c38e51b98fec0cd39f48a5bdab3a47db40326c. PTC5,
research/2026-10-28-continuation/source_power_terminal_projection_concentration.md,
b2e48bd3e2adf15c23fc469d1f9b6860b004ccca, further gives power concentration
for every fixed terminal linear phase projection through its exact focal
coordinate and deterministic clock. Both sources were read in full.

NBD is a different dimension floor, useful when D exceeds the inherited
small structural concentration exponent. It does not relabel those
earlier positive-dimension results as new. BWT's time-erased spatial
absolute continuity is also different from a statement about almost
every separate deterministic-time law.

## NBD2. The exact dyadic L^q mass bound

First stop before a fixed velocity bound B, as in NGB4--5, and let

    nu_t(A)=P(t<tau, X_t in A),
    mu(dt,dx)=dt nu_t(dx),
    f_r(t,x)=(Gaussian_(r^2)*nu_t)(x).

Retain the COMPLETE stopped current, including its true endpoint, to
obtain its PWI divergence budget. Fix a strip J=[t_0,T], t_0>0. NGB5.5
gives at least one q>1 and a finite constant C_q such that

    integral_J integral f_r(t,x)^q dx dt
                     <=C_q r^(-a(q-1)),
    a=2d/(1+sigma),                                 (NBD2.1)

for all sufficiently small r. The constant may depend on B and the
fixed stopped-current budget. Notice that D=d-a.

For dyadic r_n=2^(-n), partition R^d into half-open cubes Q of side r_n.
For x,y in the same cube the Gaussian kernel is at least c_d r_n^(-d).
Consequently

    integral_Q f_(r_n)(t,x)^q dx
                 >=c_d r_n^(-d(q-1)) nu_t(Q)^q.

Sum over the disjoint cubes and integrate in time. Equation (NBD2.1)
then gives

    integral_J sum_Q nu_t(Q)^q dt
                 <=C_q r_n^(D(q-1)).                (NBD2.2)

Let Q^* be the concentric cube with three times the side length. It
is the union of at most 3^d neighboring grid cubes. Convexity and their
bounded overlap imply the same bound with nu_t(Q^*)^q in place of
nu_t(Q)^q, up to a dimensional constant. No fixed-time L^q bound has
been inferred from its time integral.

## NBD3. Conditional local dimension by a summable mass estimate

Fix 0<s<D. Define the measurable set

    E_n={ (t,x) in J x R^d:
                         nu_t(B(x,r_n))>r_n^s }.

For x in Q, B(x,r_n) lies in Q^*. Hence

    nu_t(E_n(t) intersect Q)
      <=nu_t(Q) 1_(nu_t(Q^*)>r_n^s)
      <=r_n^(-s(q-1)) nu_t(Q^*)^q.

Summing and using (NBD2.2) proves

    mu(E_n)<=C_q r_n^((D-s)(q-1)).                  (NBD3.1)

The right side is summable in n. Borel--Cantelli for the finite measure
mu therefore shows that for mu-almost every (t,x),

    nu_t(B(x,r_n))<=r_n^s

at every sufficiently large n. Monotonicity interpolates the dyadic
bound to all sufficiently small radii, with one fixed factor 2^s.
Intersect over a countable sequence s increasing to D. Fubini gives
one full-measure set of times on which all these local bounds hold for
nu_t-almost every x.

For completeness, a local bound at almost every point is enough for
the Hausdorff conclusion. Partition the good points into countably
many measurable sets F_m on which

    nu_t(B(x,r))<=m r^s,       0<r<1/m,              (NBD3.2)

holds uniformly. The restriction nu_t|F_m then obeys a Frostman upper
bound on arbitrary small balls: if such a ball meets F_m, center a
ball of twice its radius at a point of that intersection. A countable
ball cover of any set with zero H^s measure gives zero restricted mass.
As the F_m exhaust a full-nu_t-measure set, nu_t annihilates every
H^s-null set. Taking s up to D proves the spatial statement, including
its simultaneous quantifier over Borel sets at almost every time.

The proof also gives the quantitative tail

    mu(union_(n>=N) E_n)
         <=C_q 2^(-N(D-s)(q-1)).                    (NBD3.3)

It does not give a single uniform Frostman constant for every point
of every time slice. The countable local decomposition is essential.

## NBD4. The additional time dimension

Choose the sets F_m in spacetime using the measurable conditions
(NBD3.2), checked first at rational radii and extended by monotonicity,
with the same constant and radius threshold at each of their
points. They exhaust mu-almost all of J x R^d. For a Euclidean spacetime
ball of radius r<1/(4m), its time projection has length at most 2r.
At each such time its spatial projection is contained in a ball of
radius r. If this ball intersects F_m(t), choose any point in the
intersection and use (NBD3.2) at radius 2r. This point need not be
selected measurably: only the resulting scalar upper bound is used.
Thus

    (mu|F_m)(spacetime ball of radius r)
                        <=2^(s+1)m r^(s+1).        (NBD4.1)

Each restricted measure annihilates H^(s+1)-null sets by the same
covering argument. Exhaustion and s increasing to D give the claimed
spacetime dimension floor 1+D. No interchange of a supremum in time
with the NGB integral estimate is involved.

## NBD5. Removing the bounded-velocity stop and remaining scope

For an arbitrary conservative cadlag law on [0,T], let tau_m be its
first velocity exit from the radius-m ball, capped at T. Every path is
bounded on this finite time interval, so for t<T the indicators
1_(t<tau_m) increase to one almost surely. Each stopped occupation has
the complete PWI current with finite divergence; bounded smooth weighted
velocity tests and the fixed stable upper/reset-rate bounds pay that
budget, including the actual endpoint overshoot.

Apply NBD2--4 separately for each m and each strip [1/k,T]. Constants
may depend on m,k; the dimension exponent D does not. Countable intersection
of the full-measure time sets and monotone convergence remove the stop
and the initial-time exclusion. This proves NBD1 for the full law.

When sigma<=1, D=d-2d/(1+sigma) is nonpositive, so this deduction adds
no positive spatial dimension floor. The inherited positive PTC/ATF
concentration results still apply in their stated scopes. At every
order, NGB retains its quantitative blurred normal/covariance estimates.

Even for sigma>1, D<d. Two spatial populations can both be carried by
disjoint sets of dimensions at least D, and a measurable conditional
velocity graph can remain rough on a carrier of this size. The explicit
Gaussian-scale loss in NGB has not been removed. No spatial density,
conserved-label contradiction, or unrestricted Holder theorem follows
from the dimension floor alone.
