# Independent audit of the direct full-stable coupling and occupation corollary

Date: 3 November 2026. Auditor: `/root/communication`.
CANDIDATE_VERSION:
`root_small_residual_coupling_and_occupation.md`, Git blob
`90b5e9b48e23c8dd998bc2e01768c1bfec1c75d8`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate-agent written reconstruction.
The auditor authored the underlying SRS construction but did not author DFC.
This is ordinary mathematical scrutiny, not formal verification or a
fresh-context whole-target audit.

SCOPE_CHECKED_AND_NOT_CHECKED: DFC1--6, conditional on SRS's precise actual
construction and its fixed null terminal support. The audit checks the
direct mark coupling, stochastic compensation, time powers, and total
variation convention. It does not claim the original research target
or a general occupation estimate.

VERDICT: NO_GAP_FOUND at the stated auxiliary scope.

## A1. The late starting index is legitimate

SRS4 permits every sufficiently late finite starting index for a fixed
physical cutoff. Its stage tail converges to zero, so the first physical
modulation time can be chosen in `(T-delta,T)`. The frequency sequence
and its null set remain unchanged. One still has infinitely many stages
before T. The frozen SRS statement uses `0<epsilon<=1`; that range is
sufficient for all vanishing-cutoff assertions here.

## A2. Fragile mark-map and compensation steps reconstructed

Write `q_a=a^(-1)|z|^(-sigma)+(1-a^(-1))epsilon^(-sigma)`.
Then

    partial_a log |T_a(z)|
       =(1/sigma)a^(-2)(|z|^(-sigma)-epsilon^(-sigma))/q_a.

For a in the displayed fixed interval, q_a is comparable to
`|z|^(-sigma)`, and the nonnegative numerator factor is at most
`|z|^(-sigma)`. Thus this logarithmic derivative is uniformly bounded.
Together with `T_a(z)<=C|z|`, the mean value theorem from a=1 proves
`|T_a(z)-z|<=C eta |z|`.

The mark map is odd and maps `[-epsilon,epsilon]` to itself. For
epsilon<=1 the mapped and original small marks lie inside the same
canonical compensation region. Their difference integrand is odd at
every predictable departure state, so its annular compensating drift
is exactly zero. Marks outside epsilon are identical. Hence the
velocity difference is the single compensated L2 Poisson integral
claimed in DFC, even if each original velocity has infinite second
moment from its common large jumps.

Its predictable bracket is bounded by

    C eta^2 (T-t_N) int_(|z|<=epsilon)|z|^2 nu(dz)
        <=C eta^2 delta epsilon^(2-sigma).

The finite bracket also justifies the same martingale through the
accumulating stages. Stagewise Lipschitz constants need not be uniform.

## A3. The spatial power and the endpoint distinction

Doob bounds the expected velocity-difference supremum squared by the
preceding bracket up to a fixed factor. Because this difference is
identically zero before t_N,

    sup_(t<=T)|X_t-Xbar_t|^2
        <=(T-t_N)^2 sup_(t<=T)|V_t-Vbar_t|^2.

This gives the stated delta^3 bound; no individual phase moment enters.
The full additive outgoing noise has integrable characteristic function
`exp[-T^(1+sigma)|xi|^sigma/(1+sigma)]`, hence a density. Independence
of the chosen driving noise from the initial phase makes convolution
with any initial projected law legitimate. The fixed null set supplied
by SRS then witnesses terminal TV exactly one in the probability
`sup_A` convention.

## A4. Entire Borel occupations and varying time weights

For every Borel phase/time set the coupled indicators agree before t_N
and differ in absolute value by at most one afterwards. Integration and
normalization give exactly `delta/T`, with no factor two. This proves
the full-phase as well as position-only claim.

The same argument with a nonnegative deterministic weight of integral
one gives the tail weight `int_(t_N)^T w(t)dt`. Uniform integrability
of a family of these weights pays that bound uniformly as delta tends
to zero. It does not pay a family concentrating inside the final layer.
The displayed `min(1,delta/h)` estimate for a normalized terminal slab
is correct. It is an upper bound and is not itself asserted sharp;
the separate STS construction supplies a limiting lower diagnostic.

## A5. Finite-variation range

For sigma<1 the absolute first moment of small difference marks is
finite. The expected sum of their absolute sizes is bounded by

    C eta (T-t_N) int_(|z|<=epsilon)|z| nu(dz)
       <=C eta delta epsilon^(1-sigma).

Their odd compensation has zero drift, so this is the expected total
variation bound. Common large jumps still cancel exactly.

ISSUES: None material found. The proof is an explicit comparison for
the constructed SRS family, not a general statement that small residual
noise controls Borel occupations for arbitrary fields. DFC records this
limitation correctly.
