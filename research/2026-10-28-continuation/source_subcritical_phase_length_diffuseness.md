# Subcritical actual phase occupation is diffuse with respect to curve length

Date: 2026-10-28. Author: /root/l1_quantile.
Status: complete auxiliary argument; independent audit requested.
This is a phase-space result for 0<sigma<1. It does not establish
supercritical Riesz energy or resolve the spatial-label problem.

## PCD1. Statement and exact inputs

Let (X,V) be a real conservative actual kinetic law on [0,T], with
X'=V, cadlag V, no continuous velocity martingale part, zero symmetric
truncation drift, and predictable increment-even compensator

    lambda |w|^(-1-sigma) <= K_t(w) <= Lambda |w|^(-1-sigma),
    0<sigma<1.

Define its time-erased phase occupation by

    m(E)=E integral_0^T 1_E(X_t,V_t) dt,    E subset R^2.

Then m(E)=0 for every Borel E with sigma-finite H^1 measure.
No density of X_t or of a spacetime occupation is assumed.

The inputs are MFC1--2, source_moving_frame_coarea.md, and MRE1 in
research/2026-10-28-window/counterexample_probe_monotone_relations.md,
checked at main 334618b78943dc99502a3a640645c4ce9b95ac32, Git blob
a1bfbda233c048c15e137918726e92a04200d9c9. MRE gives, at every deterministic
t>0, zero probability on the graph of each globally Lipschitz b:R->R:
the graph satisfies (v-w)(x-y)>=-Lip(b)|x-y|^2. The maximal-countable
extraction follows CDO3, source_curve_diffuse_occupation_entropy.md,
blob e7c52f6aac5ddbe27644f37fec19c3bda1fca263.

## PCD2. Two elementary null-set facts

First, MFC with the fixed frame g=0 gives, almost surely,

    (t |-> X_t)_#dt << dx.                              (PCD2.1)

Indeed V_t!=0 for dt times probability almost every point, and the
one-dimensional area formula applies to the AC path X. Therefore the
phase occupation m gives zero mass to every set whose x-projection is
Lebesgue null. This fact holds for every 0<sigma<2, not just sigma<1.

Second, every deterministic rectifiable finite-length curve Gamma in
the phase plane is contained in the union of countably many globally
Lipschitz graphs v=b_j(x) and a Borel set whose x-projection is null.
To verify this, take a Lipschitz parametrization gamma=(a,b). On the
set where a' exists and is nonzero, partition into countably many pieces
on which a has a Lipschitz inverse (the usual one-dimensional
noncritical decomposition). On each piece b composed with that inverse
is Lipschitz, and extends to the whole line. On the set a'=0 the image
under a is null by the area formula. The parameter-null derivative
exceptional set also has null a-image because a is Lipschitz. The same
reasoning applies to a countable family of parametrizations.

MRE and integration in deterministic time kill each of these graphs;
(PCD2.1) kills the remaining x-null set. Thus

    m(Gamma)=0                                         (PCD2.2)

for every fixed rectifiable finite-length curve. This fixed-curve
conclusion also holds at every 0<sigma<2. It is not a statement that
all finite-H^1 sets are rectifiable.

## PCD3. The actual subcritical paths admit finite-length completions

The compensator upper bound gives

    E sum_(t<=T, |Delta V_t|<=1) |Delta V_t|
      <= T Lambda integral_(|w|<=1) |w|^(-sigma) dw < infinity.

Jumps larger than one are finite in number almost surely, because their
compensator has finite mass. Each realized jump is finite. Absolute
summability and increment symmetry remove the small-jump compensator
drift in the finite-variation representation. Therefore V has finite
total variation almost surely. X is AC with finite total variation on
[0,T], since every cadlag V path is bounded there.

The cadlag phase path t |-> (X_t,V_t) consequently has bounded variation.
Insert the straight segment across each jump and parametrize by total
variation. This gives a compact rectifiable curve Gamma_omega of finite
length containing the full phase-path image. The construction does not
assert that V is continuous or that it has only finitely many jumps.

Choose once and for all a full-probability family of paths satisfying
this conclusion and (PCD2.1).

## PCD4. Maximal-countable extraction

Fix a Borel E with H^1(E)<infinity and put lambda_E=H^1 restricted to E.
Among countable subfamilies of the completed curves Gamma_omega, let
alpha be the supremum of lambda_E of their union. Choosing countable
families within 1/n of alpha and taking their union produces a
countable union C of completed curves with lambda_E(C)=alpha.
For EVERY curve in the chosen full-probability family, maximality gives

    H^1((E minus C) intersect Gamma_omega)=0.

The x-projection of this intersection is null, because projection is
1-Lipschitz. Along this particular path, the phase path can lie in
E minus C only while X lies in that null projection. Its pathwise
property (PCD2.1) therefore gives zero time there. Integrating yields
m(E minus C)=0. Each selected curve is now a fixed deterministic
rectifiable curve, so (PCD2.2) gives m(C)=0. Hence m(E)=0.

Countable union proves PCD1 for sigma-finite H^1 sets. No measurable
selection of curves and no conditioning on a selected path is used.
The use of a full-probability path family is important: (PCD2.1) is a
pathwise absolute-continuity statement and therefore applies even to
the null x-projection arising from that path's intersection.

## PCD5. Why this does not provide energy above dimension one

There exist probabilities on R^2 that annihilate every sigma-finite
H^1 set, have an ordinary bounded x-density, and nevertheless have no
nonzero restriction with finite s-energy for ANY s>1.

For an explicit example, let K be a binary Cantor set constructed with
two end subintervals of length r_n=2^(-n^2) in every level-(n-1)
interval, beginning at a sufficiently large n and rescaling the root.
Let nu assign equal mass to the two children at each stage. Then nu is
nonatomic, K has Hausdorff dimension zero, and nu has local dimension
zero at every point: for r_n<=r<r_(n-1), a ball centered in K contains
the level-n interval and hence has mass at least a constant times 2^-n.
The quotient log nu(B_r)/log r is therefore at most O(1/n).

Put m_*=1_[0,1](x)dx times nu(dv). Its support [0,1] times K has
Hausdorff dimension exactly one: the x-projection gives the lower bound,
and covering each level-n strip by O(r_n^-1) squares of side r_n gives
the upper bound. Its local dimension is one at m_*-almost every point.
For E of finite H^1 measure, only countably many horizontal slices E_v
can have positive one-dimensional Lebesgue measure: their H^1 masses
are disjoint and sum to at most H^1(E). Since nu has no atoms, Fubini
gives m_*(E)=0. Countable union gives the sigma-finite version.

On the other hand finite s-energy for a nonzero measure implies that
it cannot be carried by a set of Hausdorff dimension less than s.
Thus no nonzero restriction of m_* can have finite s-energy for s>1.
This example is a dimensional countertest, not an actual stable law.
It even yields free-transport spatial marginals with density at most
one, since x+tv is a convolution of the interval density and a finite
scaled measure, for every deterministic t.

Accordingly PCD1 cannot be converted into FRE's countable finite-energy
decomposition without a strictly stronger input. A sufficient such
input is lower local dimension strictly larger than one almost
everywhere, with positive exponent room on each countable piece.
Neither the fixed-curve escape argument nor maximal-countable
extraction supplies that room. For sigma>=1, PCD3 itself fails in
general because the small-jump total variation diverges; this note
does not extend its arbitrary-finite-H^1 conclusion to that range.
