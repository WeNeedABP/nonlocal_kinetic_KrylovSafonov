# Fixed contrast cannot support slowly vanishing logarithmic plateaux

Date: 2026-10-28. Author: `/root/counterexample_probe`.
Status: written auxiliary proof, self-checked; root reconstruction found no
gap in the displayed bounds and supplied the SLP1a/SLP2 truncation refinements.
This is ordinary written scrutiny, not formal verification.
This is a no-go result for a concrete counterexample family, not a proof of
the unrestricted kinetic estimate.

## Sources and purpose

Read in full: `stationary_subcritical_growth_profile_20261027a.md`
(Git blob `422f31fa0df72017524b771b3fd8ead71fa72006`), especially SGP7.
Also inspected Section 14 of
`research/2026-10-28/manuscripts/all_order_kinetic_compactness.tex`
(blob `de4537743958d9bcd5c4b2971a7469c1bfc03243`).
SGP7 realizes power-amplitude logarithmic plateaux with sufficient
contrast C/beta. The question here is whether replacing r^beta by an
arbitrarily slowly vanishing amplitude could produce a fixed-contrast
counterexample. The answer is negative under the precise derivative
conditions below. The proof also shows that the order 1/beta contrast
loss in SGP7 is necessary within that family.

Write sigma=2s in (0,2). Use SGP7's fixed smooth 2pi-periodic function
psi, with |psi|<=1, psi=1 at distance <=pi/3 from 2pi Z and psi=-1
at distance <=pi/3 from pi+2pi Z.

## SLP1. Slowly vanishing amplitude theorem

Let A:(0,infinity)->(0,infinity) be C2. Suppose:

1. A is nondecreasing on (0,r0], tends to zero as r decreases to zero,
   and is bounded on (0,infinity).
2. As r decreases to zero,

       r A'(r)/A(r) -> 0,       r^2 A''(r)/A(r) -> 0.

Define the bounded continuous radial function

       U(v)=A(|v|) psi(log|v|), v!=0;       U(0)=0.

Then for every fixed d>=1 and 0<lambda<=Lambda<infinity, there are
c>0 and n0 such that for r_n=exp(-2pi n), every unit vector e, every
n>=n0, and every even measurable multiplier k_n(w) in [lambda,Lambda],

       (1/2) integral delta_w U(r_n e) k_n(w)|w|^(-d-sigma) dw
           <= -c lambda A(r_n) r_n^(-sigma).                 (SLP1.1)

All integrals in this statement are absolutely convergent. In particular,
the right side tends to minus infinity. No uniformly bounded source can
make the stationary, position-independent function U solve the target
equation near v=0 with one fixed ellipticity pair. Nor can this family
satisfy a bounded-source viscosity Pucci sandwich at the smooth points
r_n e. The singular point v=0 and its possible lack of tests are irrelevant
to the obstruction.

### Proof

Set r=r_n and rescale increments w=r z. Since log r is a multiple of
2pi and psi(0)=1, define

       F_r(y)=A(r|y|)/A(r) psi(log|y|),       F_r(e)=1,
       J_r^+ = integral (delta_z F_r(e))^+ |z|^(-d-sigma) dz,
       J_r^- = integral (delta_z F_r(e))^- |z|^(-d-sigma) dz.

It suffices to prove J_r^+ ->0 and liminf J_r^->0.

The logarithmic derivative hypothesis, integrated on any fixed compact
interval of radii, gives A(r a)/A(r)->1 uniformly for a in [c,C] with
0<c<C<infinity. It also gives, for every eta>0, constants r_eta,C_eta>0,

       A(r a)/A(r)<=a^eta   if a>=1 and r a<=r_eta,
       A(r a)/A(r)<=1       if a<=1 and r<=r_eta,
       A(r)>=C_eta r^eta    if 0<r<=r_eta.                     (SLP1.2)

The first and last follow from 0<=t A'(t)/A(t)<=eta on (0,r_eta];
the second is monotonicity. Take 0<eta<sigma.

For |z|<=c0, with one fixed sufficiently small c0 (for example 1/8),
both receiver points e+z and e-z lie strictly inside the positive
logarithmic plateau. There F_r(y)=A(r|y|)/A(r). The radial Hessian
eigenvalues are

       r^2 A''(r|y|)/A(r),
       r A'(r|y|)/(|y| A(r)).

They tend uniformly to zero on 1-c0<=|y|<=1+c0, by the two derivative
hypotheses and uniform compact-ratio convergence. Thus

       |delta_z F_r(e)|<=o(1)|z|^2,       |z|<=c0,             (SLP1.3)

uniformly in e. Its stable integral tends to zero because sigma<2.

Fix R>2. On c0<|z|<=R, excluding the measure-zero receiver points
e+z=0 or e-z=0, the rescaled second difference converges pointwise to

       psi(log|e+z|)+psi(log|e-z|)-2 <=0.

The estimates in (SLP1.2), monotonicity, and compact-ratio bounds provide
a fixed integrable domination on this annulus. Dominated convergence
therefore makes its positive integral tend to zero.

For the remaining tail, use positivity only and the amplitude bound.
When R<|z|<=r_eta/(2r), both receivers are in the region controlled by
(SLP1.2), up to an immaterial fixed enlargement at the endpoint. For
r sufficiently small and |z|>R>2,

       (delta_z F_r(e))^+ <= C |z|^eta.

To avoid any endpoint convention, split instead at |z|=r_eta/(2r):
the region below this threshold has r|e+/-z|<=r_eta when r<=r_eta/2;
the region above it is bounded by 2||A||_infinity/A(r). Hence

       integral_(|z|>R) (delta_z F_r(e))^+ |z|^(-d-sigma) dz
       <= C R^(eta-sigma) + C r^sigma/A(r).                  (SLP1.4)

The last term tends to zero by (SLP1.2) with eta<sigma. First let
r=r_n decrease to zero, then let R tend to infinity. Together with
(SLP1.3), this proves J_r^+->0.

For the negative mass choose R_-=exp(pi), so R_->8, and a coordinate
unit vector e1. On the entire fixed ball B_1(R_- e1), for every unit e,

       R_--2<=|e+/-z|<=R_-+2,
       |log(|e+/-z|/R_-)|<pi/3.

Both psi values equal -1. Uniform compact-ratio convergence makes
delta_z F_r(e)<=-3 for all sufficiently small r. Therefore

       J_r^- >= 3 |B_1| (R_-+1)^(-d-sigma) =: c_*>0.         (SLP1.5)

Choose n0 so that Lambda J_r^+<=lambda c_*/2 for n>=n0.
The centered operator is at most

       (A(r)r^(-sigma)/2) [Lambda J_r^+-lambda J_r^-]
       <= -(lambda c_*/4) A(r)r^(-sigma).

This proves (SLP1.1). Finally, A(r)r^(-sigma)->infinity follows from
the last bound in (SLP1.2), with any eta<sigma. Since U is C2 near
each nonzero r_n e and bounded globally, its integral is absolutely
convergent there. This also verifies the original PV convention.

The source contradiction is valid for an essential bound, not just
a pointwise bound. The maximal extremal operator M^+U is continuous
away from zero, by local uniform Hessian control, bounded tails, and
dominated convergence. Its strictly negative, diverging values in
(SLP1.1) therefore extend to an open neighborhood of each r_n e.
Since every admissible L_KU is at most M^+U there, each prescribed
large lower bound on |h| holds on a positive-measure velocity set
(and, for this stationary spatially constant profile, on its entire
time/position cylinder). Hence the essential norm also diverges.

## SLP1a. Below order one, the second derivative condition is unnecessary

If 0<sigma<1, retain local C2 regularity of A but drop the requirement
r^2 A''(r)/A(r)->0. On the same small receiver neighborhood the first
derivative condition alone gives |grad F_r|=o(1), and hence

       |delta_z F_r(e)|<=o(1)|z|,       |z|<=1/8.

Its stable integral tends to zero because sigma<1. Every other step
of SLP1 uses only monotonicity, boundedness, and the first logarithmic
derivative. Thus SLP1 holds under these weaker assumptions at those
orders. Local C2 is kept so every individual point operator is in the
same classical convention as the original construction; the limiting
estimate itself does not use a bound on A''.

For a concrete rejected candidate, take

       A(r)=1/log(e/r)       for 0<r<=1/2,

with a bounded positive C2 extension. This tends to zero more slowly
than every positive power and satisfies both derivative hypotheses.
At r_n=exp(-2pi n), (SLP1.1) gives

       M^+U(r_n e) <= -c lambda exp(2pi sigma n)/(1+2pi n).

Thus the natural continuous but non-Hölder oscillatory profile has
unbounded essential forcing at every fixed contrast. The example
fails because of the operator at smooth nonzero plateau points,
not because of a convention about testing the origin.

## SLP2. Necessary 1/beta contrast for the SGP7 power family

For W_beta(v)=|v|^beta psi(log|v|), with 0<beta<=beta0<min(1,sigma),
the same positive-plateau points yield

       J_beta^+<=C_(d,sigma,psi,beta0) beta,
       J_beta^->=c_(d,sigma,psi,beta0)>0.                     (SLP2.1)

Here J_beta is normalized at |v|=1 and phase zero. For |z|<=1/8,
the profile is |e+/-z|^beta, whose Hessian is bounded by C beta.
For |z|>1/8, use the pointwise upper bound

       (delta_z W_beta(e))^+
         <= (|e+z|^beta-1)^+ + (|e-z|^beta-1)^+
         <= beta sum_(+/-) log_+|e+/-z| max(1,|e+/-z|^beta0).

The stable integral of the final expression on |z|>1/8 is finite,
uniformly in beta, because beta0<sigma. The negative fixed-ball
argument above gives a positive lower bound, since both receiver
radii exceed one. Thus a source-free realizing multiplier in
[lambda,Lambda] must obey

       Lambda/lambda >= J_beta^-/J_beta^+ >= c/beta.         (SLP2.2)

Combined with SGP7's upper construction C/beta, this fixes the exact
order of contrast needed by this particular logarithmic-plateau
family. Its contrast deterioration is not merely loose bookkeeping.

The same necessary contrast applies to a bounded exterior truncation
that equals W_beta on one fixed neighborhood of the origin and has
a bounded source there. Indeed, if the modification starts outside
|v|=R>0, its contribution to the point operator at |v|<R/2 is bounded
independently of v: the changed tail is bounded by a constant times
the stable-integrable function 1+|v'|^beta. After dividing the equation
at v=r_n e by r_n^(beta-sigma), both this tail and a bounded source
tend to zero. Consequently Lambda J_beta^+-lambda J_beta^->=0 is
still necessary, yielding (SLP2.2). This statement permits arbitrary
bounded receiving extensions; it does not require the unbounded power
profile itself to satisfy the original global boundedness hypothesis.

## Scope and continuation

SLP1 does not exclude arbitrary subpower kinetic profiles, moving
phase patterns, amplitudes lacking the stated derivative control,
or counterexamples with genuine x/t dependence. It refutes one
concrete proposed escape from SGP7's increasing-contrast limitation.
The next distinct probe is whether spatial encoding via kinetic
microstructure avoids the extremal-fibre loss; singular invariant
velocity laws alone do not provide that bridge.
