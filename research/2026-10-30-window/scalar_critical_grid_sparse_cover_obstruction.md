# A critical-dimensional free law with no sparse Holder graph piece

Date: 2026-10-30. Author: /root/scalar_defect.
Status: new auxiliary countermodel; complete written candidate,
independent audit requested. It has ZERO jump kernel and is not an
actual law in the target class.

Root suggested testing the critical-dimensional product construction
after SGS showed that the subcritical NHC example has excellent sparse
scales. The two-consecutive-grid argument below was derived here. It
uses a different construction from frozen NHC/NGO/NDO and does not
change those statements.

## CGS1. Exact conclusion and scope

There is a compactly supported free kinetic law

    X_t=A+tV,                 V_t=V,          1<=t<=6/5,

with bounded continuous martingale velocity, such that:

1. Its velocity and every spatial marginal are nonatomic and satisfy a
   uniform concentration bound C r^(1/2).
2. Its spacetime spatial occupation is purely singular relative to
   dt dx, and its phase occupation is monokinetic, V=b(t,X_t).
3. For every bounded Borel f, the weighted current
   f(b)(1,b)mu has zero divergence in the open time strip.
4. For almost every t, on EVERY positive spatial-marginal-measure
   restriction E of this graph and for EVERY gamma>0,

       Omega_E(r)/r^gamma -> infinity as r decreases to zero. (CGS1.1)

   Here Omega_E is the restricted velocity oscillation at spatial
   distance at most r. In particular, no positive piece satisfies
   SPG's sparse critical condition for any sigma>0.
5. No positive graph piece admits a modulus omega with
   integral_0 dr/omega(r)^p=infinity for ANY finite p>0. Concavity is
   not needed for this failure.

The construction has no positive stable production, no conditional
restart noise, and no positive diffuse receiving source. It rules out
a deduction of SPG/OGE graph covers from the listed normal-current,
concentration and martingale facts alone. It does not contradict the
actual-law graph exclusions or the authoritative Holder target.

## CGS2. The critical product Cantor law

Put R_0=1. Recursively choose integers

    M_n>=max(128,2^n,R_(n-1)^(-n^2)),
    R_n=R_(n-1)M_n^(-2),
    P_n=product_(j<=n) M_j.

Inside each level-(n-1) interval of length R_(n-1), put M_n equally
spaced children of length R_n, with the first and last sharing the
parent endpoints. Their left-endpoint spacing is exactly

    Delta_n=(R_(n-1)-R_n)/(M_n-1)
           =(M_n+1)R_n.                              (CGS2.1)

Let C be the nested compact intersection and nu the probability giving
each child equal weight. Then

    R_n=P_n^(-2),
    nu(each level-n interval)=P_n^(-1)=R_n^(1/2).

Set K=C x C and lambda=nu tensor nu; take (A,V) with law lambda.
The square cylinder partitions generate its Borel sigma field.

The same direct interval count as NHC3, now at the endpoint theta=1/2,
gives

    nu([y-r,y+r])<=C r^(1/2).                        (CGS2.2)

Indeed, for R_n<=r<R_(n-1), an interval meets at most two parents and
at most C(1+r/Delta_n) children in each. The mass is at most

    C[R_(n-1)^(1/2)/M_n+R_(n-1)^(-1/2)r]
       <=C'[R_n^(1/2)+r^(1/2)]<=C''r^(1/2).

Consequently lambda(B(z,r))<=C r. Also the P_n^2 level-n squares
cover K with total diameter at most sqrt(2)P_n^2R_n=sqrt(2).
Thus

    0<H^1(K)<infinity.                              (CGS2.3)

Both coordinate projections C have length zero because their level-n
covers have total length P_n R_n=P_n^(-1) tending to zero.

## CGS3. Singular projections and monokineticity

The geometric external input is the Besicovitch projection theorem:
a planar purely 1-unrectifiable compact set of finite H^1 measure has
zero-length projection in almost every direction. The exact statement
was checked in the primary paper T. Tao, *A quantitative version of
the Besicovitch projection theorem via multiscale analysis*,
arXiv:0706.2646v2, Theorem 1.6 on printed page 2; Proposition 1.16 on
printed page 6 supplies the two-null-projection criterion. Primary URL:
https://arxiv.org/pdf/0706.2646 . The paper uses spherical measure,
explicitly comparable to H^1 on printed page 1.

Here pure unrectifiability can also be checked directly. For a Lipschitz
parametrized curve z=(z_1,z_2), the one-dimensional area formula implies
z_j'=0 almost everywhere on z_j^(-1)(C), since C has length zero.
Hence |z'|=0 almost everywhere on z^(-1)(K); another application of
the area formula gives H^1(K intersect image(z))=0. Countable covers
by Lipschitz curves prove the required pure unrectifiability.

The map P_t(a,v)=a+tv is a nonzero scalar multiple of an orthogonal
projection. The corresponding angle depends smoothly and nondegenerately
on t in [1,6/5]. The theorem therefore gives

    |P_t(K)|=0 for almost every t in [1,6/5].         (CGS3.1)

The compact set {(t,P_tz):t in [1,6/5], z in K} has null spacetime
Lebesgue measure by Fubini and carries the full spatial occupation.
The occupation is thus purely singular. Conditioning on V in (CGS2.2)
gives the stated uniform spatial concentration and nonatomicity.

Apply the already checked PSH theorem to this free law. Its upper jump
bound is satisfied by the zero kernel, and its bounded-test martingale
identities are immediate. In dimension one, PSH says that on the
singular projected occupation the conditional velocity is Dirac.
Therefore there is a Borel b with V=b(t,A+tV) for dt lambda-almost
every point. This use of PSH avoids asserting the H^1-null radial
projection argument from NHC: here H^1(K) is positive.

For any bounded Borel f and smooth compactly supported phi,

    int f(v)(partial_t+v partial_x)phi(t,a+tv)dt=0

on each complete free path. Integrating lambda proves the zero
divergence of every weighted current. The initial phase is recovered
from (t,x) wherever b is defined by (a,v)=(x-tb(t,x),b(t,x)); hence
every finite-valued Borel function of the initial phase (A,V) is
readable there as well. An independent extra initial coin is not
included in that assertion.

## CGS4. Overlapping child intervals with a nontrivial velocity gap

Fix a slope t in [1,6/5] with the following full-measure property: for
every epsilon in the countable set {1,1/2,1/3,...}, there is c_(t,epsilon)>0
such that

    dist(qt,Z)>=c_(t,epsilon) q^(-1-epsilon),  q>=1. (CGS4.1)

This is the elementary Borel--Cantelli argument of NDO2. For a fixed
q, the exceptional slopes have measure at most C q^(-1-epsilon);
finitely many q are absorbed into the constant after excluding rationals.

At a level with M=M_n, use Dirichlet pigeonholes at N=floor(3M/5).
There are 1<=q<=N and an integer p with

    |qt-p|<=1/N,
    q>=c'_(t,epsilon) M^(1/(1+epsilon)).            (CGS4.2)

Use the child-index shift (k_a,k_v)=(-p,q), without multiplying it.
For all sufficiently large M,

    q<=0.6M,       |p|<=0.73M.

Thus at least 0.1M^2 index pairs remain valid in the square grid. Their
velocity-center separation is q Delta_n. Their projected-center
separation is at most

    Delta_n/N=((M+1)/N)R_n<=1.8R_n.                (CGS4.3)

Each complete child square has projected convex interval of length
(1+t)R_n>=2R_n. The two convex intervals consequently overlap by at
least 0.2R_n. They have a common subinterval J of length c_0 R_n
whose distance from either endpoint of either projected interval is
at least c_0 R_n, for a fixed small c_0>0.

For any points from these two child squares, their velocities differ
by at least q Delta_n-R_n. With kappa=epsilon/(1+epsilon), this is
at least

    c''_(t,epsilon) R_(n-1) M_n^(-kappa).          (CGS4.4)

This gap tends to zero, but much more slowly than Delta_n^gamma when
gamma>kappa and M_n has the prescribed supergrowth.

## CGS5. A coarse next-grid matching lemma

The following elementary observation does not require Diophantine
control at the next level. In a square of side L, place the M'^2
next-child left endpoints on the usual product grid of spacing Delta',
where (M'-1)Delta'=L-R' and R'=L/(M')^2. For t in [1,6/5], consider
the scalar projections of those grid points.

In any interval B of length 10Delta' which remains at a fixed positive
fraction of L from both ends of the full projected interval, there
are at least c_1 M' projected grid points, with c_1 depending only on
that fraction. To see this, take velocity indices j for which the
whole shifted interval B-tjDelta' lies in [0,L-R']. The admissible
velocity coordinates form an interval of length at least cL, so there
are at least cM' such j for large M'. For each one, the shifted
interval of length 10Delta' contains at least nine spatial indices.

Now take two level-n children furnished by CGS4. Their common interior
interval J contains at least c_2 M' disjoint bins of length 10Delta',
where M'=M_(n+1), Delta'=Delta_(n+1). Every bin contains at least
c_1 M' grid points from EACH child. The constants are structural and
do not depend on n, t or the selected child pair.
Bins may be taken half-open, so their endpoint conventions count each
grid center at most once.

Choose a fixed delta_0>0 with 2delta_0<c_1 c_2/2. If in each child
more than a fraction 1-delta_0 of its next-level grandchildren meet
a given set F, some common bin must contain an occupied grandchild
from BOTH children. Otherwise, in each bin one child has all its
at least c_1 M' grandchildren unoccupied. Summing the disjoint bins
would require at least c_1 c_2(M')^2 missing grandchildren, exceeding
the total at most 2delta_0(M')^2.

Choose one point of F in each of these two occupied grandchildren.
Their projected distance is at most

    10Delta'+2(1+t)R'<=20Delta'.                   (CGS5.1)

Their velocity gap still has the lower bound (CGS4.4), because they
belong to the original two level-n children.

## CGS6. Every positive piece is rough at every sufficiently small scale

Let F subset K be Borel with lambda(F)>0. Martingale convergence of
the square-cylinder conditional expectations gives a nested sequence
of parent squares Q_(n-1), around a point of F, with

    lambda(F intersect Q_(n-1))/lambda(Q_(n-1))->1. (CGS6.1)

Call a level-n child good if its relative F-mass exceeds 1-delta_0.
The fraction of bad children in Q_(n-1) tends to zero, by (CGS6.1).
For all large n, fewer than 0.04M_n^2 are bad. The index shift in
CGS4 has at least 0.1M_n^2 valid pairs; deleting pairs with a bad
endpoint removes fewer than 0.08M_n^2. A pair of good children remains.

In either good child, at most delta_0 M_(n+1)^2 grandchildren can fail
to meet F, since all grandchildren have equal measure. CGS5 therefore
supplies F-points with projected distance at most

    r_n:=20Delta_(n+1)

and velocity difference at least

    A_n:=c_(t,epsilon) R_(n-1)M_n^(-kappa).         (CGS6.2)

These r_n strictly decrease to zero. Define the oscillation directly
on phase points, without first assuming injectivity:

    Omega_F(r)=sup{|v-v'|: z,z' in F,
                              |P_tz-P_tz'|<=r}.

For every r in [r_n,r_(n-1)], monotonicity gives Omega_F(r)>=A_n.
Also r_(n-1)=20Delta_n<=40R_(n-1)/M_n. Consequently

    Omega_F(r)/r^gamma
      >=c_(t,epsilon,gamma)
           R_(n-1)^(1-gamma)M_n^(gamma-kappa).     (CGS6.3)

Given any gamma>0, choose epsilon from (CGS4.1) so that kappa<gamma.
The lower bound M_n>=R_(n-1)^(-n^2) makes the right side at least

    c R_(n-1)^(1-gamma-n^2(gamma-kappa)),

which tends to infinity. The successive intervals cover every small
positive radius. Thus Omega_F(r)/r^gamma tends to infinity, not merely
along a bad subsequence.

At almost every t, lift any positive spatial graph piece to the full
lambda-measure graph set supplied by CGS3. Its lift is such an F, and
its inverse velocity oscillation equals the displayed phase oscillation.
This proves (CGS1.1) simultaneously for every positive piece and every
gamma>0 on the deterministic full-measure set of slopes above.

## CGS7. All-order Osgood consequence and the actual-law debt

If a modulus omega controls a positive graph piece, choose any finite
p>0 and gamma=1/(2p). CGS6 implies omega(r)>=r^gamma at every sufficiently
small r. Therefore

    integral_0^(r_0) dr/omega(r)^p
         <= integral_0^(r_0) r^(-1/2)dr <infinity.

This excludes every OGE-admissible modulus for all target orders, as
well as every sparse positive-power condition of SPG. Concavity is
not used. Countable unions of admitted zero-mass pieces remain null.

Unlike SGS, critical child intervals are large enough to overlap in
projection. The next grid supplies a positive-mass matching at the
coarser next spacing Delta_(n+1); no estimate at the much smaller
critical spacing R_(n+1) is required. This is the mechanism that fills
the intermediate-radius gaps left open by the subcritical examples.

The countermodel remains free transport. In particular the actual
stable lower bound and the positive receiving source are absent. The
new exclusion theorems consequently remain valid, but a proof of the
unrestricted target cannot obtain their graph-cover premise solely
from PSH, finite weighted normal currents, the stated concentration
bound and martingale velocities. A new use of stable production or a
genuine postbirth trace is still required.

Frozen internal inputs: NHC 7427327a8e386a33328ecb2d633ce537feba06f2;
PSH cbaf64d3d6e6802eb2ecc393ba7c44533eaeee07; SPG
ddea55e741093ff1d6380a98b889c14df1f03415; OGE
6fa56e417fc3a90e7a047da6b17eb67fa15a3cd1; SGS
85ff326c60e2cf278ab0d9bb72264982e4c979c4.
