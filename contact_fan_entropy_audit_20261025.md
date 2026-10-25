# Whole audit of actual Moreau-fan concentration

Date: 2026-10-25. Reviewer: `/root/phase_capture_audit`.

CANDIDATE_VERSION: `contact_fan_entropy_20261025.md`, frozen blob
`5e552aedd18d52465cb0d19f1b5f94a84f65d5f5`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate spawned reviewer continuing
in the auxiliary-review context. I read the full CFE source, checked its
hash, and independently reconstructed the Cantor approximation, actual
solution, maximizing contacts, fan law, concentration and entropy. Procedure,
exact target and summary-first retrieval were completed earlier in this
session. The complete CPO, SEB and KABP packets had also been read during
the preceding reviews. No prior CFE verdict was supplied. This is written
LLM mathematical scrutiny, not formal or expert certification.

SCOPE_CHECKED_AND_NOT_CHECKED: Complete CFE1--CFE4 and the stated limited
obstruction. The examples are d=1 stationary smooth solutions of the exact
kinetic equation, for one fixed constant stable kernel and a uniformly
bounded source, producing actual uniquely maximizing velocity-Moreau contact
fans. Their normalized uniform-center occupation measures fail uniform
integrability on arbitrary projected receiving sets, and their density
entropies diverge. The solutions themselves remain uniformly regular and
near-high everywhere. No coexistence of near-high and near-low families,
no target counterexample and no impossibility of alternative center weights
or two-sided contact methods is established.

VERDICT: **NO_GAP_FOUND in the complete stated auxiliary construction.**

ISSUES: No material issue found. The relevant Moreau envelope is the
velocity-quadratic envelope explicitly defined in CFE2/CPO1; the conclusion
must not be silently relabeled as an occupation theorem for arbitrary
stochastic laws. The local quadratic contact gap and the full negative
collision integral have different tail behavior, as the source correctly
emphasizes.

## Cantor probability and smooth positive approximations

For max(0,sigma-1)<alpha<1, the two-branch ratio theta=2^(-1/alpha)
is strictly below 1/2. At generation n the intervals have length
2a theta^n and mass 2^(-n)=theta^(n alpha). Their minimum separation
at that scale is a fixed theta-dependent multiple of a theta^n. Thus
an interval of comparable size intersects only a bounded number of
basic intervals. Choosing the comparable generation proves the claimed
Frostman estimate, with constants allowed to depend on alpha. The cover
length 2a(2theta)^n tends to zero, while maximal basic-interval mass
tends to zero. Hence the support is compact null and the measure atomless.

Convolution preserves the interval estimate: integrate the original
bound over the translating mollifier. The added scaled smooth density
has interval mass at most C min(1,l/a); for l<=a this is bounded by
C(l/a)^alpha. The mixture therefore has uniform Frostman constants,
is smooth and even, has total mass one, and is strictly positive on
[-2a,2a]. Its convolution part lies within the epsilon a-neighborhood
of C up to a null boundary; only the background component can contribute
outside, with mass at most epsilon.

Symmetry gives F_epsilon(0)=1/2 and makes G'_epsilon odd. Integrating
G''=2a nu_epsilon yields convexity, evenness, nonnegativity and
|G'|<=a, hence 0<=G(v)<=a|v|. The interval-mass estimate gives
[G']_(C^alpha)<=C a^(1-alpha), including intervals longer than a by
the uniform derivative bound. At +/-2a the distribution function lies
outside the middle quantile interval [1/4,3/4], since epsilon<1/8.
Strict positivity on [-2a,2a] therefore makes every c in I correspond
to one smooth inverse V_epsilon(c) there, with

    V'_epsilon(c)=1/[2a nu_epsilon(V_epsilon(c))]>0.

The derivative may grow or shrink with epsilon; no uniform inverse-map
regularity is assumed.

## The actual target solutions and their source bound

On |v|<=5a, the bounds 0<=G(v)<=a|v| give
-5a^2<=Q(v)<=25a^2/2. Multiplication by 0<=chi<=1 preserves these
bounds. With b=1-13a^2/kappa,

    1-18a^2/kappa<=f_epsilon<=1-a^2/(2kappa)<=1.

Outside the cutoff the value is b. Since a^2/kappa=8eta/10^6,
the lower bound is positive and the entire velocity strip is uniformly
within 144eta/10^6 of one.

A convenient way to verify the derivative estimate is to rescale v=a z.
The function G(a z)/a^2 has uniformly bounded C^{1,alpha} norm on the
fixed cutoff support, by the preceding bounds. Multiplication by the
fixed rescaled chi therefore gives

    ||f_epsilon-b||_infinity<=C a^2/kappa,
    [f'_epsilon]_(C^alpha)<=C a^(1-alpha)/kappa.

This does not differentiate the small mollifier. The centered second
difference is consequently at most C a^(1-alpha)|w|^(1+alpha)/kappa
for |w|<=a and at most C a^2/kappa for |w|>a. Integrating the first
bound gives a factor a^(1+alpha-sigma)/(1+alpha-sigma); the strict
hypothesis 1+alpha>sigma is exactly what makes it finite. The second
is a separated stable tail. Both contributions are C a^(2-sigma)/kappa,
uniformly in epsilon and the base velocity.

Each individual density and profile is smooth, so the corresponding
principal value is classical. With the same fixed kernel lambda nu,
set h_epsilon=-L_K f_epsilon. As the functions are independent of
both t and x, Tf_epsilon=0, and the exact target equation holds with
this source throughout the strip. Its sup norm has the asserted uniform
bound. No modified transport, coefficient sequence or artificial law
is introduced. The uniform C^{1,alpha} control also shows why these
solutions do not violate the target's desired Holder estimate.

## Genuine global maximizing contacts and collision budgets

Algebra gives

    f_epsilon(v)-(v-c)^2/(2kappa)
       =b-[Gtilde_epsilon(v)-cv+c^2/2]/kappa,
    Gtilde=chi G+(1-chi)v^2/2.

Where chi differs from one, |v|>=4a, and v^2/2>=a|v|>=G(v).
Hence Gtilde>=G globally, with equality on [-4a,4a]. The convex
function G-cv has its unique global minimum at V_epsilon(c) in
(-2a,2a), since G' is strictly increasing there and lies below/above
c on the two sides. That minimum is therefore also the unique minimum
of Gtilde-cv. In fact the maximizing property holds over the entire
real velocity line, not merely Jbar, so the nonnegative gap in CFE3
is valid at all finite receiving displacements.

At the contact, |V-c|<=5a/2. The profile lower bound and its quadratic
penalty cost then give an envelope loss at most
(18+25/8)a^2/kappa<22a^2/kappa. Thus the stated delta works, and
22a^2/kappa=176eta/10^6<eta/4. Also 5a/2<r/2. The contacts really
are in the high CPO/SEB local windows.

The same second-difference integral estimate bounds the full negative
collision integral at every base velocity, including its small-increment
and infinite tail portions. For the quadratic contact gap, direct expansion
and vanishing of the gap at V give

    W_c(V+w)+W_c(V-w)=w^2/kappa-delta_w^2 f_epsilon(V).

Its integral up to a finite radius r_0 is at most
C_sigma r_0^(2-sigma)/kappa plus the full negative collision bound.
The far quadratic tail would diverge for sigma<2, so no full-gap integral
is asserted. The local convex-dual gap inference is the relevant comparison
with KABP6; the source does not apply KABP1's separate zero-exterior maximum
problem to these profiles.

Since 1-f<2eta globally, SEB's D_eta^+ is exactly zero. A uniform B_*
can be chosen from the fixed source bound and SEB's structural penalty
term. The prescribed T>0 then satisfies the high-region lifetime condition
uniformly in epsilon. The actual envelope and its unique contact velocity
are independent of t,x, so its inclusion paths are necessarily the straight
paths -qV_epsilon(c). They stay strictly inside the fixed comparison
geometry, and every-prefix calibration is the identity plus the nonnegative
B_*q term. The integrated negative collision cost is bounded by T times
the already uniform pointwise bound. No arbitrary drift or favorable
selection replaces a maximizing velocity.

## Exact pushforward, receiving area and entropy divergence

The center interval I has length a. The change of variables
c=2a(F_epsilon(v)-1/2), with dc=2a nu_epsilon(v)dv, transforms its
normalized measure dc/a into exactly

    2nu_epsilon(v) 1_{1/4<=F_epsilon(v)<=3/4}dv.

Its total mass is one and its mass outside C_(epsilon a) is at most
2epsilon. At each q>0 the endpoint is -qv. The spacetime set E_epsilon
is open, since q lies in a positive open interval and the neighborhood
of C is open. Its section at q has length q|C_(epsilon a)|, so

    |E_epsilon|=integral_(T/2)^T q dq * |C_(epsilon a)|
                =(3T^2/8)|C_(epsilon a)| ->0.

Its occupation by the fan is at least (T/2)(1-2epsilon). This is a
fixed positive time interval and fixed parameter family, so it directly
contradicts any claimed uniform modulus tending to zero with projected
receiving measure for these uniform-center fan laws.

For entropy, let rho_(epsilon,q) be the endpoint density. Its support
lies in [-2aq,2aq], and a set S of measure at most q|C_(epsilon a)|
carries mass m>=1-2epsilon. Jensen gives

    integral_S rho log rho >= m log(m/|S|).

On the rest of the fixed containing interval, Jensen bounds the entropy
below by a constant independent of epsilon and q in [T/2,T]. The first
term diverges uniformly there because |S|<=T|C_(epsilon a)| tends to
zero and m tends to one. This proves the ordinary density-entropy claim,
not just concentration in distribution.

The smooth positive Jacobian is J=qV'=q/[2a nu_epsilon(V)]. At the
corresponding endpoint rho=1/(aJ). Consequently the exact normalization is

    integral rho log rho dx
       =(1/a)integral_I log(1/J)dc-log a.

Thus the stated integral of log(1/J) diverges. More generally,

    integral rho^p dx=a^(-p)integral_I J^(1-p)dc,  p>1.

Concentration of almost all mass on shrinking sets forces these positive
reciprocal-Jacobian moments to diverge as well. Strict ordering, smooth
individual contacts and non-atomicity of each individual endpoint law
are fully compatible with this failure of family uniform integrability.

## Dependencies and exact limitation

The construction cites the initial CPO blob
16cf1691a6baad329c637d3e8b5e2eb4bb61002a, SEB blob
df807fc3550f1fe471bfbae48bd6997704fdee10, and KABP blob
6d530444482eacf598b0fe22195f4840d23d2feb. All needed interfaces have
been reconstructed here; the later CPO normalization clarifications do
not affect CFE, whose own pushforward normalization is explicit and correct.
No external theorem is load-bearing; the Cantor and entropy facts are
proved by the elementary calculations above.

For sigma>=1 the choice alpha>sigma-1 leaves enough velocity regularity
to make the local contact cost finite while the image densities concentrate.
Thus finite one-sided collision/contact budgets and ordering do not imply
the unweighted fan density estimate. The examples have no near-low region,
converge to a regular near-high velocity profile, and satisfy uniform solution
and source bounds for one fixed actual kernel. They leave two-sided contact
coexistence, other weights and the original Holder target entirely open.

For completeness, the uniform-limit claim follows because the atomless Cantor
measure has a continuous distribution function F, uniformly continuous on the
real line. Mollification changes it by at most its continuity modulus at
epsilon a, and the background mixture adds at most epsilon. Thus
F_epsilon converges uniformly to F, G'_epsilon converges uniformly to
2a(F-1/2), and G_epsilon converges uniformly on the fixed cutoff support.
The profiles consequently converge in C1 there and uniformly on the whole
strip, with the already established uniform C^{1,alpha} bound retained.
