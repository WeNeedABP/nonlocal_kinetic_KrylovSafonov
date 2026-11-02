# The exact common-potential constraint of a quadratic log envelope

Date: 2026-11-02. Author: `/root/direct_route`.
Status: exact contact identity and remaining interface. No arbitrary
bounded transport-control replacement is made in this note.

## QLE1. Envelope geometry

Let U=u+delta>0, F=-log U, and fix B>0. Define, at the SAME physical
time and position,

    g(t,x,c)=sup_v {F(t,x,v)-B|v-c|^2}.                         (QLE1)

For bounded F the supremum is attained, and each maximizer satisfies
|v-c|^2<=osc(F)/B. Taking c in a buffered velocity set and B sufficiently
large relative to osc(F) therefore keeps the maximizer inside the
original PDE source domain. This placement must be checked before
using the equation at v.

The function g+B|c|^2 is convex in c, since it is a supremum of affine
functions. At a differentiability point of g every maximizer has the
same value

    v=c+(1/(2B))grad_c g.                                     (QLE2)

Thus the apparent transport error is a gradient of THIS SAME envelope.
In one dimension the map c->v is nondecreasing; distributionally
partial_c(v-c)>=-1. Flat pieces are permitted. This condition is
stronger than a mere bound on |v-c|, but does not supply a strictly
positive velocity slope.

## QLE2. Exact upper-contact equation with its nonnegative residual

Let a smooth upper test phi touch g at a spacetime/center contact,
with the usual backward-time derivative sign and with the full
receiving comparisons available. At the associated maximizing v,
the joint contact for F-B|v-c|^2-phi gives

    v=c+grad_c phi/(2B),   grad_v F=grad_c phi,
    T_v F>=partial_t phi+v.grad_x phi.                         (QLE3)

Translate the receiving velocity and center TOGETHER by w. The
quadratic penalty is unchanged, so

    F(t,x,v+w)-F(t,x,v)<=phi(t,x,c+w)-phi(t,x,c).

Define

    R(w)=exp(F(v)-F(v+w))-exp(phi(c)-phi(c+w))>=0.

The equal first derivatives in QLE3 imply R(w)=O(|w|^2) near zero.
Use bounded receiving tests or the ordinary nonlocal tail convention
so the displayed integrals are finite. Then the original logarithmic
equation gives the exact inequality

    partial_t phi+c.grad_x phi
       +(1/(2B))grad_c phi.grad_x phi
       <= integral[1-exp(phi(c)-phi(c+w))]K_(t,x,v)(w)dw
                       - integral R(w)K_(t,x,v)(w)dw-h/U.      (QLE4)

The integrals have their paired-even interpretation. The row is the
actual admissible row at the contact velocity v; it is neither
averaged over maximizers nor frozen at c. The nonnegative residual
is retained explicitly. It cannot in general be recovered from g
alone, because it compares the actual receiving F with its envelope.

## QLE3. What a successful continuation must retain

For complementary deficits, both envelopes come from the same f, and
their actual receiving values obey U_0+U_1=2+2delta at a common physical
base. QLE4 keeps two potentially useful constraints lost in CBH's
arbitrary-control relaxation: the common-potential mixed Hamiltonian
and the actual nonnegative receiving residual.

Monotonicity in c alone does not settle the problem. In the running
control countertest a frozen target can give v independent of the
current center, so partial_c(v-c)=-1; this saturates rather than
violates QLE1's semiconvexity. Locally its center dependence could
have the algebraic form -B c^2+2B v_target(t,x)c+g_0(t,x).
What remains unpaid is compatibility with the SAME F's time/spatial
derivatives, its actual PDE, and its complementary receiving values.

At a same-x contact of a sum of two envelopes, knowing only the sum
of their spatial derivatives does not determine the sum of their
two mixed Hamiltonians. Doubling the physical positions restores
separate test gradients but reintroduces the initial/meeting-face
obligations isolated in LVR/CLO/SLM. No signed estimate for that
mixed term or a complete oscillation reduction is established here.
