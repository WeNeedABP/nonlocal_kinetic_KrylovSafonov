# Root review of the frozen folded-row relative-curvature test

Date: 2026-11-09 UTC. Reviewer: `/root`.

Source: `../notes/frozen_folded_row_relative_curvature_obstruction.md`.
Exact reviewed blob: `2a420bb621c7b62e7287e01b4a9bdf37da5f0af0`.
Verdict: **CHECKED method obstruction in the written frozen scope**.
The complete target remains unresolved.

## Genuine-copy critical point

The reflected kinetic stable exponent is strictly positive on the unit
circle, so its Fourier integral and all polynomially weighted derivatives
are integrable. The resulting density is smooth. The stated finite-jump
rank-two construction gives a positive continuous convolution component
near any required phase increment, after choosing the remaining increment
in its support; this verifies strict positivity. No Gaussian replacement
is used.

If `g_vv(x,0)/g(x,0)` were constant, Fourier transformation in `x` would
make the ratio of the eta-second moment to the eta-mass of `exp(-Psi)`
constant. This identity is valid first as a tempered-distribution identity
and then between the continuous Fourier representatives supplied by the
integrable exponent. Symmetry under `eta -> xi-eta` makes the conditional
mean eta equal `xi/2`. Its second moment is therefore at least `xi²/4`,
contradicting that constant. Hence the nonzero spatial anchor exists.

Central symmetry of `g`, together with the symmetric pair of tag-one
anchors, gives exactly zero first velocity derivative at the central
observation. The quotient calculation for the second derivative gives
`u_vv=u(1-u)D`, with the same nonzero `D`. These two facts are the crucial
separation of second-order linear current from fourth-order square loss.

## Field, row, tails and signs

For fixed bounded smooth `phi`, the perturbation `alpha² phi` keeps the
field between zero and one for all sufficiently small alpha, for either
choice of its sign. At each source fibre the folded field has the stated
opposite perturbation signs. The full raw curvature is uniformly
`O(alpha²)`: bounded Hessian pays small marks and bounded phi pays the
entire tail. The corrected height at the three source atoms is at least
alpha, so the displayed relative-curvature average is `O(alpha)` under
every unchanged observation conditioning.

At the source atoms and on the fixed small mark interval, the FPR
regularizer cancels the perturbation amplitude exactly. Thus the
between-tag row contrast has fixed sign aligned with `D`, and fixed
nonzero magnitude. The structural interval is the FPR interval
`[lambda/2, Lambda+lambda/2]`, as stated; it is not silently the original
`[lambda,Lambda]` interval.

At the posterior critical point the even difference is a nonzero
quadratic term and the odd difference vanishes exactly. The retained
negative square is fourth order. Restricting to a sufficiently small
closed nonzero annulus and then a sufficiently small observation
neighborhood preserves strict positivity with constants independent of
alpha. Any fixed bounded common square penalty changes only the
fourth-order coefficient there. For the live field, both covariance and
posterior differences acquire `1-2alpha`; the complete current therefore
acquires its square, not a different first-order error.

## Scope and surviving obligation

The source proves a localized positive-part obstruction, not positivity
of the full signed current. Its observation is the specified genuine
kinetic copy; no additional Student-convolution version is inferred here.
It excludes immediate absorption by the raw-curvature portion `A_U/G`
and bounded same-prior averages. It does not exclude a bound using the
complete Doob--Meyer clock, a potential derivative or signed transport.

The connecting spatial transition has the explicit non-small transport
source. These frozen data are therefore not an actual near-binary
homogeneous ancient evolution. In particular the test does not
contradict NRH or constitute a counterexample to the Hölder problem.
The source correctly identifies the additional temporal/transport premise
that any successful use of relative height must exploit.
