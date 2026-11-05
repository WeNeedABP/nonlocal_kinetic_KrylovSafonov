# Audit of periodic profile gaps from integrated phase variation

## CANDIDATE_VERSION

Complete `phase_variation_gap.md`, PVG1–PVG6 and exact implications,
Git blob `a3aca0c6f27527f6ffbf214f97790c5e0dbaf263`.
Load-bearing contact dependency: complete `finite_harmonic_gap.md`,
blob `c87e9c45d3ef9e5573bce4729663128de0555998`, specifically FHG2.
Both frozen identities were verified before review.

## REVIEW_MODE_AND_ACTUAL_PROVENANCE

Separate written review by `/root/profile_reviewer`, 2026-10-24.
The reviewer read the complete frozen PVG proof and the complete FHG
dependency, separately writing a whole FHG audit. The new slow-control,
Fourier, discrepancy, variation, and final expected-error arguments were
reconstructed directly. The reviewer has extensive prior repository
context and previously reviewed HEG and actual cutoff support arguments.
The author and parent supplied the proposed mechanism. This is not a
blinded review, external expert certification, or formal verification.

A child reviewer read the complete frozen PVG and FHG sources,
reconstructed FHG2 and all of PVG1–PVG6, and reported NO_GAP_FOUND.
It separately checked slow-control timing, the inverse-Jacobian Fourier
error, Fejer approximation, BV comparison, and the final random-set
expectation argument. It inherited this task context and received the
main reviewer's reconstruction during its check; no blinded review is
claimed. Its review was completed before this audit was frozen.

## SCOPE_CHECKED_AND_NOT_CHECKED

Checked: one spatial and one velocity dimension; fixed
`0<sigma<2`, fixed positive ellipticity interval, compact K, positive
oscillation threshold nu, finite integrated normalized phase-variation
budget L on the specified fixed receiving rectangle, and a positive
lower frequency bound. Profiles are globally bounded, periodic, and
classical with the local continuous derivatives stated in PVG1.
The full extremal coefficient class is allowed, including arbitrary
phase dependence and arbitrary radial/base dependence.

The conclusion is a positive defect gap at every fixed oscillation
threshold, uniform for all frequencies above the lower bound. It
allows arbitrarily many temporal harmonics and sharp phase layers when
the integrated variation stays bounded.

No power modulus in nu, no constants uniform as L tends to infinity,
no result without the stated variation budget, no higher-dimensional
crossing theorem, and no resolution of the full kinetic Hölder target
are claimed. Fixed positive-threshold gaps alone do not exclude all
subpower oscillation/defect families.

## VERDICT

**NO_GAP_FOUND** in the entire frozen PVG1–PVG6 scope.

## ISSUES

No material mathematical issue found. The successful schedules may be
extremely long and have extremely small positive probabilities as the
threshold or variation parameters change. The proof retains this
dependence and does not use a uniform lower probability in those limits.

## MOST_FRAGILE_STEP_RECONSTRUCTED

### 1. The energy dependency does not require a Fourier degree

The FHG2 scalar interval realization applies pointwise to every real
periodic profile. Periodicity and local continuous derivatives make the
phase circle compact for the contact and cutoff-error arguments. The
essential sandwich extends pointwise by compact Hessian control and
tail dominated convergence. The Lyapunov function
`Phi=(1+(X+V)^2+V^2)^(p/2)` for `0<p<min(1,sigma)` places the two
contacts in a fixed structural compact set and gives the stated
comparison with compact oscillation.

For the actual cutoff process stopped at a fixed rectangle, at the
upper contact `Y=c_+-U` obeys `Y>=-e Phi`, `|Y|<=2`, and
`|E Y|<=2eT`. Hence `E Y^2<=2 E|Y|<=C_T e`. The chain rule
`A Y^2=Gamma-2Y A U` then gives the total energy estimate and
Doob gives the maximal deviation estimate. Exit overshoots are retained
and localization is removed with a moment exponent strictly larger
than p but below `min(1,sigma)`. The argument for -U is the same.
No finite temporal degree, temporal derivative bound, or variation
budget is used here. The full stable lower baseline also gives the
receiving-velocity Jensen bound even below the microscopic cutoff.

### 2. Slow passages can retain a fixed receiving interval

Fix the finite n,S,eta parameters before constructing the process.
For a desired piecewise smooth position path x_0, putting
`v_0=-a x_0-x_0'` makes the first OU equation exact. The required
velocity control is `h=v_0'+b v_0`, with finitely many additional
jumps at changes of prescribed spatial speed. On each designated
passage the target speed is the constant
`u_j=1/[S(1+j/n)]`, between `1/(2S)` and `1/S`.
Thus a fixed interval I can be traversed at arbitrarily small speed
by a finite, longer control schedule; I need not shrink with S.

Approximating the continuous control by finitely many velocity jumps
gives arbitrarily small OU path error. Choose the error below
`c eta/S`. If the actual spatial speed differs from u_j by that
amount, the reciprocal difference is at most `C S eta`; decreasing
c gives exactly PVG3.1. Endpoint margins are obtained by traversing
a slightly larger interval.

At changes of designated speed, passage windows can be chosen away
from the switching jumps. Time perturbations of those jumps therefore
preserve all passage bounds. The smaller approximation jumps inside
passages can themselves be chosen below the tolerance by refining the
partition. Their time perturbations also preserve the bounds. After
zero increments are omitted, the finite list has a strictly positive
minimum mark magnitude; choose the small-jump threshold below it.

The initial support stage is uniform over the contact compact set.
Every prescribed mark is selected from the guaranteed lambda driver,
and other proposals above the threshold are excluded. Given the
entire independent large-proposal configuration, the smaller accepted
jumps remain an even martingale with quadratic variation at most
`C Lambda T r^(2-sigma)`. Stability of the linear OU convolution
controls the maximal position/velocity error by its martingale maximum.
Choosing r sufficiently small makes the path-margin event have
conditional probability at least one half. The finite Poisson-window
probability has the stated positive product lower bound. All choices
are independent of frequency and precede the profile-specific cutoff.

### 3. Pairwise Fourier cancellation needs only an L-infinity derivative error

For j>l, let `H=t_j-t_l` and `c=S(j-l)/n`. The inverse-speed bounds
give `|H'-c|<=2S eta<=c/2`; thus H is an increasing bi-Lipschitz
map. Its inverse derivative J satisfies

`|J-1/c| <= C S eta/c^2` almost everywhere.

After changing variables to h=H(x), split J into its constant part
and the bounded error. The oscillatory integral of the constant part
is at most `2/(m omega c)`. The image interval has length at most
`(3c/2)|I|`, so the error contributes at most
`C S eta |I|/c`. No derivative of this error is taken. Hence

`|integral_I exp(i m omega H)|
 <= C n/[m omega S(j-l)]+C eta n |I|/(j-l)`.

Summing over pairs uses
`sum_(k=1)^(n-1) (n-k)/k <= C n log(n+1)`.
After division by n squared and addition of the diagonal, this gives
PVG4.1. The choices `eta<=c/[n log(n+1)]` and
`S>=C n log(n+1)/(omega_min |I|)` make every nonzero integer
Fourier mode's squared integral at most `C|I|/n`, simultaneously
for every `omega>=omega_min`. Arbitrary oscillation of H' inside
its allowed interval does not invalidate this step.

### 4. Direct discrepancy and BV comparison

For any circle arc, choose continuous piecewise linear upper and
lower envelopes of its indicator, with transition width h,
Lipschitz constant O(1/h), and total variation O(1). Their Haar
mass errors are O(h), also for short arcs or arcs with small
complements. Convolution with the degree-M Fejer kernel has uniform
error at most `C log(M+1)/(hM)`, by its first circular moment.
Adding or subtracting this error preserves pointwise domination.
The nonzero Fourier coefficients of the resulting polynomials are
O(1/m), by the variation bound. Integrating against mu minus Haar
and choosing `h~sqrt(log(M+1)/M)` proves PVG5.1 uniformly in the
arc. Atomic empirical measures cause no issue because the bounds
on the indicator are pointwise.

Weighted Cauchy--Schwarz yields

`(sum_(m=1)^M |mu_hat(m)|/m)^2
 <= (sum 1/m)(sum |mu_hat(m)|^2/m)`.

Using the Fourier estimate in x gives the `log(M+1)^2/n` term;
the squared approximation term is `log(M+1)/M`. This is PVG5.2.

For smooth periodic g, integration by parts against the cumulative
signed measure gives
`|integral g d(mu-Haar)|<=Var(g) D(mu)`.
Periodicity cancels the endpoint terms; any atom at the chosen
origin is accounted for by the cumulative function. The application
has smooth g, so no convention for simultaneous jumps is needed.
Finally
`integral_I Var(g(.,x)) dx <= L/2` follows directly from
averaging W over the receiving velocity interval.

### 5. Parameter order, random good sets, and the positive gap

With `V_*=1+8L/|I|`, the high-variation set has measure at most
`(L/2)/V_*<=|I|/16`. Choose `d_*<=nu/(32V_*)`, then M to
control the approximation term, then n to control the Fourier
sampling term, then eta and S, and finally the finite support
schedule, horizon, rectangle, and small-jump threshold. This order
is noncircular. The microscopic cutoff is selected last for the
individual profile's Hessian error.

For every successful plus or minus path, discrepancy Chebyshev
excludes at most `|I|/16`. Intersecting the complements of the
two path-dependent bad sets and the deterministic high-variation
set leaves at least `|I|/2`. On this set each empirical mean of g
is within `nu/32` of the same deterministic Haar mean.
If `e<=e_0`, the contact values differ by at least `3nu/4`.
Their empirical mean errors must therefore have sum at least
`nu/2` pointwise on the good set.

Square this last inequality, apply Jensen to the finite averages,
and integrate in x. On the right enlarge the good set to I and
drop the other path's success indicator. The unconditional energy
and maximal-deviation budgets, converted along disjoint monotone
passages using the finite speed upper bound, control these terms
by `C_E e`. No compensator is conditioned on the successful event.
Independent driving noises give probability at least p_0 squared
for the two success events. The left side is thus at least
`c nu^2 |I| p_0^2`. This proves PVG6.2 and the explicitly positive
choice of e_* in PVG6.3.

The large-error case is covered by taking the minimum with e_0.
For zero defect, repeat the argument with arbitrary positive error
parameters; the constants and support schedules remain fixed.
The contradiction then excludes positive oscillation under the
stated variation budget. No power dependence on nu follows from
the very small schedule probability, and none is claimed.

## SOURCE_AND_HYPOTHESIS_CHECKS

The FHG2 dependency was reconstructed directly and independently
audited in `finite_harmonic_gap_audit.md`, blob
`d7a80ce0f4f4d1ae72a6d3fe0c33d171188718c5`.
The actual support mechanism was also reconstructed above; its
related previously reviewed sources are `harmonic_energy_gap.md`
`d69e84bccf91096ae165d9d20d87ef871b98af1d` and
`evolving_profile_probe.md` `b17369df0bf529857f873a6aa6822b0b2318f08a`.
No external discrepancy theorem, autonomous coefficient realization,
finite temporal Fourier degree, or full-target regularity theorem is
used. The exact research target remains open.


## Final persistence typography repair, 2026-10-24

Root compared the indexed local source with the pushed tree and found one carriage-return byte in the empirical phase-circle subscript. Replaced that malformed mod token by the literal LaTeX command `\bmod`; no mathematical statement or proof step changed. The prior whole-review source remains a3aca0c6f27527f6ffbf214f97790c5e0dbaf263. The current source is 1f292e6ced9f2f0f8206dd393b796742ef801eaf. Root checked the exact byte replacement and scanned all research Markdown for other control characters; no others remain. This is a formatting/persistence correction, not a new independent mathematical audit.
