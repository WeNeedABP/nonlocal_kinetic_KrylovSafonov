# A positive, bounded-loss source for every compact velocity cone

Date: 2026-10-29. Author: `/root/coupling`.
Status: proved below; independent review pending. This is an original-row
current identity and positivity estimate, not a proof of projected
absolute continuity, overlap, or the unrestricted target.

## PCS1. Scope and earlier cone-emission result

The complete inherited RCO,
`../../original_renewal_cone_emission_20261026b.md`, Git blob
`b1e1c4cd5325ec86abbfb53a0bdc2786cd674757`, was read. It already proves
that real original-channel births emit positive-length curves in every
admitted velocity cone, whose occupations are dominated by the original
occupation. Its explicit missing premise is a common-component or
reverse-domination statement for different cones.

The present observation gives a different, elementary analytic form of
positive cone production: a compact velocity moment has a positive
source after adding a bounded loss. That source is comparable to a
strictly positive velocity-weighted projection of the *same* original
law. It does not repair RCO's missing direction by itself.

Use the forward convention X'=V; with X'=-V, negate the spatial
component of every current below. In any dimension d>=1 and
0<sigma<2, let

    L_k f(v)=(1/2) integral delta_w^2 f(v) k(w)|w|^(-d-sigma) dw,
    lambda<=k(w)=k(-w)<=Lambda.

The row may depend in an arbitrary Borel manner on all original
physical-time, phase, and predictable-control coordinates. All
constants in the following pointwise estimates are uniform over those
coordinates and rows.

## PCS2. Uniform bump lemma

Fix an integer m>=4 and put

    psi(v)=(1-|v|^2)_+^m,
    omega(v)=(1+|v|)^(-d-sigma).

There are constants c>0 and C_0,C_1<infinity, depending only on
d,sigma,lambda,Lambda,m, such that, for every admitted row and every v,

    c omega(v) <= L_k psi(v)+C_0 psi(v) <= C_1 omega(v).       (PCS2.1)

In particular the expression in the middle is nonnegative. The bump
is globally C^(m-1), hence is an admissible compact C^2 test. Smoothness
beyond C^2 is not needed for the actual martingale identity; alternatively
one can approximate it in C^2 with common compact support after first
retaining the strict margin in (PCS2.1).

### Boundary estimate

For |v|<1 let d_v=1-|v|. When d_v is small,

    0<=psi(v)<=C d_v^m,
    sup_(|y-v|<=d_v/2) |D^2 psi(y)| <= C d_v^(m-2).

The negative part of the centered integral over |w|<d_v/2 is therefore
at most C Lambda d_v^(m-sigma). Over |w|>=d_v/2 use
(delta_w^2 psi(v))_-<=2 psi(v); its negative contribution has the
same bound. Thus the entire negative part is at most

    C Lambda d_v^(m-sigma).                                (PCS2.2)

If v is in a sufficiently thin boundary collar, the marks w with
v+w in B_(1/4) have bounded length, bounded away from zero, and satisfy

    delta_w^2 psi(v)>=psi(v+w)-2psi(v)>=c_m>0.

Their positive integral is bounded below by a fixed c(d,sigma,m)lambda.
Since m>sigma, (PCS2.2) tends to zero at the boundary. After choosing
the collar thickness depending only on the structural constants,

    L_k psi(v)>=c_*>0                                      (PCS2.3)

there. The same conclusion at |v|=1 follows directly from psi(v)=0,
nonnegativity of both receiving values, and the same core marks. The
integral is finite there because psi is C^2 (also m>sigma).

This argument uses a centered negative-part estimate. In dimensions
d>1 it does not incorrectly assert that a radial bump is convex in
every direction near its spherical boundary.

### Interior and far field

On the remaining interior compact set, psi has a fixed positive lower
bound. The standard C^2 small-mark and bounded large-mark estimates give
|L_k psi|<=C Lambda globally. A sufficiently large C_0 therefore pays
the desired lower bound there.

For |v|>=1, psi(v)=0 and evenness gives

    L_k psi(v)=integral psi(u) k(u-v)|u-v|^(-d-sigma) du.

Restricting u to B_(1/4) proves a lower bound c omega(v), uniformly
even when |v|=1. For |v|>=2, the full integral is at most C omega(v).
For |v|<=2, the preceding global C^2 bound and omega(v)>=3^(-d-sigma)
pay the upper bound, including the added C_0 psi. This proves
(PCS2.1) everywhere.

## PCS3. Every center and scale

For c in R^d and r>0 define

    psi_(c,r)(v)=psi((v-c)/r),
    omega_(c,r)(v)=(1+|v-c|/r)^(-d-sigma).

Changing variables in the row gives another even row in the same
ellipticity interval. Hence

    c_* r^(-sigma) omega_(c,r)
       <= L_k psi_(c,r)+C_0 r^(-sigma) psi_(c,r)
       <= C_1 r^(-sigma) omega_(c,r).                       (PCS3.1)

Here c_* is the lower constant of PCS2, not the velocity center.
The bump is supported in the velocity ball B_r(c). In dimension one
this is a compact velocity interval; two balls with disjoint closures
give uniformly separated transport cones.

The scale r^(-sigma) is exact. Both the producing rate and the added
loss rate have this size; this observation alone does not give a
gain that diverges over a fixed positive-age interval.

## PCS4. Original-law current and a common positive source

Let P be an existing original conservative kinetic martingale law on
a finite physical-time interval, with the above row. Let mu denote
its occupation measure, retaining any extra predictable row coordinates
when necessary; all displayed velocity integrals also integrate those
extra coordinates. Equivalently one may use the conditional row given
the phase state, which stays even and in the same ellipticity interval.
No velocity moment is assumed. Define
locally in the open time interval

    p_(c,r)(dt,dx)=integral psi_(c,r)(v) mu(dt,dx,dv),
    j_(c,r)(dt,dx)=integral v psi_(c,r)(v) mu(dt,dx,dv),
    nu_(c,r)(dt,dx)=integral omega_(c,r)(v) mu(dt,dx,dv).

Compact velocity support makes j a finite vector measure. The original
martingale identity applied to a compact time-space test times the
C^2 bump gives

    Div_(t,x)(p_(c,r),j_(c,r))=s_(c,r),
    s_(c,r)(dt,dx)=integral L_k psi_(c,r)(v) mu(dt,dx,dv).

All terms are finite Radon measures; the full receiving tail was
retained in PCS2. Thus

    S_(c,r):=s_(c,r)+C_0 r^(-sigma) p_(c,r)

is a positive measure satisfying the two-sided comparison

    c_* r^(-sigma) nu_(c,r)
          <=S_(c,r)<=C_1 r^(-sigma) nu_(c,r).              (PCS4.1)

The weight omega_(c,r) is strictly positive for every finite velocity.
Consequently nu_(c,r) and the full time-space projection nu of mu are
mutually absolutely continuous (without a uniform reverse density
bound). All these positive sources S_(c,r) therefore have exactly the
same null sets as nu. On a bounded departure-velocity set, the lower
weight has a quantitative positive bound as well.

The same statements hold for a nonnegative bounded initially
measurable tag weight: apply the original martingale identity under
that F_0-measurable weight. They do not assert a changed compensator
after multiplication by an arbitrary future-dependent path weight.
Stopping at a geometric exit adds its usual boundary/terminal measure;
the displayed interior identity is the conservative-law version.

## PCS5. Exact gain and exact remaining obligation

For two separated velocity balls this gives two cone currents, each
with bounded loss C_0 r^(-sigma)p and a positive source equivalent to
the same full projected occupation. This is more specific than the
unsigned estimate |Div J|<=C nu. It keeps the original full kernel,
all receiving velocities, and original tag, and requires no moment,
absolute continuity, or coefficient factorization.

It still does not prove nu<<p_(c,r), an overlap of the two cone-current
occupations, or absolute continuity of their transverse crossing-time
measure. The divergence equation is distributional: from vanishing
of a current on a measurable set one cannot simply conclude vanishing
of its divergence density there without an additional locality or
renormalization theorem in the applicable regularity class.

In particular a two-cone transport argument would have to control
possible compression within each cone, rather than treating its slope
as a fixed velocity. RCO's one-way emission issue remains relevant.
At nested scale r, the rate r^(-sigma) and persistence time r^sigma
give only a constant contribution per scale. To use all original
stable activity, one would need a summable defect estimate or an
actual common-component statement across these scales; disjointness
relative to a rough moving conditional velocity is not proved here.

For the current sharp-tag problem, the next concrete missing estimate
is an original-law bound excluding a singular transverse interaction
defect for these positive-source currents. Neither PCS4.1 nor the
already known L1 cross-product bound identifies that interaction
measure with the pointwise product of their densities.
