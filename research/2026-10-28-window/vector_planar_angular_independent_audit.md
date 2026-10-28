# Independent reconstruction of the vector planar interface and angular exit

Date: 28 October 2026. Reviewer:
`/root/entropy_approximation/square_dini_audit`, an actual separate worker.

CANDIDATE_VERSION:

- `counterexample_probe_vector_planar_interface.md` (VPI1--VPI5), blob
  `d7a24c6748673a877fd56f1d5444736e5f0cd3f7`.
- `counterexample_probe_vector_angular_exit.md` (VAE1--VAE4), blob
  `900ab1c261fa5ba705d68ab5ed6bb358256dacca`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: direct reconstruction of both profile
scalings, interface maximum principle, vector pathwise asymptotics, marked
support event and vector realization/reciprocal clock. The reviewer read the
complete RRM and REX source notes, at blobs
`2b872c634c275f4dcac7fed354e5b74b925911ab` and
`7ef2776cd4e2437d52560c06c643f52a8a181a76`, respectively. No previous
audit verdict was used as a substitute for those calculations. No formal
verification or independent external peer review is claimed.

SCOPE_CHECKED_AND_NOT_CHECKED: VPI excludes the specified bounded degree-zero
planar profile with a common continuous punctured trace and the kinetic
inequality on that interface. VAE establishes finite angular exit and uniform
topological support for actual controlled vector Riccati laws, and a profile
representation conditional on a continuous local outgoing trace. Neither
statement establishes angular densities, Borel-set overlap, a common linear
scattering operator, or a counterexample/resolution of the original target.

VERDICT: NO_GAP_FOUND in these scopes.

ISSUES: the bounded-source argument requires its Pucci/viscosity inequality
ON the punctured interface. An a.e. equation only off that interface does
not imply it. The author incorporated this clarification, including the
separate classical essential-bound passage, in the reviewed VPI version.
No remaining material issue found.

MOST_FRAGILE_STEP_RECONSTRUCTED: the interface test at (0,epsilon theta)
has zero transport derivative and an EXACT epsilon^(-sigma) scaling of its
patched velocity extremal; separately, the angular-support proof pays its
rare selected mark through the no-mark likelihood rather than asserting
independence of an adaptive residual noise.

SOURCE_AND_HYPOTHESIS_CHECKS: REX is used only for its actual-law explosion
and conditional stopped-noise bounds; RRM supplies a specified global
operational-time construction, expanded to vectors in Section 6 below.
No existence or uniqueness theorem for a prescribed Borel Markov generator
is assumed. The one-dimensional all-order Liouville result is not needed
for VPI's direct interface maximum principle.

## 1. Exact halfspace scaling and the common uniform trace

With a=1/(1+sigma), differentiation of z=v/|q|^a gives

    v_1 partial_q f = -a q^(a-1) z_1 z.grad F_+       (q>0),
    v_1 partial_q f = +a |q|^(a-1) z_1 z.grad F_-     (q<0).

Since a-1=-a sigma, transport and the full velocity extremals have the
same factor |q|^(-a sigma). Multiplying the bounded-source inequalities
by |q|^(a sigma) and letting q tend to zero therefore gives the displayed
zero-source profile sandwiches.

For an essential source bound, the map (q,z)->(q,|q|^a z) has nonzero
Jacobian for q!=0. Fubini gives the limiting inequalities for almost every
z, and continuity of the profile extremals extends them to every z. For
bounded C2 profiles this continuity follows from the locally uniform
second-order Taylor bound at small increments and the integrable full
stable tail. No receiving velocities have been removed. The reverse kernel
rescaling preserves evenness and the exact multiplier interval, but only
constructs the physical equation on q!=0.

Continuity of f at every (0,v), v!=0, implies g(rv)=g(v) for r>0 by the
same homogeneous change of q. Thus g is continuous on the compact sphere.
Joint continuity on a neighborhood of `{0} times S^(d-1)` gives uniform
convergence when evaluating

    f(plus/minus rho^(-1/a),theta)=F_plus/minus(rho theta).

Both signs have the SAME full-sphere limit g. Independent choices of outgoing
hemisphere traces, or convergence only pointwise away from grazing, do not
supply this premise.

## 2. The profile and interface maximum principles are strict

Let S=max g. If a profile exceeds S, uniform radial convergence forces it
to attain its global maximum at a finite point. Its gradient there is zero,
and every centered difference is nonpositive. Since the profile is not
constant, a nonempty open receiver region gives a strictly negative second
difference. The extremal M^+ is strictly negative because its negative
differences still carry the positive coefficient lambda. The upper sandwich
would require 0<=M^+, a contradiction. The corresponding minimum argument
uses M^- and yields `min g<=F_plus/minus<=max g` everywhere.

At a sphere maximizer theta_*, f(0,theta_*) is consequently a global maximum
on its reduced punctured domain. The constant test S touches it from above
and has zero time and transport derivatives, including when theta_* is a
grazing direction. Patch the test into the velocity slice on B_r(theta_*),
where r<1/2. Both receivers are patched precisely for |w|<r, giving

    M^+(patched g)(theta_*)
       =-(lambda/2) integral_(|w|>=r)
            [2S-g(theta_*+w)-g(theta_*-w)] |w|^(-d-sigma)dw.

The bracket is nonnegative. The zero-source subsolution inequality gives
the reverse nonnegativity of this extremal, forcing equality. The value
at the single receiver v=0 does not affect its Lebesgue integral. Equality
first gives g=S almost everywhere outside the patch and then everywhere
there by continuity away from zero. Sending r to zero proves g is constant.
The profile bounds with equal minimum and maximum then make both F constant.

## 3. Bounded source at the punctured interface scales away exactly

At (q,v)=(0,epsilon theta_*), use the same constant test and velocity patch
B_(epsilon r)(epsilon theta_*). Homogeneity of g and the substitution
w=epsilon h give

    M^+(physical patched slice)(epsilon theta_*)
          =epsilon^(-sigma) M^+(patched g)(theta_*).

There is no transport contribution because the test is constant. If its
bounded-source interface inequality has source absolute value at most H,
then

    0<=M^+(patched g)(theta_*)+H epsilon^sigma.

Letting epsilon decrease to zero gives exactly the zero-source inequality
used in Section 2. No kernel continuity at the interface is needed, since
the extremal bound is uniform over its admissible multipliers.

For a genuinely classical architecture across q=0 away from v=0, the
essential bound can be passed to the interface via the continuous classical
transport derivative and extremals. Locally around a fixed nonzero base
velocity the small-increment Taylor estimate is uniform. On a bounded
receiving region, pointwise continuity holds except possibly at the single
zero receiver and dominated convergence applies outside the small-increment
region. The remaining large-increment tail is bounded by the global bound
on f and an integrable stable tail. Equivalently its uniform error can be
included in H before the epsilon limit. This justifies the source's
classical qualification, but says nothing about an arbitrary nonclassical
a.e. solution with no interface viscosity premise.

## 4. First-coordinate explosion determines a finite angular exit

Projecting the d-dimensional jump density onto u=w_1 gives

    integral_(R^(d-1)) k_t(u,eta)(u^2+|eta|^2)^(-(d+sigma)/2)deta.

Scaling eta by |u| gives the two constants in VAE1. Joint evenness in
(u,eta), followed by eta->-eta, makes this scalar density even. The
truncation difference is supported where |w|>1 but |w_1|<=1; it is absolutely
integrable since |w_1|<=1 and the large-jump intensity is finite. Its first
moment is zero by symmetry. Thus there is no projected drift correction.

REX's scalar equation applies to Z_1 with the stated changed structural
constants. Its proof uses bounded-noise comparison, one original even
selected channel and conditional characteristic estimates; no Markov
uniqueness is involved. The scalar lifetime is finite almost surely and
explosion is to positive infinity. Before that lifetime, each other
coordinate solves a linear equation with locally bounded coefficient aZ_1
and bounded cadlag forcing, so it cannot explode earlier.

At a finite lifetime the noise has a finite left limit: stopped small-jump
martingales have bounded quadratic variation in expectation on bounded
physical intervals, and the large jumps have finite expected count. Write
m=M_1 and Y=Z_1-m. Then Y'=a(Y+m)^2, with m bounded, so

    (1/Y)'=-a(1+m/Y)^2 ->-a,
    Y(t)~1/[a(zeta-t)].

For A(t)=integral_0^t aZ_1 and q=e^(-A), direct differentiation yields

    (A-log Y)'=-am-am^2/Y.

It is integrable on a final interval, giving `qZ_1->C_1>0` and q->0.
The function q has finite variation on the earlier compact time interval
and is decreasing on a final interval where Z_1>0. Integration by parts,
using q continuous of finite variation, gives

    qZ_j=z_j+qM_j-integral M_j dq.

The last integral converges absolutely in variation and qM_j tends to zero.
Thus all qZ_j have finite limits C_j. The ratios converge to C_j/C_1, and
the limiting direction is strictly inside the positive hemisphere. This
argument is pathwise once the actual law and bounded-noise limit exist.

## 5. Uniform support pays both the rare mark and the adaptive remainder

Fix a compact initial set and an open angular target ball. Choose a small
epsilon so that relative perturbations of `R(1,w_0)` by at most epsilon R
preserve the desired ratio and keep the first coordinate positive. One can
take a fixed even channel, for example a fixed fraction of the stable lower
density on the two indicated balls. Its rate q_R is positive and comparable
to R^(-sigma). Its positive ball has exactly half the total rate.

Choose delta small enough that unit-bounded residual forcing keeps the
vector ODE in one compact K_1 up to delta, uniformly in the initial compact.
Removing the ENTIRE even channel leaves even residual characteristics with
the same upper bound. The conditional stopped-noise estimate then gives
probability at least 3/4 of that residual control, independent of R.
Take R sufficiently large that K_1 is negligible compared with epsilon R.

Under the no-mark law Q, use the predictable pre-mark event H_t of this
residual control. The first-positive-mark formula is exactly

    P(first mark positive before delta, H_T)
        =(q_R/2) integral_0^delta exp(-q_R t) Q(H_t)dt
        >=(3/8)(1-exp(-q_R delta))>0.

The residual is not declared independent of selected marks. On H before
the mark, the path is alive and compact by the ODE bound. The mark lands
within the prescribed relative neighborhood of R(1,w_0).

After this mark, let the restarted noise have norm at most epsilon R for
time C/R. With epsilon small, its first coordinate remains positive and
the scalar comparison forces explosion by that time. The conditional
failure probability is at most

    C_0 epsilon^(-sigma) R^(-1-sigma),

so it is at most 1/4 for large R. The restarted q decreases from one to
zero, hence the terminal vector C obeys

    |C-x|=|integral M dq|<=epsilon R.

Its angular ratio lies in the target ball. Multiplying this conditional
post-mark probability by the positive pre-mark bound is legitimate and
uniform over the chosen initial compact and all actual predictable laws.
It proves open-ball support only. It gives no common lower density or
overlap on arbitrary Borel sets.

## 6. The vector realization and reciprocal clock have no new missing premise

The RRM selector uses the sign of the full centered difference and convex
interpolation between extreme even multipliers. It is unchanged in R^d.
The map `z->delta_w F(z)` is locally continuous in L1(nu_d), by the same
Taylor/tail split as in Section 1, so source-variable mollification keeps
the exact ellipticity interval and makes the profile residual uniformly
small on compacts. Removing jumps below a cutoff costs O(delta^(2-sigma))
on each compact.

For b(z)=a z_1 z, use radial compact drift cutoffs and
`c(z)=1/(1+|z|^2)`. The operational drift satisfies `|c b|<=a`.
Finite-jump proposals plus the smooth bounded ODE construct global
approximating laws. Vector stable upper moment estimates give compact
containment and stopping-time increment bounds. The compact weak-star
control space uses `(1 wedge |w|^2)nu_d(dw)`, again a finite measure.
The compact-test generators are jointly continuous in state and control,
and the small-jump quadratic bound prevents an additional Brownian part.
The RRM controlled-limit argument therefore applies without a dimensional
change in its logic.

In particular, retain the vanishing integral of the localized absolute
profile residual `rho_R c |b.grad F+L_k F|`. This gives the exact harmonic
constraint for the predictable barycenter in the limiting actual law.
It is not obtained by assuming the selected Borel coefficient has a unique
Markov solution. Bounded F and localized Ito formulas give its local
martingale property with the full receiving tail retained.

The SAME global operational-time process supplies the clock
`T(u)=integral_0^u c(Y_s)ds`. It is strictly increasing on every finite
operational interval since cadlag paths are bounded there. Its inverse
restores physical drift b and jump density in the original interval
[lambda,Lambda], with c canceling exactly. If the finite clock lifetime
were reached while Z stayed bounded, its inverse time
`integral 1/c(Z)dt` would remain bounded, a contradiction. The bounded-noise
limit and the linear transverse equations show that a finite vector
explosion is precisely the first-coordinate Riccati explosion. The noise
can be extended after it as in REX, whose lifetime bound then applies.
No separately constructed stopped laws are glued together.

## 7. The representation needs only local outgoing trace uniformity

Compact exit times increase to the finite explosion. Along them the norm
of Z tends to infinity and its direction tends to an interior positive
hemisphere point. A pathwise compact angular neighborhood of that point
eventually contains all directions. Local uniform radial convergence and
continuity of G therefore give

    F(Z_at_exit)->G((1,W)/sqrt(1+|W|^2)).

Bounded optional stopping and bounded convergence yield the stated
representation. No estimate uniform near grazing is needed for this
single-law limit. Reflection Z->-Z turns the negative vector drift into
the positive one and gives the negative-hemisphere counterpart.

The selected realization may depend on F and on the starting point.
Consequently these formulas do not define a common linear scattering
operator without additional choices and proofs. To glue halfspaces one
still needs the same FULL continuous trace and the interface inequality;
Sections 1--3 show that these premises already force constancy in the
stated homogeneous planar architecture. Rough-trace approximations and
general space-time-dependent architectures remain outside this audit.
