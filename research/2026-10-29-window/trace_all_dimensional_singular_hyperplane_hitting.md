# Every-dimensional lift of the actual singular hyperplane trace

Date: 2026-10-29. Author: `/root/receiver_trace`, from the lifting
argument proposed by `/root`.
Status: author checked, independent audit requested.
Exact input: `trace_all_orders_singular_line_hitting.md`,
`4c695d135f9940f65d825d140fac0874a66daa90` (ASH), with full audit
`coupling_audit_all_orders_singular_line_hitting.md`,
`b73ca06882edd2d8d7b2f0d39db9636fb2599394`.

## AHL1. Statement

For every dimension `d>=1`, every `0<sigma<2`, and every prescribed
`0<lambda<Lambda`, there is one Borel increment-even state kernel
between those full d-dimensional stable bounds, and a conservative
actual kinetic law from a smooth compact independent phase-product
initial density, with a nonzero singular nonatomic first-hit-time
component on the fixed hyperplane `{x_1=H}`. The normal velocity stays bounded and strictly positive:
more precisely `0<v_-<=V^1<=v_+` through the hit on the
carrying event.

The common absolute-time null carrier persists after every stopping-
time birth in the prescribed normal-position/normal-velocity inner
box, for ANY actual solution of this kernel. A literal first original
fresh receiver in full velocity space can be chosen with positive
mass and the exact product receiver law. The conditional elapsed-age
carrier after observing birth time `s` is the same null translate
`A_H-s` as in ASH.

This is still a deterministic-hyperplane trace. It is not a crossing
theorem for two independent actual populations or a classical Holder
counterexample.

## AHL2. Exact marginal stable normalization

For `d>1`, put

    C_(d,sigma)=int_(R^(d-1))
                  (1+|u|^2)^(-(d+sigma)/2)du,

and set `C_(1,sigma)=1`. This number is finite and strictly positive.
Choose ASH's one-dimensional row `k1(t,x1,v1,w1)` using the prescribed
one-dimensional bounds

    C_(d,sigma) lambda,       C_(d,sigma) Lambda.

Define the full multiplier

    k(t,x,v,w)=k1(t,x1,v1,w1)/C_(d,sigma).              (AHL2.1)

Its bounds are exactly `[lambda,Lambda]`, and reflection of all
components of `w` preserves it because `k1` is even in `w1`.
Assign the harmless baseline value on the plane `w1=0` if needed.

For every `w1!=0`, direct scaling gives

    int_(R^(d-1)) (w1^2+|w_perp|^2)^(-(d+sigma)/2)dw_perp
                   =C_(d,sigma)|w1|^(-1-sigma).

Therefore the projected jump compensator of `V^1` is EXACTLY

    k1(t,X^1,V^1,w1)|w1|^(-1-sigma)dw1 dt.             (AHL2.2)

The projection of the full symmetric-truncation drift remains zero.
Changing from the full-ball to the one-dimensional symmetric
truncation produces an integrable odd difference, whose integral is
zero by increment reflection. The full-law continuous velocity
martingale is absent, so it is absent in the projection as well.
The pathwise identity is `dX^1=V^1 dt`.

Thus every full actual solution projects to an actual solution of
the SAME one-dimensional state kernel, in the full retained past
filtration. ASH's universal restart conclusion applies directly;
no independence from the other coordinates is required.

## AHL3. Actual existence: pay slab tails, not a radial shell rate

One can construct the full state-kernel law directly as in ASH3.
Replace only `|w|<=delta_n` by the full constant lower multiplier
`lambda`. The remainder is nonnegative and has finite proposal
intensity, so additive d-dimensional stable interlacing constructs
the approximants from every initial law. Their cutoff test-generator
error is `C_f delta_n^(2-sigma)`.

For phase continuity of the limiting prescribed generator, a fixed
head of the lifted one-dimensional shells is continuous away from
the same countable set of hyperplanes

    D={x1=H+l tau_j:j>=1,l in Z}.

Fine lifted shells constrain `|w1|`, not the full radial mark. On
the fixed normal-velocity cutoff support, their union satisfies
`|w1|<=C/M_(J+1)`. The absolute total tail multiplier is uniformly
bounded. Hence for a compact smooth test,

    sup_state |L_tail f|
       <=C_f int_(|w1|<=C/M_(J+1))
              (1 wedge |w|^2)|w|^(-d-sigma)dw ->0.      (AHL3.1)

The weighted full Levy measure is finite and assigns the plane
`w1=0` zero mass, so dominated convergence proves the limit.
No `M_j^(sigma-2)` radial-rate claim is made in dimension greater
than one; such a claim would ignore the unbounded tangential marks.

Original controlled-law compactness yields a preliminary actual
stable limit. PTC applied to the velocity projection gives zero
time occupation of `V^1=0`. The absolutely continuous path `X^1`
has derivative zero almost everywhere on each level set, so every
plane in `D` has zero occupation. This pays passage through the
remaining fixed-head generator discontinuities. The limit has the
ONE full state kernel AHL2.1. Increasing-horizon diagonal compactness
gives a conservative all-time law, with the original full stable
bounds and no added continuous velocity covariance.

Choose the initial law to be a smooth compact product of position
and velocity densities, with their first-coordinate marginals in
ASH's inner box. The other coordinate factors can be any smooth
compact probabilities. Projection, AHL2.2, and ASH now supply the
singular nonatomic hyperplane hit component of positive mass.

## AHL4. A full receiving-velocity product channel

Let `rho0(v')` be a smooth compact probability density in `R^d`,
for example a product of coordinate densities, with its first
coordinate supported inside the ASH inner cone. Choose smooth
compact father cutoffs `chi_x,chi_v`, with the normal-position
cutoff supported in `(H/4,H/2)`. If `D0` bounds the full Euclidean
parent-to-receiver distances on their supports, select `q>0` with

    q ||rho0|| infinity D0^(d+sigma)<=lambda.

Then

    q chi_x(X_t)chi_v(V_(t-))rho0(v')dv'

is a dominated mark channel of the ORIGINAL full d-dimensional
kernel. Its first marked jump has the exact receiver density
`rho0`, independently of its recorded prebirth history, by the
factorized first-count compensator. The physical paths and their
future compensator are unchanged.

Start the smooth initial product inside cutoff plateaus. The
d-dimensional stable maximal bound and the position increment
bound give a positive first-birth mass in a short fixed window,
exactly as ULC5. Its normal coordinates meet ASH's restart box.
Consequently the first subsequent hyperplane hit before normal-
velocity exit has a positive singular nonatomic absolute-time
component; its conditional age given the recorded birth clock
has the null translate carrier. Extra tangential coordinates and
past tags may remain in the filtration throughout.

No assertion is made after replacing the fixed hyperplane by an
independent kinetic population. That independent-generator-sum
interface and the original small-energy classical target remain
separate and unresolved.
