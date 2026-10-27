# Conditional rectangular-cell transport in every dimension

Date: 2026-10-27. Author/reconstruction: `/root/entropy_flux/tube_adjoint`.
Provenance: `/root/entropy_flux` proposed the Rosenblatt-coordinate extension;
this author reconstructs its measurable conditional maps and finite coupling
interface, and separates local shape bounds from exact stable mass bounds.
Status: **proved auxiliary control interface for every d>=1**. No global
cost, all-angle generator margin, or target regularity conclusion is asserted.

Inputs read: CBQ1--7 in `conditional_bin_quantile_transport_20261026b.md`
(`85c2329e97d1683578fa4c34095ac354dd0ef8f9`); SWT1--4 in
`signed_whole_remainder_transport_20261026b.md`
(`12584edf673a58de7eb23fa09bb71c76ce86c514`); all of AST in
`arbitrary_signed_coupling_sci_truncation_20261026b.md`
(`b231c14ca0d80ace0d43e32e45cc720266733a35`); and SWI in
`signed_whole_remainder_classical_interface_20261026b.md`
(`ffdb74c5555299065920b2bea8bf844b42b5205d`).

## DQC1. Borel triangular quantiles with uniform coordinate envelopes

Let `B=product_(j=1)^d [l_j,r_j]` be a nondegenerate compact rectangle
and let a Borel density `b` satisfy `0<a<=b<=A<infinity` on B. Bounds
holding only almost everywhere can be enforced everywhere by a Borel
clamp without changing the measure. Set

    b_j(x_1,...,x_j)=int_(remaining coordinates) b(x) dx_(j+1)...dx_d,
    b_0=int_B b(x)dx.

The functions are Borel, and if `V_j=product_(h>j)(r_h-l_h)`,

    a V_j<=b_j(x_1,...,x_j)<=A V_j.

For a fixed prefix `x_<j`, define the conditional CDF

    F_j(t|x_<j)=int_(l_j)^t b_j(x_<j,z)dz / b_(j-1)(x_<j).

It is jointly Borel and, in `t`, continuous and strictly increasing
from zero to one. Its inverse `Q_j(u|x_<j)` is jointly Borel: for
`q in(l_j,r_j)`, the condition `Q_j(u|x_<j)<q` is equivalent to
`u<F_j(q|x_<j)`. Endpoint ranks can be assigned their endpoints.
No continuity in the prefix or density differentiability is required.

Define recursively on `[0,1]^d`

    T_1(u)=Q_1(u_1),
    T_j(u)=Q_j(u_j | T_1(u),...,T_(j-1)(u)).          (DQC1.1)

This Borel triangular map pushes uniform cube probability to
`b(x)dx/b_0`. Indeed, conditional on the first `j-1` sampled coordinates,
the independent uniform `u_j` produces exactly the displayed conditional
CDF. Iterating this conditional integration proves the joint density.

At each prefix, the unnormalized one-coordinate density `b_j` lies
between `a V_j` and `A V_j`. Applying CBQ1 to that coordinate interval
therefore gives, uniformly over ALL prefixes,

    L_j(u_j)<=T_j(u)<=R_j(u_j),
    L_j(v)=l_j+(r_j-l_j) a v/[a v+A(1-v)],
    R_j(v)=l_j+(r_j-l_j) A v/[A v+a(1-v)].           (DQC1.2)

Normalization cancels the common factor `V_j`, so its ratio is `A/a`,
not `(A/a)^d`. Thus the actual conditional mark lies in the explicit
box `I_B(u)=product_j[L_j(u_j),R_j(u_j)]` despite possible dependence
between all its coordinates.

## DQC2. Stable rectangular cells and the distinction between two bounds

Let `nu(dw)=|w|^(-d-sigma)dw`, `0<sigma<2`, and consider two even
actual marginal densities `k_0,k_1` with `lambda nu<=k_i<=Lambda nu`.
Choose finitely many axis-aligned rectangles `B_(+i)` and their antipodes
`B_(-i)=-B_(+i)`, all bounded away from zero and pairwise disjoint up
to null boundaries. Their union E is symmetric. Write

    mu_i=Lebesgue volume(B_i),
    r_(i,min)=min_(w in B_i)|w|>0,
    r_(i,max)=max_(w in B_i)|w|,
    a_i=lambda r_(i,max)^(-d-sigma),
    A_i=Lambda r_(i,min)^(-d-sigma).                 (DQC2.1)

These are legitimate Lebesgue density bounds on each cell. Consequently
each actual normalized conditional law has a Borel map satisfying DQC1.2
with that cell's `a_i,A_i`. Its signed mass is in the conservative box

    a_i mu_i<=m_i,n_i<=A_i mu_i.                    (DQC2.2)

This is an OUTER box for the original stable class. Its every point
need not be attainable by that class: for example, the constant density
`a_i` can violate the stable lower bound at smaller radii inside B_i.
The finite optimization over DQC2.2 is valid as an upper model, but
exact original-kernel attainability must not be asserted for it.

A sharper alternative keeps the SAME conditional shape envelopes but
uses the actual reference stable cell mass

    eta_i=int_(B_i)|w|^(-d-sigma)dw,
    lower_i=lambda eta_i,    upper_i=Lambda eta_i. (DQC2.3)

Then the true mass box is `[lower_i,upper_i]`, and every paired mass
vector in that box is attainable by taking a constant STABLE coefficient
on each antipodal pair. Shape parameters and mass endpoints are separate
inputs. The latter integral is a finite smooth reference integral;
its numerical use requires a justified enclosure, not an assumed exact
floating value. Both choices have paired masses
`m_(+i)=m_(-i)=m_i` and `n_(+i)=n_(-i)=n_i`.

## DQC3. Exact vector block lifts and a uniform upper matrix

Let `T_alpha^0,T_beta^1` be DQC1's ACTUAL conditional maps for a pair
of signed cells. For any Borel map `rho:[0,1]^d->[0,1]^d` preserving
uniform cube probability, the law of

    (T_alpha^0(u),T_beta^1(rho(u)))                  (DQC3.1)

is a coupling of the two actual conditional laws. Identity, coordinate
reflections `u_j->1-u_j`, and coordinate permutations are explicit
choices. They do not require independent physical coordinates.
Use `T_0=0,I_0={0}` for a null label.

For `H(z)=g(W+z)-g(W)-ell dot z` with a continuous receiving slice
`g` and fixed vector `ell`, form the candidate upper cost

    U^rho_(alpha,beta)=int_([0,1]^d)
       sup_(x in I_alpha(u), y in I_beta(rho(u))) H(x-y) du. (DQC3.2)

Take the minimum among any FINITE collection of such candidate bounds
and a verified old whole-cell rectangle bound. The resulting fixed
matrix `U` is implementable blockwise by selecting the associated map
(or the old product conditional lift). Multiplying this probability
coupling by any partial matrix flow `P_(alpha,beta)` and summing restores
both original signed cell marginals exactly, just as in CBQ3.

Complete finite marginal measures on E are even. Their first moments
and coordinate-truncated first moments therefore vanish as vectors.
The affine gauge cancels after summing all blocks; so does the original
coordinate compensation. The JOINT measure need not be centrally
symmetric. Null marks do not change this argument, and `U_00=H(0)=0`.

Consequently a partial-transport LP with actual paired masses and
matrix U supplies an upper bound for an actual original-marginal
finite-cell coupling. If chosen mass endpoints are `lower_i,upper_i`,
the exact finite paired-box dual support is

    max_D sum_i [lower_i Phi_i+(upper_i-lower_i)(Phi_i)_+]
         +sum_i [lower_i Psi_i+(upper_i-lower_i)(Psi_i)_+], (DQC3.3)

where `Phi_i=phi_(+i)+phi_(-i)` and similarly for `Psi_i`, and D is
the usual matrix/null constraint set. This identity follows from finite
LP duality and two suprema, regardless of whether the chosen mass box
is the conservative DQC2.2 or sharper DQC2.3. It is an exact identity
for the finite upper model, not equality with the actual continuum
kernel minimax.

## DQC4. Finite integration and physical-cost enclosures

For each finite cube cell `C=product_j[s_j,t_j]`, monotonicity gives

    union_(u in C) I_alpha(u)
       subset product_j[L_(alpha,j)(s_j),R_(alpha,j)(t_j)].

When rho is a coordinate reflection/permutation, `rho(C)` is another
explicit rectangle `product_j[s'_j,t'_j]`. Hence the entire difference
on C belongs to

    D_(alpha,beta,C)^rho
      =product_j[L_(alpha,j)(s_j)-R_(beta,j)(t'_j),
                 R_(alpha,j)(t_j)-L_(beta,j)(s'_j)].       (DQC4.1)

The finite sum `sum_C volume(C) sup_(z in D_C) H(z)` is therefore a
rigorous upper bound on DQC3.2. It integrates whole cube cells, so no
pointwise quadrature error is being omitted. Continuous H and the
continuous envelope endpoints imply convergence as the cube mesh tends
to zero. General measurable cube maps require a separately justified
enclosure of each image; the displayed shortcut is stated only for
the explicit reflection/permutation family.

For a physical box, a verified Lipschitz bound L gives an upper
enclosure from a covering grid's maximum plus L times its covering
radius. Alternatively, if `||D^2 H||op<=M`, multilinear interpolation
on a grid cell with side lengths `h_1,...,h_d` gives

    H(z)<=max_(vertices v) H(v)+(M/8)sum_j h_j^2.   (DQC4.2)

To prove this, apply the one-coordinate linear-interpolation error
`M h_j^2/8` successively; the other-coordinate interpolation operators
are positive averages and preserve the upper error. Function values,
derivative constants, endpoint geometry, and optimization arithmetic
still need numerical enclosures if used as a certificate.

## DQC5. Safe optional cellwise partial synchronization

Fix `0<=theta<1`. For each signed cell allow amount

    0<=z_alpha<=f_alpha:=theta a_i mu_i.

Remove the SAME constant Lebesgue density `c_alpha=z_alpha/mu_i`
from both actual kernels in that cell and couple it diagonally. It
has zero cost. The residual lies in `[a_i-c_alpha,A_i-c_alpha]` in
Lebesgue density. As in CBQ7, its normalized conditional law satisfies
DQC1.2 with fixed SHAPE parameters

    a_(i,shape)=(1-theta)a_i,
    A_(i,shape)=A_i-theta a_i,                     (DQC5.1)

because the residual ratio is largest at `c_alpha=theta a_i`.
Equivalently, multiply the residual density by
`a_(i,shape)/(a_i-c_alpha)` without changing its normalized law.

Build U from these shape parameters, but keep the ORIGINAL chosen
mass endpoints in DQC3.3. Add only the fixed-capacity dual penalty

    -sum_(signed alpha) f_alpha(phi_alpha+psi_alpha)_+. (DQC5.2)

For either mass box, `f_alpha<=lower_i`; thus the objective remains
coordinatewise nondecreasing and the usual potential bounds and
c-transform tightenings remain valid. This is a fixed partial-floor
capacity, not the different adaptive overlap formula MCC.

Independent signed extraction can make the two residual measures
non-even. Nevertheless their relative first moments and their relative
coordinate-truncated first moments still cancel, since the same measure
was subtracted from two even original measures. Adding the diagonal
part restores both original marginals. No conditional-envelope bound
is applied to depleted laws without this ratio adjustment.

## DQC6. Finite implementation and precise remaining scope

All conditional maps and actual masses are Borel in any Borel source
parameter. Finite mode comparison and the moving-basis LP selection in
SWI3 give Borel block choices. A padded clock has a deterministic rate
bound on any fixed finite collection of these cells; DQC3.1 directly
samples its joint conditional marks from uniforms. Its coordinate
transition measures are the intended actual ones.

These finite cells may replace the corresponding finite piece in an
otherwise exact all-dimensional coupling decomposition. Retain every
unused finite part and microscopic/exterior channel, accounting for
any reserved common stable floor once. AST3 and AST6 provide the
all-dimensional coordinate truncation and finite interlacing interface;
their hypotheses on the complete coupling and cost are not removed
by this note. For a cutoff below every cell's inner radius, the cell
densities here are exactly the original ones.

The union of rectangles need not equal a round annulus. All uncovered
increments must retain a genuine marginal-preserving channel and its
generator cost. Intrinsic rescaling also needs the admitted physical
cell sizes/rates localized as in SWI3. No unsupported limiting raw
rough-coefficient process is introduced.

This proves that the conditional-shape control resource itself is
available for the target's arbitrary dimension. It supplies neither a
globally contracting cost nor a uniform negative kinetic generator,
and does not turn scalar numerical evidence into an all-dimensional
regularity theorem.
