# Independent audit of all-phase likelihood concentration

Date: 2026-11-14 UTC. Reviewer: /root/independent_route.
Verdict: **PASS in the stated native smooth-law scope.**

Audited file:

- notes/kinetic_likelihood_all_phase_posterior_concentration.md,
  KLP v1, exact Git blob
  **8f75ec6f2ea33f0a9a7d869ed6f05f0b894397da**.

The complete saved file was read. Its full proof was reconstructed
against PTC, the native original-law construction, and the primary
constant-coefficient heat-kernel theorem. No correction is requested.
This audit does not assert the unresolved Holder target.

## 1. Exact scope checked

The assertion concerns the actual conservative all-mark smooth native
original-even laws, or an explicitly specified nonanticipating
finite-skeleton construction. It does not assert the required skeleton
disintegration for every nonunique rough weak law from its compensator
alone. This restriction is sufficient for the fixed-classical-index
native pipeline and is stated before the proof.

The likelihood is positive, bounded, C^1, and has a uniformly bounded
logarithmic gradient in the kinetic phase scales
D_h=diag(h rho,rho), rho=h^(1/sigma). It need not be bounded below.
No second derivative, initial moment, or density of the actual law is
used. Constants may depend on the displayed likelihood score bound.

## 2. Fixed-skeleton small law

After prescribing the finite large-jump times and marks and subtracting
their deterministic velocity and position impulses, the remaining
small process retains the original even row on |w|<=rho. The canonical
annular drift is zero. The row can depend on the entire prescribed
skeleton through the actual state, but all compensator estimates use
only its uniform bounds and evenness.

For every normalized scalar phase combination, the physical small mark
w=rho z has a uniformly bounded coefficient times z, with |z|<=1.
The exponential compensator is controlled by
int_(|z|<=1)(cosh(C|z|)-1)nu(dz). Its finiteness uses sigma<2.
The time-scaling factor is h rho^(-sigma)=1. Summing over finitely many
coordinate signs proves all exponential moments of the normalized
joint increment, uniformly in skeleton count, sizes, and times.

Appending an independent even compound Poisson process on |w|>rho
completes the small process to a full stable-comparable predictable
law. PTC5 is applicable even though the small coefficient depends on
the latent original small process. The no-added-jump event is
independent and has a structural positive probability. The normalized
projection clock int_0^1|b+r a|^sigma dr has a structural positive
minimum on |a|^2+|b|^2=1. This verifies KLP4 for every normalized phase
projection, including pure position.

The likelihood ratio along a displacement D_h M lies between
exp(-B|M|_1) and exp(B|M|_1). The lower bound for its expectation follows
from the uniform first moment and Jensen, or from a bounded-increment
event. Cauchy--Schwarz and the exponential moment then prove KLP5--6,
with one half of the PTC exponent and constants independent of the
skeleton. The target slab center is allowed to include the deterministic
skeleton endpoint because PTC is uniform in the center.

## 3. Primary heat-kernel input and Poisson normalization

The reviewer separately opened the primary v2 HTML:

https://arxiv.org/html/2410.18614v2

Hou and Zhang, *Heat kernel estimates for nonlocal kinetic operators*,
Theorem 1.1, equations (1.12)--(1.14), and Remark 1.2 were checked
directly. For the constant isotropic row kappa, the lower and upper
bounds use the same profile

    kappa^(-2d/sigma) N_(d+sigma)(kappa^(-1/sigma)(x,v)).

The profile's phase norm and its distance to the segment
{(r v,v):0<=r<=1}, expressed as inf_r|x-rv|, both scale linearly
under common dilation of x and v. Consequently two fixed positive
amplitudes give globally comparable densities. The paper's
time-homogeneous scope is respected: only constant isotropic reference
processes are used here.

The constant small kinetic increment has all exponential moments.
Therefore convolution with it preserves a positive bounded-score
likelihood up to two structural factors. Since the full constant
kinetic stable increment is the sum of independent small and
compound-Poisson increments, the full-density comparison proves the
compound-Poisson intensity comparison AFTER the likelihood. The proof
does not assign a density to the compound-Poisson atom or its singular
one-jump component.

Exponential weighting r^N of the base Poisson skeleton changes its
intensity from lambda to r lambda and contributes the exact finite
factor exp((r-1)lambda nu{|w|>1}). The likelihood comparison is uniform
in initial phase and in translations. In combination with KLP5, this
gives the normalized weighted count estimate KLP10. The denominator is
the same positive likelihood mass; an unweighted count moment is not
being substituted for it.

## 4. Actual finite-channel change

The base law keeps every actual small mark and replaces only the
finite |w|>rho row by lambda. In the stated smooth native construction,
its constant large skeleton can be sampled independently and the
small process run between the prescribed events. Conditional
subtraction therefore gives exactly the law audited in Section 2.

The finite-channel density is evaluated at the actual sending state:

    D=exp(-int(q-lambda)nu dt) product(q/lambda).

Because q>=lambda, its compensator factor is between exp(-C) and one,
while the product is between one and (Lambda/lambda)^N. The constant
in the lower bound is uniform because h nu{|w|>rho} is fixed by
scaling. Bounded intensity ratios and finite Poisson exponential
moments make this a true likelihood; the classical realization
identifies the resulting law with the chosen native original law.

Cauchy--Schwarz with respect to L dQ, followed by the normalized count
bound and the base weighted slab bound, gives the displayed exponent
beta/4. All likelihood changes in this argument prove an uncolored
distributional inequality. They are not applied to the native alpha
error, so no unsupported alpha-power transfer is present.

## 5. Exact IRA observation

For the zero-floor IRA observation the parent likelihood is

    tau^(-d) g(v) K_(A tau)((f-x)/tau-v) k((f-x)/tau).

At h=tau, rho=tau^(1/sigma), its normalized logarithmic x derivative
is bounded by C rho[(A tau)^(-1/sigma)+1], and its normalized v
derivative is bounded by C rho[1+(A tau)^(-1/sigma)]. These are
structural for A>=1 and tau<=1. The likelihood is bounded and positive
at every fixed positive tau.

KLP therefore controls pure X, pure V, and all their normalized linear
combinations under this exact likelihood after a true source-age
buffer. At zero extra floor W=(f-X)/tau, so pure position concentration
does give W concentration at scale rho.

At a positive Gaussian floor, conditioning the latent Gaussian value
first gives W=(f-epsilon Z-X)/tau and a translated likelihood with the
same derivative constants. The slab center may vary with that fixed
latent value. Its uniform bound then adds under the positive latent
mixture. This verifies the W conclusion without incorrectly using the
zero-floor identity after the latent variable has been hidden.

The proof retains the old-source restriction. The source-age-zero
velocity extension from PSP does not by itself extend this all-phase
or W statement to a spatially arbitrary literal birth measure.

## 6. Remaining limits and provenance

The theorem provides posterior phase concentration, not a density,
an arbitrary-field source trace, or payment of IRA's signed terminal
reaction. Its covariance and pair-energy consequences retain the
kinetic scales. No moment is created by the posterior estimate.

During development the reviewer discussed the small-natural and
genuine-receiver methods and checked the proposed skeleton mechanism
with the author, including its source-scope restriction. The reviewer
then independently reconstructed the complete saved KLP proof and
opened the primary theorem directly. This shared discussion is
disclosed; the present verdict binds the exact file hash above.
