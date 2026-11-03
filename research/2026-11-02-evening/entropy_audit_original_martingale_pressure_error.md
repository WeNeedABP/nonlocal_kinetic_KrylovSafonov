# Independent audit: original-martingale error on actual pressure

Date: 2 November 2026. Auditor: `/root/entropy_gate`.
Candidate: `trace_original_martingale_pressure_error.md`, blob
`93023e43c6f8c758a58f29d2f59b5193490c546c`.
Outcome: **NO_GAP_FOUND** in PET1--4, in the stated scalar, actual-row,
strictly velocity-stopped test-population scope.

## Product and stopping calculation

The error `e=M-I` is a square-integrable martingale, including when its
initial value is nonzero. Thus `E sup|e|^2<=4E|e_T|^2`, and
`E[M]_T=E|e_T|^2-E|e_0|^2<=L`. The bounded odd velocity test has the
claimed generator and bracket bounds: split the centered generator at
mark size R, and integrate `min(|w|^2,R^2)` for the bracket. Applying
these bounds to the two independent copies only changes structural
constants. The full row is retained.

For `Z=N+integral a dt`, the exact covariation with the martingale square
is

`d[Z,e^2]=2e_- d[N,M]+sum Delta N (Delta M)^2`.

The continuous term and all simultaneous jumps of N and M are included.
Since `F(X-X')` is continuous finite variation, it has no covariation
correction. Before the actual exit, `Z=W`, so the desired transport
integrand is positive and exactly `g(D)W^2 e^2`.

Every term in PET2.1 has the advertised bound. In particular,
quadratic-variation Cauchy--Schwarz gives

`E integral |e_-| d|[N,M]|
 <= (E integral e_-^2 d[N])^(1/2) (E[M]_T)^(1/2)`.

The predictable nonnegative weight can be compensated, and the uniform
bracket density of N bounds the first factor by
`2 sqrt(T G_R L)`. This proves the claimed linear, not square-root,
dependence on L. The cubic-looking jump term is separately paid by
`|Delta N|<=2B_R` and `E sum(Delta M)^2<=L`.

The actual endpoint after an exit is retained. Its velocity overshoot
enters only the bounded test Z, while its martingale value is paid by
Doob. The proof does not replace a post-exit endpoint by a pre-exit
value or suppress an exit jump. At localized stops the stochastic
integrals have mean zero, and the nonnegative transport integral permits
Fatou when localization is removed. Initial bounded nonnegative pair
weights remain legitimate because they are measurable at time zero.

## Pressure limits and the fixed-profile order of limits

Multiplying the two surviving Gaussian-smoothed populations and
integrating the common observation gives the exact Gaussian overlap
kernel of width `sqrt(2) epsilon`. The marked pressure estimate therefore
follows from PET1 with its factor `1/2`. The same bounded product with
the error omitted pays the total pressure mass uniformly.

At fixed profile and fixed R, the surviving actual positions and
velocities are in a deterministic compact set. The profile is uniformly
continuous there. To make the replacement of the recorded mark M
explicit, split into `|X-X'|<=delta` and its complement. On the
complement, bounded pre-exit W and the Gaussian overlap bound make the
pressure mass tend to zero. On the first part, the common observed
position differs from `(X+X')/2` by an independent Gaussian of width
`epsilon/sqrt(2)`; its tail outside a delta-neighborhood is uniformly
negligible relative to the bounded total pressure mass. Uniform
continuity then pays replacement by `U(t,x,v)`. The same argument
applies to the other copy. Enlarged compact observation cutoffs and,
if needed, Gaussian domination of the stated polynomial growth pay
the spatial tails.

Consequently every weak marked pressure limit at that fixed profile
inherits PET3.2--3.3. The order is essential: epsilon first tends to
zero while the profile is fixed; no uniform modulus in the sharp
parameter is asserted. The result concerns the already fixed continuous
profile U, not an arbitrary Borel version of an occupation posterior.

On opposite labels, the sharp same-position modulus gives
`|U(v)-U(v')-(i-i')|>=1-delta^alpha` for `|v-v'|<=delta<1`.
This proves PET4.1 exactly. At `delta=exp(-c/alpha)` its denominator
is bounded away from zero; at a fixed delta it is of order alpha
squared after squaring. The candidate states this distinction correctly.

The proof establishes original-profile fidelity on possible singular
pressure, with all actual marks and stopped faces paid. It does not
bound inverse velocity gaps, identify a particular crossing limit, or
close the unrestricted kinetic Hölder theorem.
