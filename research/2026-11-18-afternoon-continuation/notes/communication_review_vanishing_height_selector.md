# COM-ZHS30-A1 — Independent review of the vanishing-height selector snapshot

Date: 2026-11-18. Reviewer: `/root/communication`.

**Verdict: NO_GAP_FOUND for ZHS30 v2 in its stated snapshot scope.**

Frozen source reviewed: `forecast_vanishing_height_selector_independent_prior_obstruction.md`,
blob `65b4c8e2fafbd87da2c5dbfef52965b9b54653b1`.
I first read v1, `8aa339098c801114ad64aa00cfa5b416fbe9d5da`, in full.
I requested the explicit rescaled smooth-selector denominator now
inserted in v2; that correction preserves the actual ordered limiting
argument. I reconstructed the complete native current independently.
The Euclidean homogenization interface used here was previously
derived in my FOS30 source and independently audited there; this review
checks its changed priors and the simplifications from bounded heights.

## 1. Actual original row and the two clocks

The two own heights are

`Y_0=G alpha+alpha^2 J(1+cos v)`,
`Y_1=G alpha+alpha^2 J(1-cos v)`.

Both are nonnegative. Their row differences from the ORIGINAL
comparison row are exactly

`q_0-k*=-(2 Lambda-lambda)Psi_J/2`,
`q_1-k*=lambda Psi_J/2`.

Using `TY_i=-L_{k*}Y_i`, these give

`K_0=(2 Lambda-lambda)alpha^2 J integral delta^2 cos Psi_J dnu/4`,
`K_1=lambda alpha^2 J integral delta^2 cos Psi_J dnu/4`.

These agree with (6), including their unequal constants. Each is
nonnegative because the smooth selector has the sign of its argument.
The bound `|s|-s psi(s)<=C` loses at most
`C alpha^2 integral min(w^2,1)dnu`, so the stated curvature lower
bound has the correct source-scale remainder. At fixed J the entire
normalized clock and material work are `O(alpha J/c)`, not order one.

The selected row bounds are `lambda/2` and `Lambda+lambda/2`, as in
the original folding construction, while k* retains the original
`[lambda,Lambda]` interval. The calculation does not confuse these
two ellipticity intervals or assign arbitrary unrelated color rows.

## 2. Complete current and the negative coefficient

The exact identity

`K_i/delta = L_{q_i}log g_i + T log g_i`

turns the full marked jump expression plus the clock into

`sum_i omega_i integral rho_i[L_{q_i}(g_i C_i)
                              +g_i C_i T log g_i]dm`.

This verifies (8) directly, retaining every receiving height and the
true material term. There is no independent minimization over height
increments and no subtraction of two infinite terms.

At alpha zero, the common factor g* cancels from the optimized duals.
The two observations have normalized densities `1` and
`1+b exp(-s/2)cos v`. Two Gaussian convolutions give

`C_0=1+p b exp(-s)cos+O_{C^2}(b^2)`,
`C_1=1-(1-p)b exp(-s)cos+O_{C^2}(b^2)`.

The native prior of color one is still `1+b cos`; its multiplication
of the displayed first-order term adds only second-order terms. The
constant part of each C has zero generator. Since

`integral L_{q_0}cos=-A_J`,
`integral L_{q_1}cos= A_J`,

the two weighted first-order contributions have the same negative
sign and add to

`-2p(1-p)A_J b exp(-s)`.

The full stable sign limit is
`A_J -> Lambda c_sigma/pi>0`. It follows by dominated convergence
against `min(w^2,1)|w|^(-1-sigma)dw`; no mark region is omitted.
All `O(b^2)` generator errors are uniform in J because only the row
upper bound and the second derivatives of the Gaussian duals enter.
Thus small fixed b and then a sufficiently large smooth-selector
parameter give a uniformly negative limit on the whole compact age
band. Its risk is comparable to g*, whereas its clock tends to zero.
The actual Gaussian copy is nonnegative and does not reverse that
negative native-minus-copy conclusion.

## 3. One common Euclidean field and the order of choices

The field in (14) has the exact velocity second difference

`delta_w^2 W = alpha^2 J delta_(kappa w)^2 cos(kappa v)`

at every sending phase, independent of its spatial stripe. Its two
plateau own heights are the ones used above, and the same k* supplies
the material jet for both. Every velocity receiver remains in its
sending x-plateau. Consequently these identities hold at all true
mark sizes, not only for small jumps.

The bounded range and the global Lipschitz/interpolation argument
give the stated sharp upper alpha modulus after choosing
`G_kappa=O(log kappa)` and then alpha small. This does not establish
an exact anchor contact, which the source expressly excludes.
At fixed kappa and J the material jet is smooth and bounded, and a
short free-coordinate extension realizes that one jet. It is not
claimed to satisfy the future equation throughout a strip.

Under `z=kappa w`, the actual smooth selector uses
`r_0(z/kappa)` in its denominator. Version 2 now records this exactly.
The proof first chooses kappa using the ideal sign-row limit and
then approximates that sign row by J tending to infinity at this
fixed kappa. Since the denominator is positive at each nonzero z,
the same sign limit holds. Thus no scale invariance of the smoothed
selector is required.

After kappa, choose c to make `G_kappa/(3c)` as small as prescribed.
Then choose J and finally alpha. This keeps the true common
background height, rather than treating it as a quadratic-alpha
error. The negative ratio of native current to risk is unaffected
by the resulting common factor `exp(-G_kappa/c)`.

## 4. Finite priors, full tails, and actual seed

The Student priors with the two disjoint stripe masks are genuine
finite probabilities. The additional minority factor `1+b cos` is
bounded strictly above zero, has controlled derivatives, and does
not alter FOS's global relative Gaussian homogenization estimate.
The spatial primitive error is `O(epsilon kappa)` and the envelope
error is `O(kappa^(-1))`, uniformly over all outputs. The same is
true with two rescaled velocity derivatives. Actual duals are
therefore bounded globally; no restriction to a compact output core
is used.

On the rescaled full mark line, the paired current, material term,
and clock have the integrable bound

`C min(z^2,1)|z|^(-1-sigma)`.

Small marks use the two controlled derivatives. Large marks use
the bounded true receiving heights and duals. This is simpler than
FOS's unbounded barrier setting and retains the full incoming term.
It justifies the stated sequence of sign, Euclidean, and alpha limits.

Convolving both observed colors by the same actual RPG seed preserves
the global density-ratio and relative-derivative bounds. At fixed
chosen parameters the seed tends to zero in probability on the
compact age band, hence the backprojections converge locally in C2
with uniform global derivative bounds. The same full-mark dominator
then proves convergence of the complete native current. The signed
seed-transport defect tends to zero separately. Thus the example
does not rely on an infinite pure-Gaussian receiving current.

Finally, on each occupied plateau all velocity receivers remain on
one side of the fold. The common folded height and common folded row
therefore coincide with the assigned own height and selected tag row
on every edge used in the current. A smooth fold equal to the exact
branches there leaves this conclusion unchanged.

## 5. Exact limitation

This is a valid obstruction to a STATIC current estimate from small
sending heights and the unspent curvature clock alone. Its independently
prescribed priors need not be obtainable from the authorized anchor
ensembles. It does not provide a whole-future classical solution,
an exact sharp-anchor family, or a counterexample to the target. The
actual physical-time and initial-law constraints remain substantive.
