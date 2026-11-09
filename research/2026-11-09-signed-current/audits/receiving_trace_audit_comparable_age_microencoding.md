# Independent audit of the comparable-age common-row countertest

Date: 2026-11-09 UTC. Reviewer: `/root/receiving_trace`.
Source: `../notes/comparable_age_common_row_microencoding_countertest.md`,
Git blob `c22972f64af2276be112be5378467986d201d616` (CAM v2).
Verdict: **NO_GAP_FOUND in the initial-product-cohort countertest and
its stated limitations**. The diagnostic does not supply the genuine
fixed-width native first-source family of DCA/FAS.

## Common physical row and retained kinetic flight

CAM1 is one smooth source-point row, independent of increment w and
within the fixed ellipticity interval. The stable time-change
construction is valid for each fixed epsilon: on a bounded
operational interval the driving cadlag stable path is bounded, the
ODE is locally Lipschitz in (t,x), and its time coordinate has a
strictly positive bounded speed. Inverting it produces X'=V and the
claimed scalar-rate full stable generator.

Integration by parts gives CAM3 exactly. For its weighted jump
martingale, the sigma=1 compensator after scaling by r/h has total
large-jump rate of order `int_0^(Lh)(r/h)dr=O(h)`. The truncated
quadratic variation is of order `b_* h`. Symmetry removes the
truncation drift. Hence the stopped large/small split gives CAM4
without a first moment. The common and separated rows can be coupled
up to that TRUE selector exit, and the original common law is
continued on the exceptional event. This justifies endpoint-risk
comparison by total variation; it is not a comparison of current
derivatives.

The actual spatial integral in CAM6 is necessary. Substitution in
CAM7 gives the coefficient `1-r/(s+rho)` for an actual microscopic
jump, and the projected copy exponent is exactly
`A_0 rho^2/[2(s+rho)]`. The fixed observation Student cancels from
that projection but remains in the independent slow coordinate.
No ballistic displacement was replaced by final velocity.

## Periodic response and two-scale limit

I reconstructed the characteristic-function hierarchy CAM11. Its
initial Fourier vector is supported at n=-1, and multiplication by
the coefficient cosine shifts n by one. Alternating signs make its
off-diagonal entries nonnegative; linear growth of rates permits the
nonexplosive killed-chain representation. The one-edge Duhamel term
is precisely the displayed integral. Evaluating its two time
integrals gives

    [r^2+(L-r)^2-rho^2]/(2L),

which checks the exponent and sign of CAM9--10. The copy supplies
exponential damping in the output Fourier mode. Higher off-diagonal
histories are second order in delta on each fixed bounded horizon;
the linearly growing chain has corresponding polynomial mode
moments, which the copy damping makes summable. Thus the claimed
finite-order output regularity and nonconstant first harmonic are
justified at fixed positive rho.

The first-order conditional coefficient in CAM12 is normalized by
its OWN observed density. The m times density contribution cancels
in that quotient, leaving the stated positive B(s,rho).

The strong two-scale step uses more than weak convergence. Here is
an explicit way to read its truncation argument. Decompose the initial
velocity into epsilon-periodic cells and retain the joint microscopic
shifts (C,E) of the two slow coordinates. On `|C|+|E|<=R`, replacing
`r_ell(y-epsilon C)r_H(w-epsilon E)` by `r_ell(y)r_H(w)` has vanishing
L1 error; the supremum of these small shifts is controlled by the
integrable derivatives of the fixed smooth Students. The projected
independent copy gives a bounded smooth periodic output density.
After cell summation, integrating out E leaves precisely the
periodic density f in CAM9. The uniform sub-Cauchy microscopic
moment pays the complement by `C R^(-beta)`, and slow-coordinate
probability tails are removed after the compact comparison. Taking
epsilon to zero and then R to infinity gives the stated strong
two-scale L1 passage. The degree-one bounded-gradient perspective
therefore passes to the risk integral. No differentiated density is
passed through a small total-variation error.

## Full-current positivity and exact scope

Along the fixed total horizon L, the two slow colored densities in
CAM13 are independent of rho. Color zero has a constant fast cell
density, while color one has the nonconstant mean-one f. Strict
concavity of `p_0p_1/(p_0+p_1)` in its second positive argument
therefore gives the strict risk gap. Its second derivative is
`-2p_0^2/(p_0+p_1)^3`; averaging cos^2 gives exactly the coefficient
in CAM16. The remainder is bounded by total mass because f remains
in a fixed positive interval for small fixed delta.

The exact actual CAR balance, with its complete negative square,
integrates between those two genuine endpoint risks. Hence CAM19 is
a positive order-one current integral over an interval of length
O(h), while the risk integral is O(h). This disproves the stated
generic bound `T<=C Risk` with C independent of epsilon. It does not
only exhibit positivity of a discarded covariance remainder.
The first-order calibration CAM21 also has the correct signs and
factors: the covariance part averages to `delta^2 U^2 B D(1-cos a)`,
and the negative square to
`-(m-A_0)delta^2 U^2 D^2(1-cos a)`.

One scope correction was made jointly by author and reviewer before
this audit. The preserved v1 said the native risk was not small
without distinguishing horizons. CAM4 in fact gives ordinary
physical phase risk O(h) on the SHRINKING tested horizon, because
`(X_t-tV_t)/h` almost identifies the original tag. Version 2 states
this explicitly. No vanishing native risk on one fixed structural
horizon is supplied; after the fixed vertical observation the risk
at comparable microscopic age can remain order one. This is
consistent with DCA's averaged fine bound when its age interval
also shrinks like h.

The birth here remains a deterministic initial product cohort. Its
fixed-scale receiver alone is insufficient for a uniform current
bound, but the original fixed-width first-source time identity,
its native receiving energy, and fixed-age DCA endpoints have not
been tested by this example. The source correctly preserves these
limitations and constructs no classical counterexample to the
repository target.

