# Audit of PMR36: the actual pair, broad receivers, and companion baseline

21 November 2026 UTC. Auditor: `/root`.
Verdict: **NO_GAP_FOUND at the stated actual-pair source scope.**
The unrestricted target and pair-current closure remain open.

I read completely the frozen candidate
`../notes/particle_pair_height_midpoint_receiver_source.md`, Git blob
`696e3cf6b250f9253415e7c236845b269fcbb450`. I reconstructed its product
compensator, channel legality, stopping clock, exact height source, and
potential formula. Its DCP/DSP/GRC/TPD inputs were read completely and are
checked in `root_audit_diagonal_receiving_clock_and_power_potential.md`.
Root checked the baseline proposal during development; this audit is of
the author's subsequently frozen full argument.

## 1. Independence preserves the original physical and height laws

Enlarging either original filtration by an independent original history
preserves its predictable compensator and optional supermartingale
statements. Conditional on the complete path of the other parent, its
countable height-jump times are a fixed countable set. A physical jump
measure with a dt-absolutely-continuous compensator assigns zero expected
count to that set. By truncating physical increments away from zero and
then taking their countable union, there are almost surely no physical
jumps coinciding with a jump of the companion's height or velocity.

Consequently at a parent-0 physical jump the actual post-total height is
exactly `Y_0+H_1`, and conversely for parent 1. Vertical simultaneous jumps
are not ruled out or discarded. Their sum has the original total-height
decomposition and source at most 2A.

For `W=V_0-V_1`, the relative increment row is
`k_0(t,w)+k_1(t,-w)`, even and bounded between 2lambda and 2Lambda.
The absence of a physical continuous martingale and the vanishing
symmetric-truncation drift are preserved. Also `(X_0-X_1)'=W` exactly.
This is an identity on the independent product, not a new coupling of
future laws.

## 2. The broader channel has precisely the claimed rate

Write `r=(T-t)^(1/sigma)`, `R=r+|W_-|`, and let m be the midpoint.
For each parent and every u in the fixed bump rescaled to `m+R B_R0`,

    |u-V_i| <= R0 R+|W|/2 <= C_R0 R.

The product of the proposed rate `c R^(-sigma)` and density is bounded by
`c ||rho_0||_infinity R^(-d-sigma)`. The displayed choice of c therefore
makes it a subdensity of EACH original lower row. Its dependence on both
predictable senders is legitimate. It has no dependence on a receiving
height and does not alter either original future.

Moreover `(r+|W|)^(-sigma)` is comparable, by structural constants, to
`r^(-sigma)<W/r>^(-sigma)`. TPD's exponent beta is strictly below sigma.
The dyadic soft-ball proof therefore applies with soft exponent sigma,
and the same finite diagonal integral pays the combined rate 2j after
every honest stopping start in the product filtration. The moving
absolute midpoint causes no concentration issue: the rate is a function
of W relative to the fixed centre zero. This distinction is correctly
used in the candidate.

## 3. The companion baseline is an actual receiving term

At a selected parent-0 mark the total receiving height is `Y_0+H_1`;
at a selected parent-1 mark it is `H_0+Y_1`. Both rates use the same
sender factor w(S), the same j, and the same receiving density. Adding
their true compensators therefore gives exactly

    B=j w(S) [S+integral rho(u) E(Y_0+Y_1 | past,u)du].

This is not the expectation of simultaneous physical jumps. Coupling the
two receiving distributions at a common u is only a device for comparing
their positive sum, and preserves both original marginals. Under the
explicit native receiving premise P9, the integral is at least L_native.
The S baseline is real and requires no scalar optimizing-height
subtraction or comparison of two unequal tangent coefficients.

The proof retains P9 as an additional premise. The channel's physical
legality alone does not prove native comparison on its expanded receiving
support, nor does an own-point trace without the common receiver
constraint supply P9.

## 4. One total-height budget and one terminal potential

Applying the concavity debit to S uses the sum of the original height
sources, at most 2A. The two selected channels spend this ONE total
debit; their combined base count has conditional expectation at most
K_pair. This yields P11. The logarithmic scalar inequality has factor two,
so the source term becomes `4A(T-tau)` and the count term `2K_pair`,
exactly as in P12.

The receiving-cost integral is integrable under the stated entrance
moment assumptions (none for bounded phi, logarithmic moment for P12).
Its ordinary class-D future potential satisfies `dP=dM-B dt`, with
terminal value zero. Thus `Sbar=S+eta P` has source at most `2A-eta B`,
is nonnegative, and dominates the native total height. Every actual
post-potential and every vertical term remain. The complete convex
product formula has precisely P18, with one common scalar derivative
of g at Sbar. The power-reservoir extension is the already checked DSP
argument with height S, source 2A, and base clock K_pair.

For the logarithmic choice, `(S+L_native)/(1+S)>=1` when L_native>=1.
For the power choice it is at least `(1+S)^a` times a. These prove P16
and P17 pointwise, before any posterior integration.

## 5. Scope remains quantitative and conditional

The pair current has not yet been closed. Even where L_native>=1, its
rate remains `c/(r+|W|)^sigma`; it is not uniformly c/h. A pair-kernel
expectation also has a different normalization from balanced Hellinger
overlap. It must pay its own copy term, fine face, and true exits.

The full conservative laws and compatible native receivers are explicit
premises. Stopping at a true exit does not continue the lower stable row
for TPD. The candidate does not silently make that continuation. The
single-terminal potential removes artificial scale resets, but not these
physical legality or observer-mass obligations. No gap was found within
the stated scope.

Fixed authorized window: 2026-11-21 07:31:32--17:31:32 UTC.
