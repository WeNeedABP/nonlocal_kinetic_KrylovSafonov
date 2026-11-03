# Quadratic-shear envelopes: exact receiving defect and critical penalty cost

Date: 3 November 2026. Author: `/root/counterexample`.
Status: exact contact calculation and scoped obstruction to a direct
use of QSH. No full-target estimate or counterexample is claimed.
Abbreviation: QSE.

This probe replaces QSH's exact identity `f(t,x,v)=G(t,x+v odot v)`
by an envelope of an arbitrary original classical solution. The
transport term, the actual receiving slack, and the positive
quadratic-penalty term all survive. Their sizes must not be hidden
inside a putatively uniform source.

## QSE1. Buffered envelopes and actual contacts

Write sigma=2s in (0,2), and M=||f||_infinity>0. Work on a fixed
small spatial box and a time interval compactly contained in the
original classical region. Choose 0<r<=r_0 so every point
`(y-v odot v,v)` with |v|<=r and y in the enlarged spatial box
lies in the original interior. Let A>0 satisfy

    A r^2>8M.                                        (QSE1)

Define the upper and lower envelopes

    G_A^+(t,y)=sup_(|v|<=r)
                  [f(t,y-v odot v,v)-A|v|^2],
    G_A^-(t,y)=inf_(|v|<=r)
                  [f(t,y-v odot v,v)+A|v|^2].         (QSE2)

The comparison at v=0 and boundedness show that every optimizer
has |v|^2<=2M/A<r^2/4. The optimizers are attained by local
classical continuity on a compact buffered set. No continuity of
the actual far exterior is needed.

The inequalities

    G_A^-<=f(t,y,0)<=G_A^+

are immediate, but their gap is not controlled structurally by
M,A alone. For each individual continuous f the gap tends to zero
as A increases, with a modulus that may depend on f. The original
problem requires a uniform quantitative rate, which is not
supplied by this qualitative fact.

Let a smooth upper test phi touch G_A^+ at (t,y), with the usual
past-time contact convention and with the full comparisons at
all retained receiving y arguments available. Let v be an
associated optimizer and x=y-v odot v. The joint contact yields

    grad_x f=grad_y phi,
    partial_(v_j) f=2v_j(partial_(y_j) phi+A),
    T f>=partial_t phi+v.grad_y phi.                 (QSE3)

For an interior-in-time smooth contact the last inequality is an
equality; at a past-time upper contact its displayed direction
is the correct one. In particular the physical transport has
not disappeared merely because the variable y contains v^2.

## QSE2. Exact shifted receiving argument and nonnegative residual

For a retained velocity increment |w|<=r/2, the optimizer obeys
|v+w|<r. At the SAME physical source position x, define

    z_v(w)=2v odot w+w odot w,
    y'=y+z_v(w)=x+(v+w) odot(v+w).                  (QSE4)

The envelope and upper-contact inequalities give

    f(t,x,v+w)-f(t,x,v)
       <=phi(t,y+z_v(w))-phi(t,y)
                       +A(2v.w+|w|^2).

Define the actual slack

    R_+(w)=phi(t,y+z_v(w))-phi(t,y)
          +A(2v.w+|w|^2)
          -[f(t,x,v+w)-f(t,x,v)]>=0.               (QSE5)

The first-derivative identity QSE3 proves R_+(w)=O(|w|^2)
near zero for this fixed contact. Thus its integral is finite for
every sigma<2. The bound is individual, not structural. This is
the exact analogue of the actual receiving slack retained in
the inherited logarithmic envelope QLE, with a different shear.

To apply the original essential source norm at this contact,
first truncate its true velocity marks to |w|<=r/2. The discarded
tail has absolute action at most C_(d,sigma)Lambda M r^(-sigma).
The resulting inner paired extremals and T f are continuous by
local classical regularity. Their a.e. inequalities therefore
extend to this source. Project T f onto its inner extremal
interval to obtain an admissible even inner row K_* and a
pointwise error h_* satisfying

    |h_*|<=H+C_(d,sigma)Lambda M r^(-sigma)=:H_r.

This is an auxiliary pointwise row extracted from the original
equation, not a claim about the value of an arbitrary h
representative on a null contact set. Its bounds are the exact
original stable bounds on the retained ball.

Integrating QSE5 with this row and using its increment evenness
to cancel the term 2A v.w gives the full upper-contact inequality

    phi_t+v.grad_y phi
       <= integral_(|w|<=r/2)
                    [phi(y+z_v(w))-phi(y)]K_*(w)dw
          +A integral_(|w|<=r/2)|w|^2 K_*(w)dw
          -integral_(|w|<=r/2)R_+(w)K_*(w)dw+H_r.   (QSE6)

All signed first-order integrals have their paired-even meaning.
The separate nonnegative residual is absolutely integrable. A
hybrid receiving test equal to the envelope outside a local test
neighborhood gives the usual nonlocal interpretation; QSE6 only
asserts a contact at which the stated receiving comparisons hold.

For a lower test to G_A^- at its own optimizer v, the identities
instead read

    grad_x f=grad_y phi,
    partial_(v_j)f=2v_j(partial_(y_j)phi-A),
    T f<=phi_t+v.grad_y phi.

The nonnegative lower slack is

    R_-(w)=[f(t,x,v+w)-f(t,x,v)]
            -[phi(y+z_v(w))-phi(y)]
            +A(2v.w+|w|^2)>=0.

Its exact inequality is

    phi_t+v.grad_y phi
       >=integral_(|w|<=r/2)[phi(y+z_v(w))-phi(y)]K_*(w)dw
          -A integral_(|w|<=r/2)|w|^2K_*(w)dw
          +integral_(|w|<=r/2)R_-(w)K_*(w)dw-H_r.     (QSE7)

The upper and lower contact rows, optimizers, receiving shifts,
and envelopes may all differ. QSE6--7 are not a two-sided
equation for one common reduced function.

## QSE3. The penalty is at the critical reduced jump scale

The explicit positive term in QSE6 has exact stable bounds

    [lambda |S^(d-1)|/(2-sigma)] A(r/2)^(2-sigma)
       <= A integral_(|w|<=r/2)|w|^2K_*(w)dw
       <=[Lambda |S^(d-1)|/(2-sigma)] A(r/2)^(2-sigma).
                                                          (QSE8)

Discarding the favorable nonnegative receiving slack therefore
leaves an effective error bounded by

    H+C_(d,sigma)Lambda
                          [M r^(-sigma)+A r^(2-sigma)]. (QSE9)

Its two contributions are respectively the TRUE discarded tail
and the explicit convex-penalty drift; they have not been counted
as a structural constant independent of the envelope parameter.
Take, for example, `r^2=16M/A`, after A is large enough that
r<=r_0. Both terms then have order

    M^(1-sigma/2) A^(sigma/2).                       (QSE10)

Optimizing the same two-power expression over r, including the
pinning constraint QSE1, gives the same order, with constants
depending only on sigma. If delta=M/A is regarded as the reduced
spatial pinning scale, QSE10 is precisely

    M delta^(-sigma/2).

QSH's reduced jump rate at a spatial gap delta has the same
order. Thus simple pinning supplies no vanishing error and no
small Hölder-exponent factor that could be absorbed by QSH's
reset gain. This is a quantitative limitation of the operation
of discarding R_+, not an impossibility theorem for a proof
that estimates the actual R_+ more effectively.

There is an elementary check that this slack cannot be forgotten:
if f is identically zero and the upper test is phi=0, the actual
optimizer is v=0 and `R_+(w)=A|w|^2`. The entire positive
penalty integral then cancels EXACTLY. The apparent large forcing
in QSE9 is introduced only by the relaxation. This example is
not an irregular solution and gives no lower bound on the true h.

## QSE4. A small nonzero optimizer is not the QSH jump base

At v=0, QSE4 reduces to w -> w odot w and gives QSH's positive-
orthant finite-variation base. At every nonzero v it contains a
linear small-mark component. Choose j with v_j!=0 and restrict
to a cone |w_j|>=c|w| and |w|<c|v_j|. On that cone

    |z_v(w)|_1>=|2v_j w_j+w_j^2|>=c|v_j||w|.

The stable lower bound therefore implies

    integral_(|w|<epsilon)|z_v(w)|_1 K_*(w)dw=infinity
                                              when sigma>=1,

for every positive epsilon sufficiently small. The divergence is
logarithmic when sigma=1. The original EVEN compensation still
defines the paired operator, but the reduced measure no longer
has the finite first moment used in QSH's independent-residual
power estimate. Making v small does not make this infinite
first moment finite. For sigma<1 the moment is finite, but the
base remains optimizer-dependent and has both signed linear and
quadratic components; it is not the fixed QSH base.

## QSE5. Exact remaining obligations

A continuation through these envelopes must quantitatively retain
the actual receiving slack, account for the surviving transport
`v.grad_y phi`, and connect the two DIFFERENT envelopes or prove
a one-sided argument that needs no such connection. For sigma>=1
it must also handle the compensated linear small-mark component
at nonzero contacts. None of these obligations follows from the
bound |v|<=sqrt(2M/A).

The inherited source QLE is
`research/2026-11-01-window/direct_quadratic_log_envelope_exact_constraint.md`,
recovery Git blob `b2a9610e7469c25ea8962fbb8cd020fe338aaf1d`.
Its same-potential residual and mixed Hamiltonian warning were
read in full before this calculation. The coupled finite-refresh
relaxation in
`direct_coupled_bump_control_obstruction.md`, frozen
`51a1351b82042e7fd63914e22200ba1cba50e6c4`, was also read; no
arbitrary bounded transport-control replacement is made here.
Both imports were materialized byte-exactly and their Git hashes
verified.

QSE does not repeat or evade the inherited impossibility of a
universal homogeneous nonpositive kinetic coupling cost. It tests
a solution-dependent analytic reduction and records exactly why
the already proved proper-class QSH theorem cannot simply be
applied to its relaxed contact inequality. The full target
remains unresolved.
