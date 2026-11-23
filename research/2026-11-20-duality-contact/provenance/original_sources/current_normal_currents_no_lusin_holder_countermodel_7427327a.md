# Divergence-free weighted kinetic currents need not have any Lusin Holder velocity graph

Date: 2026-10-30. Author: /root/sharp_current.
Status: explicit geometric countermodel. Independent audit requested.
This is a FREE kinetic law with zero jump kernel, not an actual law in
the target class. Its role is to test precisely the proposed passage
from weighted normal currents to a critical Holder cover of their
monokinetic graph.

## NHC1. Statement and exact scope

Fix any 0<theta<1/2. There is a compactly supported probability law of
(A,V) in [0,1]^2 such that, for the free kinetic paths

    X_t=A+tV,                 V_t=V,                1<t<2,

the following all hold.

1. The laws of V and X_t are nonatomic and obey a uniform positive-power
   concentration estimate C r^theta, for every t in [1,2].
2. The spatial occupation mu(dt,dx)=dt law(X_t)(dx) is purely singular
   relative to dt dx, and its full phase occupation is monokinetic:
   mu(dt,dx) delta_(b(t,x))(dv), for a bounded Borel b.
3. For EVERY bounded Borel velocity test f, the current

       T_f=f(b)(1,b)mu

   has zero distributional divergence on (1,2) x R. In particular these
   are finite normal currents, with the strongest possible domination
   of their divergences by mu: the divergence is zero.
4. For almost every t, every gamma>0, every finite L, and every Borel
   spatial set E of positive law(X_t)-measure, b(t,.) restricted to E is
   NOT gamma-Holder with constant L. Thus no countable Holder cover of
   positive mu-mass exists, at any positive spatial exponent.
5. Every finite-valued Borel function of the initial phase (A,V) is
   readable from (t,X_t) for dt-almost every time, almost surely. The velocities are bounded
   continuous martingales and X is continuously differentiable.

Item 4 in particular blocks the purely geometric inference needed to
apply the critical graph theorem CEG to an arbitrary monokinetic normal
current. The example does NOT satisfy positive stable ellipticity,
conditional restart concentration, the original ancient sharp field,
or a positive full-velocity receiving source. No counterexample to the
authoritative Holder target or to those stronger actual-law interfaces
is claimed.

## NHC2. A Cantor law with very dense finite grids at successive scales

Put R_0=1. Recursively choose integers M_n>=32 so large that

    M_n >= max(32, 2^n, R_(n-1)^(-n^2)),
    R_n = R_(n-1) M_n^(-1/theta).                  (NHC2.1)

Within each level-(n-1) interval of length R_(n-1), place M_n closed
child intervals of length R_n, whose left endpoints form an equally
spaced grid. Its spacing is

    Delta_n=(R_(n-1)-R_n)/(M_n-1).                 (NHC2.2)

The first and last children share the parent's endpoints. Their
interiors are disjoint and they are separated by large gaps. In
particular R_n<=Delta_n/16 after decreasing an inessential universal
constant, which already follows from M_n>=32 and theta<1/2.

Let C be the nested compact intersection, and let nu be the probability
giving equal weight 1/M_n to each child at stage n, independently of
earlier digits. Write

    P_n=product_(j<=n) M_j.

Every level-n interval has mass P_n^(-1), and exactly

    R_n=P_n^(-1/theta),    P_n^(-1)=R_n^theta.     (NHC2.3)

Let lambda=nu tensor nu on K=C x C. A level-n square has side R_n
and lambda-mass P_n^(-2). The nested square partitions generate the
Borel sigma field modulo lambda, since their diameters tend to zero.

The two different scale facts needed below are

    H^1(K)=0,                                      (NHC2.4)
    Delta_n^gamma/R_(n-1) -> 0 for EVERY gamma>0.   (NHC2.5)

For (NHC2.4), cover K by its P_n^2 level-n squares. The sum of their
diameters is at most

    sqrt(2) P_n^2 R_n
      =sqrt(2) P_n^(2-1/theta) -> 0,

because theta<1/2. For (NHC2.5), Delta_n<=2R_(n-1)/M_n and (NHC2.1)
give, for n>=2,

    Delta_n^gamma/R_(n-1)
      <=2^gamma R_(n-1)^(gamma-1+n^2 gamma) -> 0.

Here R_(n-1)->0 and the exponent is eventually at least one. The
extremely dense grids, followed by extremely small child intervals,
are essential: an ordinary homogeneous Cantor set need not have this
property.

## NHC3. Uniform concentration and singular spatial slices

The coordinate law nu is theta-Frostman:

    nu([y-r,y+r]) <= C_theta r^theta.               (NHC3.1)

For 0<r<1 choose n with R_n<=r<R_(n-1). Such an interval meets at most
two level-(n-1) parents, because their mutual gaps are larger than their
lengths. Within one parent it meets at most C(1+r/Delta_n) children.
Thus its mass is bounded by

    C [R_(n-1)^theta/M_n
       +R_(n-1)^theta r/R_(n-1)]
      <= C [R_n^theta+r^theta]
      <= C' r^theta.                               (NHC3.2)

The first inequality uses Delta_n comparable to R_(n-1)/M_n. For the
second, r<=R_(n-1) and theta<1 imply
R_(n-1)^(theta-1)r<=r^theta. The cases r>=1 and n=1 are immediate.

Take A,V independent with law nu. Then V obeys (NHC3.1), and, by
conditioning on V,

    P(|A+tV-y|<=r)<=C_theta r^theta                (NHC3.3)

uniformly in t, including all t in [1,2]. No terminal atom is present.

For every t, the map P_t(a,v)=a+tv is Lipschitz and H^1(K)=0, so
P_t(K) has Lebesgue measure zero. Therefore every spatial marginal is
singular. The set

    S={(t,P_t z): 1<=t<=2, z in K}

is compact; its time slices have zero length. Fubini shows that S has
two-dimensional Lebesgue measure zero, while it carries the full spatial
occupation. This proves pure singularity relative to dt dx.

## NHC4. Almost-everywhere monokineticity: an elementary radial proof

For a fixed z in K and m>=1, consider the other points z' in K with
|z'-z|>=1/m. Radial projection

    z' -> (z'-z)/|z'-z|

is Lipschitz on this set, so its image has H^1 measure zero by
(NHC2.4). On t in [1,2], the direction of ker P_t is a smooth
bi-Lipschitz parametrization of a circular arc. Hence

    |{t in [1,2]: there exists z' in K, z'!=z,
                      with P_t z'=P_t z}|=0.        (NHC4.1)

Take the countable union over m. The collision set in (t,z) is Borel:
for each m it is the projection, onto (t,z), of the compact set where
z,z' lie in K, |z-z'|>=1/m, and P_t z=P_t z'. Fubini now gives a
Borel full dt lambda-measure set on which (t,z)->(t,P_t z) is injective.

The inverse on its image is Borel by the injective Borel mapping theorem.
Its velocity coordinate defines b(t,x), extended arbitrarily by zero
off that image. Thus

    V=b(t,A+tV) for dt lambda-almost every (t,A,V).  (NHC4.2)

Equivalently, for almost every fixed t, P_t has a unique inverse on a
full lambda-measure subset of K, and the full conditional velocity law
of the occupation is delta_b. The same inverse recovers every Borel
initial label, proving item 5.

For primary-source context, the general almost-sure injective projection
result is Theorem 1.3 of Baranski, Gutman and Spiewak,
*Regularity of almost-surely injective projections in Euclidean spaces*,
arXiv:2301.11918v2, <https://arxiv.org/pdf/2301.11918>. Their Theorem 1.7
requires additional upper-box or Assouad dimension control for a
positive Holder exponent. The elementary radial proof above verifies
the exact injectivity fact used here without importing that theorem.
The paper's atomic sharpness examples alone would not rule out a
countable positive-measure Holder decomposition; the grid argument
below addresses that stronger issue directly.

## NHC5. No Holder restriction on any positive-mass subset

Fix t in [1,2], gamma>0, L<infinity, and a Borel set E subset K with
lambda(E)>0. We show that

    |v-v'| <= L |P_t(a,v)-P_t(a',v')|^gamma
                  for all (a,v),(a',v') in E        (NHC5.1)

is impossible. This assertion does not require P_t to be injective.

By martingale convergence for the square cylinder partitions, there
is a point of E whose level-(n-1) parent square Q_(n-1) satisfies

    lambda(E cap Q_(n-1))/lambda(Q_(n-1)) -> 1.      (NHC5.2)

The M_n^2 child squares of that parent have equal mass. For all large
n, at least (1-epsilon)M_n^2 children meet E, where one may fix
epsilon=1/100. Call those children occupied. Index their grid positions
by (i,j) in {0,...,M_n-1}^2, with j the velocity coordinate.

Choose

    k_v=floor(M_n/8),    k_a=nearest integer to -t k_v.

Then k_v>=M_n/16, |k_a|<=M_n/3, and

    |k_a+t k_v|<=1/2.                              (NHC5.3)

There are at least (M_n-|k_a|)(M_n-k_v)>=M_n^2/2 grid indices
(i,j) for which both (i,j) and (i+k_a,j+k_v) are valid. At most
2epsilon M_n^2 of these pairs can have an unoccupied endpoint.
Consequently at least one such pair has both endpoints occupied.

Choose one point of E from each of those child squares. Their tail
coordinates lie in intervals of length R_n, so

    |v-v'| >= k_v Delta_n-R_n >= c R_(n-1),
    |P_t(a,v)-P_t(a',v')|
       <=Delta_n/2+(1+t)R_n <=Delta_n              (NHC5.4)

with a fixed c>0, for all sufficiently large n. These estimates use
Delta_n comparable to R_(n-1)/M_n and R_n/Delta_n->0.

If (NHC5.1) held, (NHC5.4) would imply

    c R_(n-1) <= L Delta_n^gamma,

contradicting (NHC2.5). This proves the assertion for EVERY t in [1,2]
and EVERY positive lambda-measure E.

At a time for which (NHC4.2) holds, lift a positive spatial-marginal
set on which b is Holder to its full-measure inverse in K. That lift
would contradict the just-proved assertion. Thus every Holder
restriction of b has zero spatial marginal measure. A countable
union still has zero measure, even if the exponent and constant
vary from piece to piece. In particular the critical exponent
1/(1+sigma), for any 0<sigma<2, has no positive-mass piece.

## NHC6. All weighted kinetic currents are exactly normal

Let f be any bounded Borel function on [0,1] and let phi be smooth
with compact support in (1,2) x R. Along every free path,

    d/dt phi(t,A+tV)=phi_t(t,A+tV)+V phi_x(t,A+tV).

Because f(V) is constant along that path and all variables are bounded,
Fubini and the compact temporal support give

    integral f(b)[phi_t+b phi_x] dmu
      = E f(V) integral_1^2 d/dt phi(t,A+tV)dt=0.  (NHC6.1)

This is precisely div T_f=0. Also

    |T_f|((1,2)xR)<=sqrt(2)||f||_infinity.

The conclusion holds for smooth compact velocity tests, affine and
quadratic tests on the bounded velocity support, all entropy tests,
and every bounded Borel f. There is therefore no shortage of weighted
normal-current identities or failure of divergence domination.

If a nonzero divergence absolutely continuous with respect to the base
is desired, replace mu by e^(ct)mu. Then

    div[f(b)(1,b)e^(ct)mu]=c f(b)e^(ct)mu,

and every geometric failure above remains. This optional reweighting
does not pretend to realize the stable generator or receiving source.

## NHC7. What this rules out, and what remains available

The example rules out a statement deriving a positive critical-Holder
piece from only bounded monokinetic velocities, singular spatial base,
positive-power terminal concentration, and finite normal currents for
all velocity tests with divergence dominated by the base measure.
The obstruction already survives the stronger condition div T_f=0.

The actual class has further information: full stable jump production,
its zero symmetric-truncation drift, conditional restart estimates,
and in the fresh-cohort system a positive receiving source. Those
properties are absent here. In particular the constant free velocity
violates any conditional restart PTC estimate on every positive future
interval. A successful application of CEG to PSH must use one of those
additional properties to obtain a Holder graph piece; it cannot come
from the weighted normal-current structure alone.
