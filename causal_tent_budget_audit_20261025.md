# Whole review of the rounded-tent canonical-budget obstruction

Date: 2026-10-25. Reviewer: `/root/uniform_switching`.

CANDIDATE_VERSION: CTB1--CTB4 and the final scope paragraph in
`causal_tent_budget_obstruction_20261025.md`, frozen Git blob
`9cfefc25be91f20a54bccf1511f7ac46e81d2482`.

DEPENDENCIES_READ: CCE1--CCE2 in
`causal_concave_envelope_20261025.md`, frozen
`a8e05967a60e1445c4d611c3e30fcb98b4a2068f`, and the complete
`causal_legendre_measure_20261025.md`, frozen
`5b702ce666c262b0d5c1540ae499447bf34a2727`. The load-bearing dependency
here is CLM1--CLM3; CTB does not invoke the full-source theorem CLM4.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: A different agent from the CTB author
read the complete frozen candidate and reconstructed the exact example,
the nonsmooth contact interface, and its norm quantifiers. The reviewer
shares project context, received the initial proposed counterexample
from root, and exchanged mathematical checks with the CTB author.
During this review both agents independently identified a stronger
relative-slope exclusion, now written separately in
`central_tent_all_contact_obstruction_20261025.md`. This is not a blinded
review, formal verification, or expert certification.

SCOPE_CHECKED_AND_NOT_CHECKED: The entire canonical-budget counterexample,
including finite Lq norms for every q>0, its uniform Linfinity bound,
the sigma<1 collision comparison, and the distinction from the original
full-PDE target. No full-target conclusion is included. The new stronger
all-contact theorem is a separate candidate under separate review.

VERDICT: **NO_GAP_FOUND in CTB's stated auxiliary counterexample.** The
final paragraph is correct as a limitation of the proof written in that
file; the stronger all-contact question is now addressed separately
and should not be advertised as untouched by later work.

## 1. Envelope, support and smoothness

The tent convolution is C-infinity, nonnegative, bounded by one, and
has support inside |v|<2a because delta_n<=a/16. Its Lipschitz constant
is at most 1/a. Evenness and unit mass of rho give the exact peak
identity and lower bound in CTB2.2. The distributional tent curvature
is the sum of the two positive outer atoms minus the twice-weighted
central atom; convolution gives CTB2.3 with the displayed signs.
Its three support bands are disjoint, so negative curvature can occur
only in the central delta_n interval.

Multiplication by eta(t)=4t and phi(nx) preserves smoothness and
nonnegativity, gives zero initial values, and confines positive
obstacle values to |x|<1/n. The finite-tree envelope lies between the
obstacle and one. Every backward tree moves spatially at speed at most
one for at most t units of waiting, so the envelope is zero for
|x|>1/n+t. For n>=4 and t<=1/4 this supplies a fixed zero spatial
boundary margin. Splitting at an extreme velocity is trivial, so the
outer velocity boundary values remain zero. The lower bound at
(T,0,0), together with Gamma<=1, proves sup Gamma_n->1.

## 2. The canonical, rather than ordinary Hessian, interface

The obstacle's negative-time zero extension has a finite semiconvexity
constant in (t,x): its initial spatial derivatives vanish and its
one-sided initial time derivative is nonnegative. Every fixed finite
tree reward inherits this lower Hessian bound by translation and convex
combination. Supremizing yields the stated fiberwise semiconvexity of
Gamma and joint semiconvexity of F. Constants may grow with n, which
is harmless for almost-everywhere Alexandrov differentiability.

At a differentiability point the maximizing velocity is v=-F_p, and
causality gives A=F_t+v F_x>=0. At an Alexandrov point, adding a small
positive quadratic error to the Taylor polynomial gives an actual
local upper support P with P_pp>0. Its partial Legendre transform
varphi=inf_p(P+pv) majorizes Gamma and touches it, with

    varphi_vv=-(P_pp)^(-1)<0,
    T varphi=F_t+v F_x=A.

The strict off-contact lowering argument from CLM3 is valid here:
make this upper contact strict while retaining the strict negative
velocity Hessian and positive transport derivative, lower it slightly,
and patch its minimum with Gamma. The patch agrees with Gamma near
its boundary, stays above the obstacle, and preserves both concavity
on velocity lines and monotonicity on characteristics. Minimality
therefore forces every positive-A Alexandrov point to be an actual
positive obstacle contact. Boundary or zero-reward maximizers have
zero t,x derivatives of F and hence A=0.

These steps explain why singular moving curvature of Gamma has not
been dropped: CTB uses the p-variable density A itself, not merely the
ordinary a.e. product of derivatives of Gamma.

## 3. Tip restriction and projected norms

At a positive-A contact, u_n<=Gamma_n<=varphi with equality. The smooth
second derivative test gives

    (u_n)_vv<=varphi_vv<0.

Since u_n>0, its time-position factor is positive. CTB2.4 consequently
places the contact in |v|<delta_n and |x|<1/n. The same upper contact
identifies p=(u_n)_v and A=Tu_n. Thus |p|<=1/a, and

    0<A<=4+n delta_n ||phi'||_infinity<=C_*.

Outside these positive-budget points A=0 almost everywhere. Fubini
therefore gives the claimed fiber estimate
J_n<= (2/a) C_* 1_(|x|<1/n) for almost every (t,x).
Its support has spacetime measure at most 2T/n, so the stated finite
Lq bound holds for every fixed q>0 (with the usual quasi-norm
interpretation when q<1), while its essential supremum stays bounded.
Together with height tending to one this proves the negative claim
for every geometric estimate with the specified vanishing-right-side
property. No unbounded-exponent limit is used.

## 4. Collision/source distinction

For sigma<1 the first-difference integral is absolutely convergent.
The uniform Lipschitz and amplitude bounds yield

    |L_K psi_n|<=Lambda int min(|w|/a,2)|w|^(-1-sigma)dw
                 <=C_sigma Lambda a^(-sigma)

at every base where the target ellipticity bounds hold. The integral
near zero has radial exponent -sigma, which is integrable precisely
in this range. Its far tail has finite stable mass. The same bound
holds after multiplying by eta phi, so the actual contact-source
quantity is uniformly bounded at the p-a.e. contacts identified above.
The frozen proof deliberately does not use this estimate for sigma>=1.

At a fixed incoming velocity -a/2 the mollified tent is exactly its
affine branch for large n. Choosing a fixed spatial point z with
phi'(z)<0 gives a positive transport term of order n on t>=T/2,
x=z/n. The collision term remains bounded below sigma=1. By taking
a small interval of z and velocities around those fixed values, the
same estimate holds on a positive-volume set, so the full essential
source norm genuinely diverges. The example therefore does not satisfy
the original PDE with a uniformly bounded source.

## 5. Status of the final surviving-premise paragraph

CTB's proof bounds A at p-a.e. contacts, which alone would not bound
the transport derivative at all p-null contacts. Its final warning
against silently replacing those two assertions is correct. During
this review, however, the stronger relative bound
|u_v|<=u/(1-|v|) was applied to this specific narrow tent. That excludes
its positive affine contacts altogether and yields a new all-contact
statement, written in the separate CTC candidate cited above.

Thus the frozen CTB result needs no mathematical correction, but the
repository's current route status should incorporate that later
stronger obstruction after its own review. Neither result is a
counterexample to the exact full-cylinder Holder problem.
