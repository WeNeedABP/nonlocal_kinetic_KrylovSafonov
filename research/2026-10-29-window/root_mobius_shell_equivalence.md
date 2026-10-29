# Smooth-shell Mobius balancing preserves the path law up to equivalence

Date: 2026-10-29. Author: `/root`.
Status: complete probability/generator interface; independent audit requested.
This is an auxiliary Cauchy construction, not a classical target failure.

Exact algebraic input read fully:
`coupling_reciprocal_clock_generator.md`,
`eb05e2790378d92ae58269a5194d84d2825a52e3` (RCG).
The smooth focal carrier to which this applies is SEC,
`trace_smooth_shell_endpoint_cone_carrier.md`,
`368f441dc47a034c7d94047e6997b9e4fa907087`.
Its carrier theorem is a separate input; no carrier property is
inferred merely from the small coefficient difference below.

## HME1. Target row, compact cone and exact balancing

Work in one velocity dimension and at order sigma=1. Fix
0<r_-<r_+<infinity and an even rho in C_c^infinity(R), with
0<=rho<=1 and support in {1<|u|<2}. Let M_j=M_1 Q^(j-1),
Q>=16, and take M_1 sufficiently large depending on r_-.
For arbitrary Borel state functions |theta_j(s,y,r)|<=1, put

    a(s,y,r,z)=a0+epsilon sum_j theta_j(s,y,r)rho(M_j z),
    0<epsilon<a0.

The mark supports are disjoint, so a is ordinary z-even and
a_-:=a0-epsilon<=a<=a0+epsilon=:a_+.

On the live reciprocal cone K=(r_-,r_+), define the involution

    phi_r(z)=-r z/(r+2z),

and the balanced row

    aM(s,y,r,z)=[a(s,y,r,z)+a(s,y,r,phi_r(z))]/2.        (HME1.1)

Away from the pole, phi_r composed with itself is the identity,
so aM(phi_r(z))=aM(z). Both a and aM stay in [a_-,a_+].
The pole and its exceptional paired values are defined by the
baseline a0. With M_1 large, the perturbation vanishes near those
points, making this convention compatible with RCG's paired values.

Outside the live cone, set aM=a for the path-law comparison only.
Stop using the reciprocal interpretation at the first cone exit.
No balance outside K is required for that stopped interpretation.

## HME2. Two summable costs, without finite total jump variation

Write delta=aM-a. Uniformly for r in K and all s,y, there are
annuli A_j={c/M_j<=|z|<=C/M_j}, with bounded overlap, such that

    |delta(s,y,r,z)|<=C epsilon sum_j M_j^(-1)1_(A_j)(z),
    delta=0 outside their union.                       (HME2.1)

Here c,C depend only on the fixed cone and rho; Q can be enlarged
once to make overlap at most one if desired.

To check this, all target perturbations have |z|<=2/M_1.
If a(phi_r(z))-a0 is nonzero, involutivity gives z=phi_r(u)
for such a small u, hence z is small as well. For these marks,

    |phi_r(z)+z|<=C_K |z|^2,
    c_K|z|<=|phi_r(z)|<=C_K|z|.

Evenness and the Lipschitz bound of rho therefore give

    |rho(M_j phi_r(z))-rho(M_j z)|
        <=C_K ||rho'||_infinity M_j |z|^2<=C/M_j

on the corresponding comparable annulus. The theta_j factors are
evaluated at the SAME state and are unchanged by the mark transform.
No state derivative is used.

Since the Cauchy measure of A_j is O(M_j), (HME2.1) proves

    sup_state integral |delta(z)|^2 |z|^(-2)dz
                              <=C epsilon^2 sum_j M_j^(-1),
    sup_state integral |z||delta(z)| |z|^(-2)dz
                              <=C epsilon sum_j M_j^(-1).       (HME2.2)

Both sums are finite and can be made arbitrarily small by increasing
M_1. Every changed mark can be arranged to satisfy |z|<1.
The unweighted integral of |delta| need NOT be finite; its
per-shell bound is only O(1). The argument uses quadratic likelihood
cost and absolutely convergent FIRST moment, not finite activity.

## HME3. A true strictly positive likelihood

Suppose P is an actual kinetic law with Y'=R and even Cauchy row a,
zero symmetric-truncation velocity drift and no continuous velocity
martingale. Its initial distribution may be arbitrary. Let J(ds,dz)
be its actual velocity jump measure, with compensator
a(s,Y_(s-),R_(s-),z)|z|^(-2)dz ds.

Let tau_K be the first exit from the live open cone. Set

    b_s(z)=1_(s<=tau_K) delta(s,Y_(s-),R_(s-),z)/a(s,Y_(s-),R_(s-),z),

using the same bounded formula on the closed cone if a boundary value
is needed. The indicator is predictable and includes the actual EXIT
jump. Set b=0 after the exit.
Increase M_1 so |b|<=1/2. The predictable squared-intensity rate is
bounded by a deterministic constant D:

    integral b^2 a |z|^(-2)dz<=D,
    D<=C epsilon^2 sum_j M_j^(-1).                     (HME3.1)

Define the stochastic exponential

    Z=mathcal E(integral b [J-a nu ds]),       nu(dz)=|z|^(-2)dz.

This is a TRUE martingale on every fixed finite clock horizon S.
For completeness, localize its stochastic integral and Z. Ito's
formula for Z^2 gives, at the localizations,

    E Z_t^2<=1+D integral_0^t E Z_s^2 ds<=exp(Dt).

One can first truncate finitely many mark annuli; all estimates are
uniform, and the compensated integrals converge in L2 by (HME3.1).
The same localized estimate supplies uniform integrability of the
positive stochastic exponentials. Passing to the stochastic
exponential limit gives E Z_t=1 and E Z_t^2<=exp(Dt).
Equivalently, apply the estimate to increasing stopping times and
use the resulting uniform L2 bound to remove localization.

Moreover Z_t is STRICTLY positive. Indeed

    log Z_t
      =integral log(1+b)[J-a nu ds]
          +integral [log(1+b)-b]a nu ds.

The first term is a finite L2 martingale on the horizon, because
|log(1+b)|<=2|b|; the second has absolutely bounded variation,
because |log(1+b)-b|<=C b^2. Thus the displayed logarithm is finite.
Consequently Q defined by dQ=Z_S dP is equivalent to P, not merely
absolutely continuous in one direction. Conditional on the initial
sigma-field, the same deterministic bounds and argument give
E[Z_S|F_initial]=1, so the complete initial law is unchanged.

## HME4. The compensator and the indispensable drift

Under Q the jump compensator is aM nu ds before cone exit and a nu ds
afterwards. This can be verified directly on bounded predictable
tests of finite-intensity mark sets by the product rule with Z;
truncation and (HME3.1) pass the general compensated formulation.
It is the ordinary jump change-of-measure identity.

The symmetric-truncation drift of R is NOT left at zero. Relative
to the original decomposition, it becomes

    bQ(s)=integral_(|z|<=1) z delta(s,Y_(s-),R_(s-),z)nu(dz).   (HME4.1)

This integral is absolutely convergent by the second estimate
in (HME2.2). Since the old row a is even,

    PV integral_(|z|<=1) z aM(z)nu(dz)=bQ.

It follows that the entire new velocity generator is exactly

    PV integral [g(r+z)-g(r)]aM(s,y,r,z)nu(dz),          (HME4.2)

with the symmetric-z PV convention. No unmatched deterministic
control has been added. The kinetic identity Y'=R is pathwise and
unchanged, as is the absence of a continuous velocity martingale.

This is precisely the drift convention required by the reciprocal
time change RCG3. Setting the drift to zero after replacing the
compensator would yield a different and unsuitable law.

## HME5. Carrier and cone survival pass without a limiting inference

If P(Y_S in A)=1 for a fixed Lebesgue-null Borel set A, equivalence
gives Q(Y_S in A)=1. If E={R remains in a specified compact inner
cone throughout the clock interval} has P(E)>0, then Q(E)>0.
Both facts concern the SAME fixed finite-horizon path space.
There is no weak-limit transfer through a changing measurable set.

SEC supplies a common A_S for the smooth focal rows, from every
earlier initial state, and positive cone survival at a short fixed
horizon. Mixtures of starting states and starting clock positions
retain the same carrier. The conditional initial-law preservation
above is therefore available for an independent original position/
velocity product start after reciprocal reconstruction.

HME proves the exact likelihood bridge for that construction.
It does not alone supply the inverse-clock stopped law, a global
single-state-kernel continuation after exit, or an independent-pair
crossing statement. Those are distinct interfaces.
