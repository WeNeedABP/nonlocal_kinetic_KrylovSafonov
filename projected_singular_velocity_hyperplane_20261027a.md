# Singular projected occupation forces an affine conditional velocity constraint

Date: 2026-10-27. Author: `/root/actual_evolution`.
Status: complete auxiliary candidate, using the explicitly sourced matrix-measure
structure theorem below; independent reconstruction requested. No projected
absolute-continuity theorem or target resolution is claimed without the extra
conditional nonflatness premise stated in PSH4.

This arose while testing an Alberti-representation route to exclude LSP's
measurable spatial label. The proof below avoids an unproved promotion of
post-reset tangent directions to occupation directions. It gives a precise
necessary condition on any singular projected component instead.

## PSH1. Actual-law setting and statement

Let (X_t,V_t), 0<=t<=T<infinity, be an existing conservative kinetic
semimartingale with X'=V, no continuous velocity martingale and zero drift
under symmetric truncation. Its predictable even jump density obeys

    0<=K_t(w)<=Lambda |w|^(-d-sigma),    0<sigma<2.                (PSH1.1)

It may depend on the whole past. A lower ellipticity bound is not needed for
this auxiliary conclusion. Let tau<=T be any stopping time; the actual stopped
endpoint, including a velocity overshoot, is retained. Define the finite phase
occupation and its physical-time-retaining spatial projection by

    rho(dt,dx,dv)=E[1_{t<tau} delta_(X_t,V_t)(dx,dv)]dt,
    mu(dt,dx)=integral rho(dt,dx,dv).

Disintegrate rho as

    rho(dt,dx,dv)=mu(dt,dx) pi_(t,x)(dv),                         (PSH1.2)

where pi_(t,x) is a probability measure for mu-almost every (t,x). Write
mu=mu_ac+mu_s for its Lebesgue decomposition relative to dt dx.

Then for mu_s-almost every (t,x), pi_(t,x) is supported in a proper affine
velocity hyperplane: there are a measurable unit vector n(t,x) and finite
measurable c(t,x) such that

    pi_(t,x){v:n(t,x).v=c(t,x)}=1.                              (PSH1.3)

In dimension d=1, this says that the conditional velocity is a SINGLE
point on the singular projected part:

    pi_(t,x)=delta_(b(t,x)) for mu_s-almost every (t,x).         (PSH1.4)

No first or second unweighted velocity moment is assumed. The same conclusion
holds after adding any finite-rate receiving reset generator whose total
rate is bounded on the interval, in particular FGR's fixed-rate Gaussian
resets. The additional operator need not be even; its bounded-test contribution
is finite and is included in PSH2.

## PSH2. A bounded weighted moment matrix has measure-valued row divergence

Put m=d+1, a(v)=(1,v) in R^m, and choose w(v)=exp(-|v|^2)>0. Define the
symmetric positive matrix-valued measure

    M(dt,dx)=integral w(v) a(v) tensor a(v) rho(dt,dx,dv)
            =A(t,x) mu(dt,dx),
    A(t,x)=integral w(v) a(v) tensor a(v) pi_(t,x)(dv).           (PSH2.1)

Every matrix entry is bounded in absolute value by a constant times mu,
because w(v)(1+|v|^2) is bounded. Thus M has finite total variation even
when the actual velocity law has no first moment.

For j=0,...,d let

    f_j(v)=w(v)a_j(v).

The jth row of M is the spacetime vector current

    J_j=E integral_0^tau f_j(V_t)(1,V_t)
                                      delta_(t,X_t) dt.         (PSH2.2)

Both f_j and its first two derivatives are bounded; v f_j is bounded as well.
The actual even jump generator applied to f_j is uniformly bounded:

    |L_(K_t) f_j(v)|
       <=C Lambda (||D^2 f_j||_infinity+||f_j||_infinity).        (PSH2.3)

Indeed the centered second difference pays |w|<=1 with its second power,
and boundedness pays |w|>1 with its finite stable tail. Both radial integrals
are finite for 0<sigma<2. A finite reset of rate at most q contributes at
most 2q||f_j||_infinity to this bound.

For any smooth compactly supported spacetime test psi, Ito's product formula
and optional stopping give

    E[f_j(V_tau)psi(tau,X_tau)]-E[f_j(V_0)psi(0,X_0)]
       =E integral_0^tau f_j(V_t)(partial_t+V_t.grad_x)psi(t,X_t)dt
          +E integral_0^tau psi(t,X_t)L_(K_t)f_j(V_t)dt,          (PSH2.4)

with the finite-reset term added when present. All terms are integrable:
f_j and V f_j are bounded, and (PSH2.3) pays the generator. The compensated
martingale is a true stopped martingale by the same bounded derivative and
stable second-difference estimates. Equivalently, localize first and use
these bounds to pass to the limit. The spatial coordinate is continuous,
so there is no jump product with psi(t,X_t).

Consequently the distributional row divergence is a finite signed measure,

    div_(t,x) J_j
       =E[f_j(V_0)delta_(0,X_0)]
          -E[f_j(V_tau)delta_(tau,X_tau)]
          +E integral_0^tau L_(K_t)f_j(V_t)delta_(t,X_t)dt.       (PSH2.5)

The signs follow by the definition of distributional divergence. The actual
endpoint is retained; no estimate of an unbounded overshoot is required,
because f_j is bounded. In particular `Div M` is a finite R^m-valued measure.
The reflected convention X'=-V is handled by replacing a(v) with (1,-v).

## PSH3. Apply the verified matrix-measure structure theorem

External input: G. De Philippis and F. Rindler, *On the structure of
 A-free measures and applications*, Annals of Mathematics 184 (2016),
1017--1039. The author checked the primary preprint
[arXiv:1601.06543v2](https://arxiv.org/pdf/1601.06543), Corollary 1.13 on
printed page 5 and its proof on printed page 15, together with Theorem 1.1
and Remark 1.3. The exact consequence used is: an m by m matrix-valued
measure with measure-valued row divergence has singular polar of rank at
most m-1. Its proof uses the row-divergence symbol A(xi)M=2pi i M xi, whose
wave cone is the rank-deficient matrices. This is an external established
theorem, not reproved in this note.

All hypotheses have now been verified for (PSH2.1). Hence

    rank(dM/d|M|)<=m-1=d    at |M|_s-almost every point.          (PSH3.1)

The scalar A_00(t,x)=integral w(v)pi_(t,x)(dv) is strictly positive at
mu-almost every point. Thus ||A(t,x)||>0 there, and the measures |M| and
mu are mutually absolutely continuous. Their singular parts have the same
null sets. Since M=A mu, (PSH3.1) says

    rank A(t,x)<=d for mu_s-almost every (t,x).                  (PSH3.2)

Choose a nonzero vector (s,xi) in the null space of this positive matrix.
Then

    0=(s,xi).A(t,x)(s,xi)
       =integral exp(-|v|^2)|s+xi.v|^2 pi_(t,x)(dv).              (PSH3.3)

The weight is strictly positive. The integral therefore forces
`s+xi.v=0` almost surely under pi_(t,x). Moreover xi is nonzero: if xi=0,
the positive number A_00 would force s=0 too. Normalize xi to length one
and set c=-s/|xi|. A measurable null vector can be chosen from the Borel
positive matrix by spectral projections and a countable coordinate choice;
after completion a Borel version suffices on the finite measure space.
This proves (PSH1.3). In dimension one an affine hyperplane is a single
point, proving (PSH1.4).

For d=1 the velocity b can also be written explicitly on this singular
part as

    b(t,x)= integral v exp(-v^2)pi_(t,x)(dv)
                       /integral exp(-v^2)pi_(t,x)(dv).

Both integrals are finite and the denominator is positive. This formula
does not assume an unweighted first moment.

## PSH4. Conditional nonflatness is a sufficient premise for absolute continuity

Let G be the measurable set on which the conditional velocity law is not
supported in any affine hyperplane. Equivalently A(t,x) is positive definite
there. The theorem gives

    mu_s(G)=0,  and hence mu restricted to G is absolutely continuous.    (PSH4.1)

In particular, if conditional nonflatness holds mu-almost everywhere, then
the full physical-time-retaining projected occupation has a Lebesgue density.
In d=1, it suffices that the conditional velocity law is non-Dirac almost
everywhere. No quantitative lower eigenvalue or quantitative density estimate
is asserted. This implication alone gives no uniform integrability modulus
for a varying family.

The argument also applies to either initial-tag conditional law, whenever
its actual characteristics meet the same bounded-test assumptions. Thus it
is available separately on LSP's two tagged populations and after every
fixed FGR equivalent Gaussian-reset change.

## PSH5. The precise new obstruction and the limits of the conclusion

The lower stable bound has not yet been used to rule out the affine
conditional constraint in (PSH1.3). Existing fixed-center velocity-slab
estimates do not do that: the normal and center here may depend measurably
on the SAME physical (t,x) at which occupation is sampled. In dimension
one this is an arbitrary measurable moving monokinetic graph, not a fixed
or prescribed bounded-variation velocity front.

Fresh Gaussian velocities at reset times do not immediately supply PSH4's
premise for ordinary time occupation. Reset times are countable on each
path. The post-reset tangent need not belong to an occupation tangent
bundle without a paid trace/absolute-continuity argument. A normalized
length-h post-reset occupation has path weight of size
`number of recent resets / h`; its higher moments need not stay bounded
as h tends to zero. Passing those directions through a weak limit would
repeat the unresolved occupation issue. This limitation was independently
identified in discussion with `/root/fresh_noise`.

Even if PSH4 established absolute continuity, LSP's two spatial densities
could still be mutually singular by having disjoint measurable supports.
A further communication or transport-renormalization argument would be
needed to exclude the exact conserved label. The new theorem supplies a
rigorous geometric necessary condition on projected concentration; it does
not by itself prove same-clock overlap or backward Holder regularity.
