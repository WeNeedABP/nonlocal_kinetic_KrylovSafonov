# A local positive threshold current for every full stable order

Date: 3 November 2026. Author: `/root`.
Status: auxiliary derivation; independent audit requested.
The vertical flux is renormalized on a FIXED compact threshold strip.
Every resulting threshold face is retained. This is not a convex
moment-chart theorem for sigma<=1 and not a target resolution.

## RHF1. Actual full-row scope and the missing global hinge

Let 0<sigma<2 and consider one scalar position/velocity actual law,
with X'=V and a predictable increment-even original row

    0<=K(t,x,v,w)<=Lambda |w|^(−1−sigma), w!=0.        (RHF1)

All original small and large marks are retained. Allow also a finite
number in expectation of distinguished jumps, whose pre/post marks
are kept. The residual ordinary row is even with the same upper
bound; this includes GSL/GSC's K-j_A before its one forced source
and K after it, and LMT's one-distinguished-source representation.
No Markov property or global first velocity/position moment is needed
for the local current statement. Paths have finite-valued cadlag
velocities on a finite horizon and continuous X with X'=V.

Write nu_t for the positive finite phase law (constant finite mass M
is harmless). In the ORIGINAL-row formulation suppose

    (partial_t+v partial_x)nu=L_K^*nu+Q,              (RHF2)

where Q is a finite signed phase source on the retained slab. The
unmodified original law has Q=0. The actual finite-annular source
tilts have the explicitly retained Q from their own proofs. If the
residual row is K-j_A, its missing finite channel is included in Q;
it is not silently omitted from RHF2.

For sigma<=1, L_K(a-v)_+ usually diverges at infinity. Therefore the
full-tail vertical hinge flux used in bounded-jump TNC/RCC cannot be
copied unchanged. The following subtraction fixes its local threshold
primitive while retaining its exact threshold derivative.

## RHF2. Local first velocity flux without a global velocity moment

Take a smooth bounded odd nondecreasing chi, equal to zero on
[−1/2,1/2] and to sign(v) for |v|>=1. Increment evenness gives

    |L_K chi(v)|<=C_sigma Lambda.                    (RHF3)

For a nonnegative compact smooth spatial phi let
F(x)=integral_(−infinity)^x phi, so 0<=F<=||phi||_1.
At localized stops the product formula for F(X)chi(V) has transport
term phi(X)V chi(V), residual drift F L_K chi, and the TRUE finite
distinguished-jump terms F(X_tau)Delta chi(V_tau). The endpoint
product is bounded by ||phi||_1. Taking expectation and then using
Fatou on the nonnegative transport term gives

    E integral_s^b phi(X_t)|V_t|1_(|V_t|>=1)dt
       <=||phi||_1[2+C_sigma Lambda(b-s)+2 E N_extra]. (RHF4)

This proves integrability rather than presuming it in Ito. The
ordinary compensated bounded-test martingale is handled by its
usual localizing sequence; all endpoint products stay bounded.
The small-velocity part is at most (b-s)M on every spatial set.
Consequently

    integral_s^b integral_(x in A) |v|nu_t(dx,dv)dt
       <=M(b-s)+C M |A|[1+Lambda(b-s)+E N_extra]       (RHF5)

for bounded spatial Borel A. In particular j=integral v nu is a
locally finite spacetime signed measure. This is the inherited
bounded-primitive GCO/VCW mechanism, used here in its no-global-
moment scope, not a new joint-spacetime occupation theorem.

High-velocity tails can also be removed legitimately. Replace chi
by chi(v/R), whose generator is at most C Lambda R^(−sigma).
Its endpoint is supported on a velocity excursion above R/2. The
ordinary upper-row maximal estimate bounds that event by the initial
velocity tail plus C Lambda(b-s)R^(−sigma), after separating the
finite extra increments. Their contribution is bounded by

    C E sum_extra min(1,|Delta V|/R).

For each fixed actual law this tends to zero by dominated convergence
against its integrable extra count. For the one bounded annular jump
it is O(1/R). Thus the local |v|-weighted tail tends to zero, and
uniformly for a family with tight initial velocities and the stated
uniform extra-count/mark control. One may instead use the direct
VCW tail argument in its bounded-initial-velocity scope. No global
first moment is deduced from these local estimates.

## RHF3. A nonnegative renormalized primitive on |a|<L

Fix L>0. For a in (−L,L), v in R, put

    r=|a-v|,       R_v=|v|+L,
    W_L(a;v)=(1/2)integral
       [(|w|−r)_+−(|w|−R_v)_+] K(t,x,v,w)dw.          (RHF6)

Since r<=R_v, the integrand is nonnegative. For large |w| the
difference is the bounded number R_v-r<=2L, so the large-mark
integral is finite at every stable order. At r=0 the small-mark
singularity can still be infinite for sigma>=1, but it is locally
integrable in a as shown below. Such pointwise infinity on a single
threshold is allowed; the current is a measure in the threshold.

For comparison, the exact stable upper-row integral at r>0 is

    W_L(a;v) <= (Lambda/sigma) integral_r^(R_v) z^(−sigma)dz.
                                                               (RHF7)

For sigma=1 this is Lambda log(R_v/r). For sigma different from one
it is Lambda(R_v^(1−sigma)−r^(1−sigma))/[sigma(1−sigma)], with the
same positive value on either side of one. These expressions are
finite for r>0 and have integrable threshold singularities.

There is a particularly simple uniform mass bound. For a fixed
w>0, integrate the bracket in RHF6 over a in [−L,L]. When w<=2L,
drop its nonnegative subtraction and integrate the full triangular
tent: the result is at most w^2. For w>2L use the pointwise bound
2L, giving at most 4L^2. Evenness and Tonelli therefore yield

    sup_v integral_(−L)^L W_L(a;v)da
       <=Lambda integral_0^infinity min(w^2,4L^2)w^(−1−sigma)dw
       =Lambda(2L)^(2−sigma)
                           [1/(2−sigma)+1/sigma].     (RHF8)

This finite constant has no artificial singularity at sigma=1.
It bounds the COMPLETE original tail, not a tail-deleted process.

## RHF4. Its threshold derivative is exactly the original generator

The subtraction in RHF6 is independent of a. To see the derivative
rigorously, let psi in C_c^infinity((−L,L)) and define

    F_psi(v)=integral psi(a)1_(v<a)da.

This is a bounded smooth velocity function, constant below −L and
zero above L, with compactly supported derivatives. For each finite
increment cutoff, evenness and

    delta_w^2 (a-v)_+ = (|w|−|a-v|)_+

give, after integrating by parts in a,

    integral psi'(a) W_L(a;v)da = −L_K F_psi(v).       (RHF9)

The subtracted term vanishes because integral psi'=0. RHF8 gives
the needed absolute domination on the left when the increment
cutoff is removed. On the right the even second difference of
F_psi is bounded by C_psi min(|w|^2,1), so dominated convergence
uses the full original stable row at every sigma. Thus RHF9 is an
identity for the actual full generator, not a formal difference of
two infinite hinge values.

Let

    Z_L(dt,dx,da)=integral W_L(a;v)nu_t(dx,dv)dt da,
    rho_<a=integral 1_(v<a)nu_t(dx,dv)dt,
    j_<a=integral v 1_(v<a)nu_t(dx,dv)dt.

The horizontal flux is locally finite by RHF5. The vertical measure
is nonnegative and satisfies the BASE bound

    integral_(−L)^L Z_L(dt,dx,da)<=C_(L,sigma)rho(dt,dx). (RHF10)

Test RHF2 with a compact smooth physical base test times F_psi.
Its transport term is integrable by RHF5, and its velocity generator
is bounded by the preceding second-difference estimate. RHF9 gives
the local normal-current identity

    T_L=(rho_<a,j_<a,−Z_L),
    div T_L=Q(v<a)da                 on |a|<L.          (RHF11)

Every original phase source mark can be retained through the same
joint construction. No separate finite-variation assertion for
partial_a Z_L is needed. The full current has finite local mass and
finite actual boundary on compact physical/threshold sets.

## RHF5. Exact cutoff faces and the meaning of this gauge

For a compact smooth threshold cutoff theta supported in (−L,L),

    div(theta T_L)=theta Q(v<a)da−theta'(a)Z_L.         (RHF12)

The second term is retained with its actual sign and measure. Physical
time cutoffs contribute their rho_<a term; physical space cutoffs
contribute their j_<a term, paid by RHF5. Actual endpoint time faces
are finite because their time component is a cumulative probability
measure. Sharp interior threshold restrictions may be used at levels
with finite normal slices; no finite trace at EVERY chosen threshold
is assumed from an integrated bound alone.

Changing L changes the current by a pure vertical measure constant
in a on a common interior strip. It has zero interior divergence, but
its threshold-cutoff faces need not vanish. Hence the construction
does not furnish a globally positive threshold flux on the entire
line for sigma<=1, nor may currents with two different gauges be
interchanged after deleting their boundary terms. Its nonnegative
local vertical direction is a legal local primitive choice, not an
extra convexity conclusion for the original infinite hinge.

For sigma>1 FRC's unrenormalized full-tail hinge is already finite
locally in threshold. RHF then subtracts its nonnegative value at
distance |v|+L, an a-independent term. FRC and RHF have the same
interior divergence and their explicitly different threshold faces.

## RHF6. Application and remaining analytic interface

The path-density and distinguished-source portions of LMT/PCT use
only a genuine finite annular count, and so make sense for all
0<sigma<2 without global first moments. Their raw convex-moment
conclusion must NOT be imported at sigma<=1. RHF nevertheless gives
their exact ORIGINAL-row local threshold current whenever their
finite phase source is retained. The original row plus at most one
distinguished event pays RHF4. GSL/GSC's selected first-event law has
the same local flux property, with its residual K-j_A and its true
source/terminal faces.

For 1<sigma<2, FRC supplies the raw moment chart and FWS the stated
uniform Sobolev short-slab refinement. For sigma<=1, RHF by itself
does NOT supply a finite convex moment Hessian, a Lipschitz compact
entropy potential in such a chart, a born-current positive subcurrent,
or a controlled limiting entropy-work product. A finite physical
normal current and a locally downward vertical gauge are insufficient
to infer those assertions. The whole-graph and original-source
conditions of any later argument must still be established or
retained as explicit auxiliary premises.

The unrestricted Holder estimate remains unresolved. This note
removes the global-hinge divergence obstruction from a LOCAL full-
tail threshold-current formulation, while recording its exact new
threshold faces and the still-missing moment/entropy chart.

## RHF7. All physical dimensions and a directional threshold

The local current conclusion extends to the target's arbitrary
dimension d, with all d position coordinates active. Fix a unit
velocity direction e. The upper bound on the projected increment
row is

    int_(e-perp) K(t,x,v,z e+w_perp)dw_perp
                       <=C_(d,sigma)Lambda |z|^(−1−sigma).

It remains even after the perpendicular integration. Define the
threshold by v dot e<a, and replace |w|, |a−v|, |v|+L in RHF6 by
|w dot e|, |a−v dot e|, |v dot e|+L. All positivity, generator and
threshold mass calculations then apply with C_(d,sigma)Lambda.
No angular continuity or source--receiver symmetry is needed.

Each component of the full spatial flux is locally integrable: apply
RHF4 to (X_k,V_k) with a fixed coordinate interval containing the
projection of the retained spatial box, then sum over k. This uses
only scalar time-collapsed tests and does not assert a d-dimensional
occupation density. The resulting current in (t,x,a) in R^(d+2) is

    T_(L,e)=(rho_(v dot e<a),
             integral v 1_(v dot e<a)nu_t(dv)dt,
             −Z_(L,e)),
    div T_(L,e)=Q(v dot e<a)da.                       (RHF13)

The middle component is the ENTIRE d-vector physical transport flux.
Testing with F_psi(v dot e) proves the identity, retaining all other
velocity components as original conditional marks. Its local normal
mass, negative vertical sign, smooth threshold faces and true time
faces have exactly the preceding scope. This all-dimensional local
threshold-current statement does not supply an all-dimensional
convex rank chart or any missing source/communication estimate.

## Provenance

- GCO/VCW: bounded-primitive spatial flux and actual upper-row tests.
- TNC/FPE: distributional threshold-current identity and original
  source convention in their stated bounded-jump scope.
- RCC/FRC: normal-current endpoint bookkeeping and, only when its
  extra moment assumptions are paid, the conservative moment chart.
- LMT/PCT/GSL/GSC: actual finite-source histories and true postvalues.

The renormalized kernel, uniform tent integral, and full-generator
distributional verification are derived explicitly above. No claim
about a new heat kernel, detailed balance or unrestricted regularity
is used.
