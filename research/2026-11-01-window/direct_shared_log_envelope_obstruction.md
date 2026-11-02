# Shared log data: strict reference overlap but no universal supersolution majorant

Date: 2026-11-02. Author: `/root/direct_route/audit_ock`.
Status: exact global reference-semigroup obstruction. No HPS premise,
rough-law density assertion, or unpaid local boundary is used.

## SLE1. The common initial-data class and its pointwise envelope

Fix 0<delta<1 and B=log(1/delta). For a SINGLE smooth bounded phase
function f with -1<=f<=1, let

    J_f(z0,z1)=-log(1-f(z0)+delta)-log(1+f(z1)+delta).

At every off-diagonal pair z0!=z1, one can choose such a smooth f
with f(z0)=1 and f(z1)=-1. Therefore its exact pointwise envelope is

    E(z0,z1):=sup_f J_f(z0,z1)
       =2B,                                  z0!=z1,
       =B-log(2+delta),                       z0=z1. (SLE1)

The diagonal formula follows from
`(1-f+delta)(1+f+delta)>=delta(2+delta)` and is attained at f=+1 or
f=-1. Thus the shared-function restriction is substantial on the
diagonal but does not lower the universal pointwise bound anywhere
else. This statement already uses globally smooth shared f.

## SLE2. A universal upper supersolution cannot use the diagonal cap

Let S_t be the semigroup of two INDEPENDENT constant kinetic stable
processes on full phase space. At every positive time each physical
phase law has a density. Hence their joint law assigns probability
zero to the phase diagonal, regardless of its starting pair. It follows
exactly that

    S_t E=2B,                         t>0.          (SLE2)

Suppose a data-independent barrier P is a global supersolution for
this constant pair semigroup, in a class admitting the ordinary
semigroup comparison, and its initial lower trace dominates J_f for
EVERY smooth f above. Equivalently it dominates E. Then

    P(t,.)>=S_t E=2B.                              (SLE3)

One may formulate the premise directly as semigroup super-mean
inequalities, avoiding any differentiability issue at the initial
diagonal. A classical bounded-below supersolution with the stated
initial trace is sufficient. Thus such a universal supersolution
cannot decrease to a strict fraction of the height 2B.

Only zero mass on the diagonal at a FIXED positive time is used.
No assertion about ever hitting that set is required. This is a
global statement, so no initial/lateral boundary datum is omitted.

## SLE3. The shared-data semigroup envelope is explicit and is a subsolution

For a fixed starting pair, let p_0,p_1 be the two physical phase
densities at time t, and let
`theta=integral min(p_0,p_1)`. Define

    H_t(z0,z1)=sup_f S_t J_f(z0,z1).

The exact value is

    H_t=(2-theta)B-theta log(2+delta).               (SLE4)

Indeed, at each receiving phase z, maximize
`-p_0(z)log(1-f+delta)-p_1(z)log(1+f+delta)` over -1<=f<=1.
It is convex in f, so an endpoint is optimal. Choose f=1 when
p_0>=p_1 and f=-1 otherwise. The resulting integrand is
`max(p_0,p_1)B-min(p_0,p_1)log(2+delta)`, proving SLE4.
The same supremum is obtained over smooth bounded f: approximate this
measurable endpoint choice in the finite weighted measure
`(p_0+p_1)dz`. At fixed delta the logarithmic integrands are uniformly
Lipschitz in f, so the corresponding integrals converge.

Constant kinetic kernels overlap strictly, uniformly on the buffered
rescaled compact sets specified in CTO. Hence H_t has a strict
height gain there. Nevertheless it has the SUBsolution semigroup sign:

    H_(t+s)=sup_f S_s S_t J_f <= S_s(sup_f S_t J_f)=S_s H_t. (SLE5)

This exact order statement needs no differentiability of the supremum.
It also explains the strict noncommutation

    sup_f S_t J_f < S_t(sup_f J_f)=2B

where theta>0. Replacing a fixed shared-data evolution by its supremum
therefore does not yield a usable upper supersolution. The same-f
information is present in SLE4, but is not preserved by taking the
pointwise universal initial envelope before comparison.

## SLE4. Exact sign of the finite-clock zero-jump replacement

Let a finite-rate reference generator be

    A=D+r(J-I),

where D generates free transport, r>0 is constant, and J is a positive
probability jump operator. Let S_t be its full semigroup and
`Z_t=e^(-rt)U_t` its zero-jump free-transport branch. Then

    (partial_t-A)Z_t g=-r J Z_t g.

For initial data g<=L, replacing only that zero-jump branch by the
constant upper value produces

    M_t=S_t g+Z_t(L-g).

Its initial value is L and it is a pointwise majorant of S_t g, but

    (partial_t-A)M_t=-r J Z_t(L-g)<=0.              (SLE6)

It is a SUBsolution, not the required upper supersolution. No
commutation between transport and J was assumed. For the especially
simple test g=0, the replacement is `M_t=L exp(-rt)`, whereas the
constant solution with initial data L stays L. This explicitly rules
out using M_t as a general comparison upper barrier.

## SLE5. What remains possible

The obstruction concerns a data-independent supersolution majorant
for this constant independent reference semigroup. It does not
refute an f-dependent comparison that keeps the complementary data
through its evolution, a coalescing coupling with a different
generator, a nonlinear contact argument, or an estimate with an
explicitly paid error. It also does not refute the target Holder
estimate.

A successful CTO initial-layer repair must exploit shared-pair
structure DURING the actual comparison. Using the common f only
afterward to estimate the reference terminal average, or changing
the unsmoothed branch without checking its equation, does not suffice.
