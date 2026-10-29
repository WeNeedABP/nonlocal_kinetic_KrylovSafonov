# Exact Holder regularity with bounded-degree algebraic phase interfaces

Date: 2026-10-28. Author: /root/final_island_audit.
Status: complete extension candidate, independent audit requested.
This strengthens finite affine-hyperplane pasting (HPP). The unrestricted
exact target remains open.

## APP1. Precise proper-class theorem

Retain the COMPLETE authoritative target, all its classical and exterior
conventions, and its fixed d,s,lambda,Lambda. Fix an integer D>=0.
Suppose there is a nonzero real polynomial

    P(t,x,v),       total degree(P)<=D,

such that, on each connected component C of {P!=0} in R^(1+2d), the
original increment kernel has one affine spacetime argument:

    K(t,x,v,v+w)=kappa_C(a_C t+b_C.x,v,w)               (APP1.1)

at almost every equation base in C and almost every increment. Each
kappa_C is Borel, increment-even, and obeys the original stable bounds.
Different components may use unrelated kernels and covectors. One may
use globally defined representatives in the displayed argument variables;
only their original equation-region values are prescribed by (APP1.1).
Values on {P=0} may be arbitrary admissible rows. No coefficient norm,
root separation, angle, or curvature bound is imposed on P.

Then the exact target's Euclidean interior Holder estimate holds with
alpha,C depending only on d,s,lambda,Lambda,D.

The polynomial may depend on velocity as well as spacetime. The equality
on a component concerns every receiving increment at the specified
CURRENT base; jumps crossing an interface are not discarded. The
classical solution itself is never weakened to a piecewise-classical
one, and no interface source distribution is permitted.

For a finite collection of nonzero polynomials of degrees at most D_j,
apply the theorem to their product: the permitted degree budget is
sum_j D_j. Thus HPP's at most N affine cuts are included with budget N.
For D=0 the assertion is exactly ASC. The degree is fixed uniformly over
the coefficient class; no degree-independent estimate is claimed.

## APP2. The local interface with a velocity island

HPP2 proves an actual-law contradiction if a fixed spacetime cylinder is
ASC for all bounded current velocities. The following refinement only
requires one open velocity ball as well. Let the exact raw tagged laws
Q_n->Q and the LSP visibility identity be as in HPP2. Assume there is a
fixed product island

    C_0=I x B_r(x_c) x B_R(v_c),
    closure(I) subset (0,T), r,R>0,

on which every sufficiently late raw kernel has a single ASC
representation, with all stable increments and arbitrary parameters.
Then the same contradiction follows.

Normalize nonzero spatial covectors and pass to convergent orthogonal
coordinates as in HPP2. Shrink all three factors to obtain a common
island in those coordinates. There are again three parameter cases.

If c_n->c is finite, choose v_* strictly inside B_R(v_c) with

    c+v_*,1 !=0.                                      (APP2.1)

This is always possible: an open ball is not contained in the affine
hyperplane {v1=-c}. Reflect the first spatial and velocity coordinates,
and absorb the sign into the phase argument if necessary, so the sign
in (APP2.1) is positive. Choose a small interval of radii r_v such that
all closures of B_(r_v)(v_*) lie strictly inside the velocity island and

    0<m<c_n+v1<M

there for every late n. Choose t0 in I and h>0 using the LARGEST of
these velocity balls, so every prefix of length at most h with velocities
in that ball stays in the spacetime island when started in a sufficiently
small box about x_c. This is the deterministic bound

    |X_t-X_t0| <= h sup_(v in B_(r_v)(v_*)) |v|.

It leaves a fixed positive physical buffer and permits the generic-radius
selection without changing the confinement.

Restart both positive tagged sublaws in the same small phase box near
(x_c,v_*) at t0, using actual full phase support. The local represented
kernel and a globally extended single ASC raw surrogate can be driven
by identical additive noise and finite proposals. They coincide on all
prefixes retained inside the selected velocity ball through t0+h, because
both the current phase base and the entire relevant physical interval
remain in C_0. A jump leaving the ball is accepted by the SAME current
kernel on both laws and kills both prefixes; its landing cell does not
enter this agreement. The raw representation is selected before this
construction; TBI pays any original almost-everywhere exceptional sets.

For each RAW law use its own positive clock Y_n=x1+c_n t and transport

    F_n(v)=(1/(c_n+v1),v_perp/(c_n+v1)).

The limiting clock Y=x1+c t and transport
F(v)=(1/(c+v1),v_perp/(c+v1)) are used only for the Q arrival limit
and visibility transfer. These maps have the same nondegeneracy and
smoothness properties as ASC4, uniformly along the convergent parameter
sequence on this arbitrarily located velocity ball. In particular F is a local
diffeomorphism there. Its explicit inverse uses
v1=1/F1-c and v_perp=F_perp/F1. The special center (1-c)e1 in ASC was a
convenient way to obtain positive clock speed, not a required hypothesis.
The killed VCF estimate, generic-radius passage to the specific Q
marginal, clock transfer of the spatial tag, and common actual tube
support now apply exactly as in HPP2. The tube velocities are chosen in
a still smaller subball about v_*; their reachable arrival vectors
contain an open set because F is nondegenerate there. All tubes remain
inside the product island.

For |c_n|->infinity, use any small fixed velocity ball whose closure is
inside B_R(v_c). No centering at zero is essential: for all large n,
1+v1/c_n stays bounded above and below on this fixed bounded ball. The
normalized clock z=t+X1/c_n and its scaled arrival transport have uniform
Jacobian and C2 bounds there, exactly as in ASC6/VCF3. More explicitly,
choose a fixed ambient B_M(0) containing the velocity island and bound
these derivatives there for |c_n|>=2M. Then apply VCF1 on the ACTUAL
smaller ball D inside the island; VCF1 permits arbitrary ball centers.
Do not replace D-killing by killing on the ambient ball. Shorten h using
its maximum speed. The compact arrival-to-fixed-time comparison has
error O(1/|c_n|), and the generic-radius limit gives the exact confined
spatial marginal of Q. Actual tubes in an interior velocity subball
give a common open position support. The LSP tag contradicts smoothness
and that common support.

If the spatial covector vanishes, the local raw coefficient is
position-independent. NDF/XIH applies to its surrogate killed in any
small ball inside the velocity island, over the same short physical
buffer. Constant-velocity controls vary over an open ball, so the
common reachable position set has interior. The same contradiction
follows. This proves the product-island interface.

## APP3. Polynomial compactification supplies the island

Under the invertible affine kinetic normalization used in STF, every
nonzero polynomial P in (t,x,v) becomes a nonzero polynomial of degree
at most D. Time reflection and rotations preserve the same property.
Express every transformed polynomial in the finite monomial basis of
degree at most D, and divide its coefficient vector by its Euclidean
norm. This changes no zero set. Pass to a subsequence so those normalized
vectors converge on the compact unit sphere. Their limit is a nonzero
polynomial P_infinity of degree at most D.

Coefficient convergence implies uniform convergence on every fixed
compact phase-time set. A nonzero real polynomial has zero set of
Lebesgue measure zero and hence empty interior. For completeness, the
null-set statement follows by induction on dimension: regard the
polynomial as a polynomial in its last coordinate; outside the common
zero set of its nonzero coefficient polynomials, it has only finitely
many roots. Fubini and the induction hypothesis finish the argument.

Choose a point (t_*,x_*,v_*) with 0<t_*<T and
P_infinity(t_*,x_*,v_*)!=0 inside a fixed bounded open phase-time box.
Continuity supplies a compact product island

    closure(I) x closure(B_r(x_c)) x closure(B_R(v_c))

around that point on which |P_infinity|>=epsilon>0. For all late n,
|P_n|>=epsilon/2 there. The island is connected and so lies in ONE
connected component of {P_n!=0}. Its component index and represented
ASC kernel may vary freely with n; neither needs to converge.

No bound on the number of connected components is needed. Every open
subset of Euclidean space has at most countably many components, since
each contains a rational point. This also suffices for Borel piecewise
gluing of the represented global kernels. The finite-dimensional
polynomial compactification, rather than a component-count estimate,
is what pays the fixed-island property.

## APP4. Complete raw-to-target interface

Assume the asserted structural estimate fails at fixed D and fixed target
parameters. Retain the normalized original classical sequence in the
STF/STE/DSC sharp-failure chain. Its transformed interfaces are precisely
the polynomials in APP3. In the original-classical realization, extend
the represented kappa_C on each open component in its own displayed
arguments. Use any admissible even baseline on the polynomial zero set.
This defines a Borel global kernel agreeing almost everywhere with the
original coefficient on the exhausting equation regions.

The zero set is a joint phase-time null set by APP3. TBI's finite-
interlacing density therefore pays it, as well as the original source
and equation null exceptions. The growing classical cutoff and its
nonlocal receiving-tail error are unchanged from ROR2. No derivative
of P or of a coefficient enters these estimates.

Small-increment baseline replacement and subtraction of the fixed even
finite channel J preserve the representation on each open component.
The same raw marked-channel construction and diagonal as ASC2 yield
the designated Q_n converging to the actual LSP law Q. Its nontrivial
spatial tag, stable characteristics and tagged full phase support are
the inherited statements; no polynomial or Markov structure is asserted
for the limiting coefficient.

Apply APP3 to the polynomial interfaces of these raw laws. The resulting
fixed product island is contained in the exhausting original equation
region for all sufficiently late members, and the raw represented kernel
there is one ASC kernel. APP2 excludes this situation. The contradiction
and the already audited sharp-failure/temporal bridge prove APP1.

This is a proper-class theorem with constants depending on a FIXED
algebraic degree. Increasing degrees or arbitrary measurable interfaces
can eliminate every normalized island. In particular this argument does
not prove the unrestricted target or an estimate uniform over all
piecewise algebraic approximations of an arbitrary coefficient.

Sources read: HPP, ASC and its root audit, FTP, LSP, original-classical
ROR/TBI, and STF's expanding-domain normalization. The additional points
requiring independent scrutiny are the arbitrary interior velocity-ball
version of the ASC clock, the finite-dimensional normalized polynomial
limit, and the actual raw agreement at a jump leaving the product island.
