# Independent audit of the exact quadratic log envelope

Date: 2026-11-02. Auditor: `/root/direct_route/audit_ock`.
Candidate: `direct_quadratic_log_envelope_exact_constraint.md`, current
blob `b2a9610e7469c25ea8962fbb8cd020fe338aaf1d`.
The preceding version `5c48589db5c4c338880898dbd13073df71ae4d3f`
was also read. Version `d4051b4569131e571a8641e3ed700b6f2f31a6b3`
repaired its attainment wording; the current version additionally
distinguishes semiconvexity from the classical maximizer constraint
and adds the solution-dependent lower-slope calculation in QLE4.

Verdict: **PASS** for QLE1--4 in their stated contact scope. The current
version incorporates the audit's attainment qualification: boundedness
alone does not imply attainment for merely measurable exterior F, but
the buffered-source placement supplies it. This repaired argument and
the unchanged contact calculation are reconstructed below. No material
gap remains in the stated result.

## QEA1. Attainment, semiconvexity, and the same maximizing velocity

For c inside the equation's source velocity region, compare the
envelope supremum with the trial v=c. Every maximizing sequence
satisfies asymptotically B|v-c|^2<=osc(F). If
sqrt(osc(F)/B) is strictly smaller than the source-velocity buffer,
the sequence eventually lies in a compact interior velocity ball.
The original classical F is continuous there. A convergent subsequence
therefore attains the maximum. This argument needs no regularity of
the bounded exterior values. Without this placement or global upper
semicontinuity, the unqualified attainment sentence would be false.

The identity

    g(c)+B|c|^2=sup_v [F(v)-B|v|^2+2B v.c]

proves convexity. At a differentiability point, each maximizing v
gives the same affine supporting gradient, so
2Bv=grad_c g+2Bc. At a smooth upper contact one can obtain the same
identity directly by differentiating the joint contact in c. Thus
the selected transport velocity is the gradient of the same
envelope/test potential, not an arbitrary bounded perturbation.
In one dimension c -> v is nondecreasing distributionally. Flat pieces
are allowed by this semiconvexity statement alone. Actual classical
interior maximizers obey the stronger constraint audited in QEA4 below;
there is still no solution-independent positive slope from these facts.

## QEA2. The upper-contact sign and the receiving residual

At the joint maximum of F(t,x,v)-B|v-c|^2-phi(t,x,c), spatial and
velocity derivatives give

    D_xF=D_x phi,
    D_vF=2B(v-c)=D_c phi.

At a time-interior contact the time derivatives agree. At a terminal
contact relative to a backward interval, F_t-phi_t>=0. Consequently
T_vF>=phi_t+v.D_x phi, precisely the sign used in QLE.

Translating v and c together preserves the quadratic penalty. Under
the explicitly required full receiving comparison, this gives

    F(v+w)-F(v)<=phi(c+w)-phi(c).

Exponentiation in the reversed direction yields the stated R(w)>=0.
The two exponentials have the same first-order Taylor term because
D_vF=D_c phi. Hence R=O(|w|^2) near zero and its stable integral is
absolutely finite there for sigma<2. The individual logarithmic
generator terms have the paired-even interpretation; their linear
terms cancel. Bounded receiving tests or a properly patched nonlocal
test pay the large-mark integrals. A local test without its receiving
tail convention would not by itself justify the displayed all-mark
comparison.

The exact logarithmic equation is

    T_vF=integral[1-exp(F(v)-F(v+w))]K_(t,x,v)(w)dw-h/U.

Substituting R and v=c+D_c phi/(2B) proves QLE4 with its negative
residual and exact source term -h/U. The row remains at v. The argument
presupposes that this is an admissible source row and the PDE is valid
there; any separate essential-bound/Pucci repair must be performed
before claiming that contact interface.

## QEA3. Retained and unpaid constraints

The residual involves actual receiving F and is not a function of g
alone. For two complementary deficits the same-position receiving
values have their exact constant sum. Both facts survive this
calculation. Replacing the mixed Hamiltonian by arbitrary independent
controls would discard a real same-potential constraint.

For a same-position sum contact, only the sum of the two spatial
gradients is fixed. This does not fix the sum of
D_c phi_i.D_x phi_i. Therefore neither a favorable sign of that term
nor a completed oscillation reduction follows. The source correctly
retains this interface rather than importing one of the enlarged
transport-control countertests as an actual-row conclusion.

## QEA4. Added classical inverse-slope constraint and bounded-height example

The current version's added QLE4 also **PASSES**. At an interior
classical maximizer the first-order identity is
c=v-F_v(v)/(2B). The same v therefore cannot maximize at two distinct
centers. If c_2>c_1 and v_2,v_1 are the corresponding maximizing
velocities, convex-envelope monotonicity gives v_2>=v_1, and equality
is excluded by that identity. Assuming F_vv>=-M on the whole interval
between them,

    c_2-c_1=(v_2-v_1)-[F_v(v_2)-F_v(v_1)]/(2B)
       <=(1+M/(2B))(v_2-v_1).

This proves precisely QLE6. The lower slope is positive for each fixed
classical F on a compact interior source interval, but its constant
depends on an uncontrolled second derivative.

For F=L-M_0(v-v_*)^2, completing the square gives the stated maximizer
v=(Bc+M_0v_*)/(B+M_0) and envelope
L-BM_0|c-v_*|^2/(B+M_0). On the fixed center band
B|c-v_*|^2<L/2, this value is greater than L/2. For large M_0 the
maximizer lies in the region where F is positive and quadratic.
One can smoothly cap F below a fixed negative level while leaving
its nonnegative core unchanged and keeping all modified exterior
values nonpositive. Those exterior values, even before subtracting
the quadratic penalty, cannot compete with the positive core maximum.
Thus the displayed envelope formulas remain exact on that band.

The resulting F has a height bound independent of M_0, whereas its
maximizer-map slope B/(B+M_0) tends to zero. This validates the claimed
degeneration without claiming an actual PDE solution. The author has
correctly removed the stronger, false reading that a genuinely flat
map on an open center interval can arise from an interior maximizer
of a fixed classical F.
