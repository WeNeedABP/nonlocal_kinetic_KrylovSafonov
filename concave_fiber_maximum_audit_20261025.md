# Whole audit of the concave-fiber projected maximum estimate

Date: 2026-10-25. Reviewer: `/root/phase_capture_audit`.

CANDIDATE_VERSION: `concave_fiber_maximum_20261025.md`, Git blob
`d3577e9a072ba01be78c0cc8e718465fb5827a9b`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate spawned LLM reviewer, continuing
in the same context after other auxiliary audits. The parent supplied the
frozen file and requested a complete review without a verdict. I checked its
actual source hash, read CFM1--CFM5 completely, and reconstructed the full
proof. The authoritative procedure and exact target were read completely
earlier in this session, after the required summary-first retrieval. I
revisited the current index and the only nontrivial local dependency, KABP4,
whose complete packet I had previously reviewed. I communicated preliminary
findings and a smooth-jet scope precision to the parent and author. An
attempt to obtain a child spot review failed because all agent slots were
occupied; no child review is claimed. This is written LLM mathematical
scrutiny, not formal verification or expert certification.

SCOPE_CHECKED_AND_NOT_CHECKED: Complete restricted auxiliary theorem CFM1--CFM4
in every d>=1, plus the scalar local-jet obstruction CFM5 in its existential
scope. The main theorem assumes nonnegative concave velocity fibers, zero
exterior velocities, zero initial and the specified backward-characteristic
spatial boundary traces, and the stated classical regularity. These are
additional hypotheses beyond the unrestricted target. The source may be
merely measurable and its norms essential; the differential inequality may
hold almost everywhere. No general target solution is shown to admit the
required concave comparison object. No unrestricted Holder verdict follows.

VERDICT: **NO_GAP_FOUND** in the stated auxiliary theorem and scoped algebraic
obstruction.

## Issues and scope precisions

1. CFM4 uses the ordinary anisotropic classical convention that u_t and
   grad_x u are jointly continuous in the variables, including v, on compact
   interior sets. This is the same classical domain used in the surrounding
   project. Separate pointwise-in-v differentiability in t,x, without that
   continuity, would not justify the exceptional-set repair. The audit
   explicitly retains the classical continuous-derivative interpretation.

2. CFM5's smooth local-jet realization can be made with the constant admissible
   kernel K=lambda. For arbitrary merely Borel K, L_K U need not be smooth,
   so the displayed prescription for u_t would not automatically be a smooth
   jet. An existential pointwise obstruction only needs the constant-kernel
   choice, which is within the stated class; I reconstruct that choice below.
   This does not restrict the main theorem, which does hold for all the
   stated rough coefficients.

No material sign, exponent, constant, fan/null-set or boundary gap was found.
No candidate or index file was edited by the reviewer.

## CFM2: exact central collision calculation

Fix a fiber U and an interior v. If U(v)=0, then nonnegativity and concavity
force U(y)=0 for every y in B_R: write v as a strict convex combination
of y and a point obtained by continuing from y through v inside the ball.
The zero exterior then makes L_K U(v)=0 as well.

Suppose U(v)>0 and p=grad U(v). Concavity gives

    U(y)<=U(v)+p dot (y-v),  y in B_R.

Since U(y)>=0, take the infimum of this affine upper support over the
open ball. The result is U(v)-p dot v-R|p|>=0. Therefore
(R-|v|)|p|<=U(v), which is precisely the slope bound used. No continuity
of the velocity trace at |v|=R is needed for this argument.

At a receiving pair, there are three exhaustive cases, treating boundary
values as exterior zero. If both points are inside B_R, midpoint concavity
gives delta_w^2 U<=0. If both are outside, delta_w^2 U=-2U(v). If exactly
one is inside, the tangent bound gives

    delta_w^2 U<=|p||w|-U(v).

In the last case, the triangle inequality forces
R-|v|<=|w|<=R+|v|. For |v|<=kappa R, the positive part is consequently
bounded by

    [2kappa/(1-kappa)]U(v)

and is supported in the annulus [(1-kappa)R,(1+kappa)R]. All jumps with
|w|>(1+kappa)R have both receiving points outside. These observations
prove the claimed positive-annulus and negative-tail decompositions.

The symmetric operator has the factor 1/2. Thus its positive contribution
is at most

    P = Lambda kappa/(1-kappa) * U(v) * |S^(d-1)|/sigma
        * R^(-sigma)[(1-kappa)^(-sigma)-(1+kappa)^(-sigma)],

while the magnitude supplied by the far negative tail is at least

    N = lambda U(v) * |S^(d-1)|/sigma
        * R^(-sigma)(1+kappa)^(-sigma).

All remaining contributions are nonpositive. Since 0<sigma<2 and
(1+kappa)/(1-kappa)>1,

    P/N <= 4(Lambda/lambda) kappa^2/(1-kappa)^3.

The stated kappa=(1/8)sqrt(lambda/Lambda) gives
(Lambda/lambda)kappa^2=1/64 and 1-kappa>=7/8. Hence the last bound
is at most (1/16)(8/7)^3=32/343<1/2. This verifies the numerical
constant rather than relying on an unspecified smallness choice.

Therefore L_K U<=-N/2, with exactly

    c_0=lambda |S^(d-1)| (1+kappa)^(-sigma)/(2sigma).

The local integral converges by the interior C2 second-difference bound;
all relevant boundary discontinuities are separated from the central base,
and the far tail is integrable. Only increment evenness and the two
pointwise ellipticity bounds were used. There is no interchange of base
and receiving variables or pair-symmetry assumption.

## CFM3: uniform representation of an arbitrary high value

For any v_0 in B_R and any |v|<kappa R, set y=(4v-v_0)/3. Then

    |y| < (4kappa+1)R/3 <= R/2.

The segment joining y and v_0 lies inside the convex ball. Concavity and
nonnegativity give U(v)>=U(v_0)/4. This holds for every central velocity
and every original v_0; it neither assumes attainment of the fiber maximum
nor discards an exceptional set of v_0. That all-velocity comparison is
what will let an almost-everywhere family of characteristic inequalities
bound every original value.

## Most fragile step: projected exceptional sets and every endpoint

Combining the original almost-everywhere PDE inequality with the pointwise
central collision bound gives

    F(t,x,v):=Tu(t,x,v)+c_0 R^(-sigma)u(t,x,v)<=g(t,x)

for almost every (t,x,v) in the central region. Fubini gives a projected
null set N outside which the inequality holds for almost every central v.
For each such good (t,x), the left side is continuous in v and the right
side is the same scalar number for all v. A strict violation at any v
would persist on a positive-measure velocity neighborhood. Thus the
inequality holds for every central v at every projected base outside N.
This is the necessary order of quantifiers: a single projected exceptional
set, not a different spacetime set for each velocity.

Choose a nonnegative bounded Borel representative of g, bounded by its
essential norm G, and enlarge N by a projected null set if necessary to
cover the representative change. A Borel null cover can be used without
affecting the argument. Extend g by zero outside (0,T] times Omega.

Now fix an arbitrary endpoint (t,x) with t>0, x in Omega. On r>0 the map

    (r,v) -> (s,y)=(t-r,x-rv)

has determinant of absolute value r^d and inverse
r=t-s, v=(x-y)/(t-s). It is a smooth diffeomorphism onto its image away
from r=0. Covering r>0 by regions bounded away from zero proves that the
preimage of the projected null set N is null. The set r=0 is itself null.
Fubini in (r,v) then gives, for almost every central velocity, validity
of the transport inequality for almost every r along its backward line.
The exceptional velocities may depend on the chosen endpoint, which is
harmless: the endpoint was fixed arbitrarily and the average will use
only that endpoint's full-measure velocity set. No uncountable intersection
of full-measure velocity sets is being taken.

For such a velocity, let a be the smaller of t and its first backward
spatial exit. The endpoint lies in the open domain and the velocity is
bounded, so a>0. At any finite first exit the line reaches an actual finite
boundary point; no domain regularity or convexity is required. Before
exit the function q(r)=u(t-r,x-rv,v) is classically differentiable on
compact subintervals and obeys

    q'(r)-c_0 R^(-sigma)q(r)>=-g(t-r,x-rv)

almost everywhere. Multiplication by exp(-c_0 R^(-sigma)r) and integration
give

    u(t,x,v)<=exp(-c_0 R^(-sigma)a)q(a)
       + integral_0^a exp(-c_0 R^(-sigma)r)g(t-r,x-rv)dr.

The relevant initial or first-exit boundary trace is zero by the explicit
hypothesis. If needed integrate first up to a-epsilon and pass to a using
boundary continuity and boundedness of g. Dropping the exponential and
extending the nonnegative integral to the whole interval [0,t] proves
CFM4.2. The path is never assumed to remain inside Omega after its first
exit; any possible re-entry simply adds a nonnegative integrand to this
upper bound. The same argument covers v=0 where relevant, and only almost
every v is needed in any event.

This establishes the characteristic inequality at each fixed endpoint
for almost every central v, even if the endpoint itself belongs to N.
There is no time atom at r=0. Combined with CFM3, it therefore bounds
u(t,x,v_0) for every v_0, including velocities that are exceptional for
that endpoint's line integral.

## Averaging, optimization and all norm cases

Let B=|B_(kappa R)|. Integrating the characteristic inequality over the
central ball and dividing by B, the first time segment 0<r<delta costs
at most delta G. On the rest, y=x-rv has Jacobian r^d, so

    B^(-1) integral_delta^t integral_(B_(kappa R)) g(t-r,x-rv)dv dr
      <= B^(-1)delta^(-d) integral_delta^t integral_R^d g(t-r,y)dy dr
      <= B^(-1)delta^(-d)m.

Here the extension by zero makes m exactly the original projected L1 norm;
no multiplicity or forward occupation measure is introduced. CFM3 gives
u(t,x,v_0)/4 as the lower bound for the same central average.

For G,m>0 set delta_*=(m/(BG))^(1/(d+1)). If delta_*<=t, the two terms
are equal and the resulting explicit estimate is

    u(t,x,v_0)<=8 B^(-1/(d+1))G^(d/(d+1))m^(1/(d+1)).

If delta_*>t, the direct line bound gives u<=4tG<4G delta_*, which is
stronger than this same displayed bound. Since
B=|B_1| kappa^d R^d, one admissible constant in CFM1.2 is

    C=8 |B_1|^(-1/(d+1)) kappa^(-d/(d+1)).

Thus the asserted R power is exactly -d/(d+1), and all allowed parameter
dependencies are respected. In fact the final displayed choice is independent
of sigma; sigma was needed to prove a usable collision sign, after which
the damping was discarded. Taking the supremum over the arbitrary endpoint
and v_0 proves the claimed global conclusion.

The direct bound u<=4tG<=4TG follows without optimization. If G=0 it
forces u=0. If m=0, the averaging inequality with any delta>0 and then
delta decreasing to zero also forces u=0. With essential norms of a
nonnegative source, m=0 and G>0 cannot actually coexist, but the displayed
argument handles that formal case as well. No positive-time lower bound
or existence of a spatial maximum is used.

## CFM5: dependency and compatible smooth jets

The only cited nontrivial dependency is KABP4 in
`kinetic_abp_20261025.md`, whose current hash is
`6d530444482eacf598b0fe22195f4840d23d2feb`. I re-read that exact section;
its full packet was also inspected during the preceding whole audit.
On a persistent smooth scalar face Gamma=p(t,x)v+b(t,x), differentiation
at contact velocities gives u_x(v_i)=p_x v_i+b_x. The barycentric relation
sum theta_i v_i=v then yields exactly

    T Gamma-sum theta_i T u(v_i)
      =-Gamma_xv sum theta_i(v_i-v)^2.

No change in contact topology is included in that local formula.

To check the stronger CFM5 algebra obstruction constructively, choose a
constant admissible kernel K=lambda and a smooth bounded compactly supported
profile U with two nondegenerate equal exposed maxima at distinct velocities,
for example symmetric maxima +/-a. The fixed operator L_lambda U is smooth:
one may differentiate its centered-difference integral on compact sets,
using the corresponding smooth derivative bounds near zero and integrable
tails. On the equation velocity region prescribe

    u(0,0,v)=U(v),
    u_x(0,0,v)=A v,
    u_t(0,0,v)=-A v^2+L_lambda U(v)+g_0.

These jets are realized explicitly by U(v)+x A v+
 t[-A v^2+L_lambda U(v)+g_0] near the chosen fiber. Smooth velocity
cutoffs equal to one on the equation/contact region can be placed on the
last two coefficients if a global bounded velocity extension is desired.
At the original fiber the receiving profile remains precisely U, so the
collision operator there is still L_lambda U. Hence Tu-L_lambda u=g_0
at every equation velocity of that fiber, exactly as claimed.

Nondegeneracy and the strict separation from other potential contact points
make the two-contact face persist on a sufficiently small neighborhood.
Its supporting slope has p_x=A at the base, as is seen either by differentiating
the two contact equations or directly from the affine x perturbation.
Thus Gamma_xv=A, and at an interior face velocity the transport defect is
-A times a fixed positive variance. Choosing either sign and arbitrarily
large magnitude of A produces both signs without changing any velocity
collision gap at that base. Those gaps depend only on the fixed U and the
fixed kernel. The realization neighborhood may shrink with |A|, as permitted
for a local-jet obstruction.

This checks an existential pointwise algebra statement within a smooth
constant-kernel subclass. It neither constructs a uniformly bounded-source
solution on the whole target cylinder nor proves anything against a
space/time integrated gap estimate. It therefore supports exactly the
limitation stated in CFM5, not a no-go theorem for the target itself.

## Final scope

All load-bearing mathematical estimates were derived above from the stated
hypotheses. No external theorem application is needed. The nonlocal boundary
tail is retained quantitatively; the every-endpoint fan argument repairs
the essential-source inequality without a stochastic density assertion;
and the general spatial domain uses only its first backward exit and the
assumed trace. Concavity remains the decisive extra solution hypothesis.
Constructing a suitable concave comparison object from an arbitrary target
solution, with the required projected transport inequality, remains open.
The unrestricted target Holder estimate is unresolved.
