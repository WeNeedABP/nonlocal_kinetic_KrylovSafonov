# Independent audit of bounded-degree algebraic phase pasting

Date: 2026-10-28. Auditor: `/root/final_minty_audit`.
Target: `late_algebraic_phase_pasting_exact_holder.md` (APP).
Verdict: the proper-class theorem passes, with the raw/limiting clock
distinction and the exact killing-domain clarification recorded below.
It relies on the existing audited ASC/ROR/LSP mechanism and the HPP
localization audit. It does not resolve the unrestricted target.

## 1. Precise new scope

A single nonzero real polynomial P in `(t,x,v)` has total degree at most
a FIXED D. On each open connected component of `{P!=0}`, the coefficient
has one affine spacetime argument and arbitrary displayed velocity and
increment dependence:

    kappa_C(a_C t+b_C.x,v,w).

The representation holds for the complete increment row at each current
base, not just receivers in the same component. The exact original
classical and exterior conventions are retained. The conclusion is the
authoritative Holder estimate with constants depending only on
`d,s,lambda,Lambda,D`. A product of interface polynomials is permitted
with degree equal to their summed degrees. No estimate independent of
this degree budget is obtained.

## 2. Polynomial compactification is sufficient

Kinetic translations, Galilean changes, dilations, time reflections and
simultaneous rotations of space and velocity are invertible affine maps
of the full phase-time variables. They preserve nonzeroness of P and
do not increase its total degree. Normalize the coefficient vector in
the finite monomial basis of degree at most D to Euclidean norm one.
A subsequence converges to a norm-one vector, hence to a NONZERO
polynomial. Convergence is uniform on every compact set.

A nonzero polynomial cannot vanish throughout an open phase-time box.
Choose a point in a bounded box with positive interior time where its
limit is nonzero; a compact product of a time interval and two balls
around that point has a positive lower bound for its absolute value.
The same product misses the approximating zero sets for all late
indices. Being connected, it lies in one open connected component for
each approximant. Its component index and kernel are free to vary with
the index. No estimate on the number of components is required.

The polynomial zero set is phase-time Lebesgue-null. This follows by
induction and Fubini on one coordinate, separating the null set where
all nonzero coefficient polynomials in the other coordinates vanish.
Since components of an open Euclidean set are open and contain distinct
rational points, there are at most countably many. Thus componentwise
Borel kernel extension is measurable. TBI pays both the zero-set bases
and original almost-everywhere discrepancies in the classical residual
identities before taking the raw-law limit.

## 3. A velocity island still supplies a noncharacteristic clock

The substantive change from HPP is that its island now restricts current
velocity to an arbitrary open ball. After normalizing the spatial
covector, take a subsequence of orthogonal coordinates converging to a
fixed orthogonal map. Shrinking the transformed factors gives one fixed
product island, so no moving-domain compactness issue is hidden here.

If `c_n->c` is finite, choose an interior velocity v_* of this island
with `c+v_*,1!=0`. Such a choice exists because an open ball cannot be
contained in the characteristic hyperplane. Reflect the first spatial
and velocity coordinates once if necessary. Choose a small interval of
killing radii whose largest closed ball remains inside the velocity
island and on which `0<m<c_n+v1<M` for all late n.

The RAW clocks and transports are

    Y_n=x1+c_n t,
    F_n(v)=(1/(c_n+v1),v_perp/(c_n+v1)).

Their derivative and inverse-derivative bounds are uniform on this fixed
ball, and they converge to the analogous limiting expressions with c.
The limiting clock `Y=x1+c t` is used for Q arrival convergence and
visibility; it must not replace the raw clock while deriving the raw
Markov velocity family. The inverse formula
`v1=1/F1-c_n`, `v_perp=F_perp/F1` proves nondegeneracy for every n.
Consequently VCF1 applies on this arbitrary-centered ball. ASC's earlier
choice `(1-c)e1` was convenient, not essential.

Choose a short physical interval using the maximum speed in the largest
allowed killing ball. Every surviving prefix then stays in the spatial
factor of the product island. A generic killing radius is selected only
after this common duration and its margins are fixed. This gives
deterministic confinement and introduces no additional spatial Fourier
weight. Actual tagged full phase support permits the required common
initial phase-box restart inside the island.

If `|c_n|` diverges, use any fixed smaller ball D inside the velocity
island. Let a fixed ambient `B_M(0)` contain it. The explicit VCF3
transport and Jacobian bounds hold uniformly on this ambient ball for
large n. Apply VCF1 with those bounds to the ACTUAL smaller killed
domain D. The ambient ball is only a device for estimating derivatives;
replacing D-killing by ambient-ball killing would be unjustified and
is unnecessary. The normalized clock `z=t+X1/c_n` and buffered compact
arrival comparison then give the specific confined fixed-time Q law.
The zero-spatial-covector case is the analogous local XIH/NDF argument.

## 4. Same-driver agreement includes the exit jump

Choose the represented componentwise kernel before constructing the raw
laws. Extend its one selected ASC formula globally for a surrogate,
using the same additive baseline and finite proposal drivers as in HPP.
At every pre-jump base inside the product island, the complete increment
rows agree. Thus accepted proposals agree pathwise until exit.

In particular a jump leaving the chosen velocity ball is accepted with
the same current-base rate in both constructions and kills both retained
paths. Its receiving component is irrelevant. No receiver restriction,
discarded large jump, or altered compensation is inserted. This is why
the theorem's all-increment interpretation of the per-component formula
is necessary. It is also why arbitrary positive-measure kernel repairs
after choosing the raw representation would be invalid.

The same marked-J removal, raw diagonal and growing classical cutoff
arguments as HPP/ASC are therefore available. The fixed product island
eventually lies in the exhausting original equation region. The final
LSP law Q is the designated actual path limit; no component formula,
polynomial interface, or projected Markov property is asserted for Q.

## 5. Specific killed limits and common support

ASC's generic-radius argument and buffered arrival convergence identify
the Fourier-smoothed measures with the specific killed Q marginals.
All actual tubes used for overlap remain in a smaller interior velocity
ball and hence in the physical island for the chosen short time. In the
finite-c case, varying velocity in that ball gives an open set of
arrival variables by the nondegenerate F. In the divergent or
position-independent case, the fixed-time position map of a constant
velocity portion similarly has open image. Shrinking the common initial
phase box makes the open reachable set common to both tags.

The positive-clock change of variables, or fixed-time LSP visibility,
makes the two retained tagged marginals mutually singular almost
everywhere in the observation parameter. Uniform integrable Fourier
bounds give continuous densities; actual stable tubes give full support
on the same open set. These properties contradict mutual singularity.
The existing exact sharp-failure and temporal bridges then yield APP1's
structural Holder estimate for fixed D.

The theorem supplies a new proper class. Unbounded algebraic degree or
arbitrary measurable interfaces can remove every fixed normalized
island. Neither APP nor this audit gives a degree-independent estimate
or a route from unrestricted approximation complexity to the complete
target.
