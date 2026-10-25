# Whole review of the central-tent all-contact obstruction

CANDIDATE_VERSION: `central_tent_all_contact_obstruction_20261025.md`,
Git blob `62f42b5848cd037816688f4dcb98bccb38d9c40b`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-agent written mathematical
review by `/root/backward_coupling`. This is a collaborating-agent review,
not a fresh-context or independent-origin certification. The reviewer
authored CTB/NVC, derived the general relative contact-slope bound, and
communicated the stronger affine-branch exclusion to the candidate author.
The author separately reconstructed the mechanism. The present review
reconstructs the entire CTC argument and its source/norm interfaces; it is
not formal verification or external expert certification.

SCOPE_CHECKED_AND_NOT_CHECKED: CTC1–4 at the exact frozen version. This is
an auxiliary counterexample to a contact-only projected maximum premise
for the least causal velocity-concave envelope in d=1,0<sigma<1. Also
checked is its all-order statement about bounded transport on the whole
contact set. No counterexample to the original PDE Holder estimate is
claimed or checked. No smoothness of the causal envelope is asserted.

VERDICT: **NO_GAP_FOUND** in this auxiliary scope.

## Reconstruction of the load-bearing exclusion

At a positive contact u(v)=Gamma(v), concavity supplies an upper supporting
line of Gamma. Its slope equals u'(v), since the line also touches the
smooth lower obstacle from above. Nonnegative endpoint values give

    -u(v)/(1-v)<=u'(v)<=u(v)/(1+v).

Consequently |u'|/u<=1/(1-|v|). This is a relative bound: the factor
4t phi(nx) cancels entirely. Using merely an absolute gradient bound
would lose the decisive exclusion.

The convolution of the central tent with an even unit-mass mollifier is
exactly1-|v|/a on delta<|v|<a-delta. Its logarithmic slope there is
1/(a-|v|), strictly larger than1/(1-|v|), since a<1. Therefore no
positive contact exists on either affine branch, at any time or position.

The distributional tent identity

    psi_0''=-(2/a)delta_0+(1/a)delta_a+(1/a)delta_(-a)

gives the displayed smooth second-derivative formula after convolution.
The three supports are disjoint because delta=a/(16n^2). Strict
positivity of rho on(-1,1) makes each open outer rounding strictly
convex. A smooth lower obstacle at a concave upper contact must have
u''<=0, by comparing centered second differences, so these roundings
contain no positive contacts. At their inner endpoints the affine
value/derivative exclusion still applies; at the outer endpoints the
obstacle is zero. Outside its support it is zero as well. Thus every
positive contact lies in the rounded tip |v|<=delta. This argument
does not drop a null subset of velocity contacts or slope parameters.

## Transport and collision estimates

On the tip,

    Tu=4 phi(nx)psi_n(v)+4t n v phi'(nx)psi_n(v).

The bounds4t<=1,0<=psi_n<=1, |v|<=delta give
|Tu|<=4+n delta||phi'||<=4+(a/16)||phi'||. This is uniform in n.
At a zero obstacle contact in positive time, the same conclusion is
even more direct than a general minimum-derivative assertion: u=0
means phi(nx)psi_n(v)=0, and smooth nonnegative phi and psi_n have zero
first derivative at their respective zeros. Thus both u_t and u_x
vanish, including at the terminal time T of this explicit obstacle.

The velocity factor is globally1/a-Lipschitz and bounded by one.
For0<sigma<1 the first-difference bound gives the absolutely convergent
integral

    Lambda integral min(|w|/a,2)|w|^(-1-sigma)dw
       =C_sigma Lambda a^(-sigma).

No pair symmetry or coefficient regularity is used. The estimate is
pointwise and uniform over every admissible base-dependent kernel.
The time-position factor is constant with respect to receiving velocity,
so the same bound holds for Lu. At a zero contact, the receiving profile
is nonnegative and its base value is zero; hence Lu>=0 and Tu-Lu<=0.

Combining these facts yields the full source inequality at EVERY contact
with g_n=C1_(|x|<1/n). The constant depends only on the fixed a, sigma,
Lambda and phi, not n. For any finite p>0 its Lp quantity is exactly
bounded by C(2T/n)^(1/p), while its essential supremum is fixed.

## Envelope existence, height, support, and exceptional sets

The finite-tree construction CCE1 was checked at frozen
`causal_concave_envelope_20261025.md`, blob
`a8e05967a60e1445c4d611c3e30fcb98b4a2068f`. All obstacles are smooth,
nonnegative, initially zero, and vanish on the outer velocity boundary.
The construction gives u_n<=Gamma_n<=1 and preserves the boundary
conditions. Each backward branch moves by at most t in position, so
Gamma_n=0 for |x|>1/n+t. For n>=4 this support is strictly inside(-1,1)
over0<=t<=1/4. Omitting finitely many initial n does not change any
counterexample conclusion.

The value at(T,0,0) is at least
psi_n(0)>=1-1/(16n^2). Thus the envelope height tends to one. The
support may be made as centrally narrow in velocity as any prescribed
fixed requirement by first choosing a small enough a. No limiting
change of the ellipticity parameters is involved.

The contact-source proof is pointwise, so it does not require an
exceptional-set repair. It also does not use the Legendre Alexandrov
interface of CLM: CTC's stronger contact exclusion is valid on the
entire actual contact set. If the kernel is originally specified only
on the target spatial cylinder, the same conclusion can be read there;
outside the compact spatial support the obstacle and its collision
operator vanish. An arbitrary admissible extension gives the stated
whole-line auxiliary formulation.

## Exact limitation and source check

At v=-a/2 and x=z/n with a fixed phi'(z)<0, the velocity profile is on
an affine positive branch and

    v partial_x u=-t a n phi'(z),

which is bounded below by c n for t>=T/2. The remaining time derivative
is bounded, and the full nonlocal integral is uniformly bounded below
sigma=1. A nearby positive-volume set has the same growth. Therefore
the full-cylinder essential norm of h_n=Tu_n-Lu_n diverges.

These points are excluded from the concave contact set by the same
relative-slope argument. This verifies exactly why a contact-only
source estimate can fail while the original full-cylinder PDE estimate
is not contradicted. At or above sigma=1 the uniformly Lipschitz bound
does not give CTC3.2, and the candidate correctly makes no bounded-full-
contact-source claim in that range.

ISSUES: No material issue found. The terminal-time zero-contact derivative
sentence is justified directly by the explicit separated obstacle, as
recorded above. The theorem is about the possibly nonsmooth least causal
envelope; it is not a counterexample restricted to smooth envelopes.

MOST_FRAGILE_STEP_RECONSTRUCTED: The relative contact-slope inequality
excludes the entire positive affine tent branches before any normal-map
or almost-everywhere reduction. Together with strict convexity of the
outer mollified corners, it leaves only velocities |v|<=delta_n, where
the potentially large spatial derivative is multiplied by delta_n.

SOURCE_AND_HYPOTHESIS_CHECKS: CCE1 finite-tree existence/minimality and
support, CTB's explicit smooth obstacle, positive mollifier, fixed central
velocity support, all-contact quantifier, sigma<1 absolute collision
integrability, and the full-source divergence were all reconstructed.
