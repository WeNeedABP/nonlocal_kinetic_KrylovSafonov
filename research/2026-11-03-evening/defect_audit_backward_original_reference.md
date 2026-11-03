# Independent audit of the backward original-law reference selection

Date: 2026-11-03. Auditor: `/root/defect`.
Candidate: `root_backward_original_law_reference.md` (BOR).
Audited current frozen blob: `cd1e99a4e8b648b3cf5dd735635c72c5d169aec9`.
The earlier requested blob `fd0ad5fbd871b027ae4911b435e13ed4a728c4d7`
was read first; the current version additionally displays the first
derivative estimate and correctly assigns it to the fine Gamma bound.

Verdict: **NO_GAP_FOUND in BOR1--7 at the stated auxiliary scope.** The
construction, uniform additive tests, original-source Jordan algebra and
cross-reference overlap are valid. The final Jordan mass remains unpaid.
The result is not a proof of the unrestricted target.

## ABR1. Retained data and the actual-law convention

The two actual conservative laws are given. Their rows may depend on the
entire retained history and are never constructed from a merely Borel
coefficient without an existence premise. The common clipped profile is
jointly continuous, takes values in `[0,1]`, and has the exact original-law
wrong-color, continuous finite-variation source and receiving-energy
budgets used by EMR. The terminal F is common but need not equal the terminal
profile. Its actual terminal error is explicitly retained as `e_F`.

These are the same inputs used in the audited EMR/ERC/CPT interfaces.
In particular the reference is not used to evaluate an original energy,
and a CPT stop/death error is not reset to `O(alpha)`.

## ABR2. Uniform smoothing for all admissible deterministic additive rows

For one deterministic measurable even multiplier a, its independent
increments exist from the symmetric Levy exponent. Write
`a=lambda+(a-lambda)`. The second term is a nonnegative deterministic
Levy row, so the future phase noise can be realized as the independent sum
of a fixed isotropic stable kinetic baseline and a residual additive noise.

Conditioning on the residual future noise only translates F in terminal
phase. This preserves both its range and its global same-time kinetic
alpha seminorm. Every baseline derivative estimate therefore holds with
the SAME bound after averaging that translation. In particular the current
velocity derivative is the terminal direction `h D_x+D_v`, where `h=1-t`;
the spatial receiving displacement has not been discarded.

For completeness, the stable-baseline Gaussian-mixture argument is sound.
The subordinator's masses on two disjoint separated time intervals give
a lower bound for the conditional phase covariance by their minimum times
a fixed positive matrix. Its total mass gives an upper bound. All inverse
moments of the two positive masses are finite by their stable Laplace
transform. Positive moments needed by the weighted derivative calculation
are strictly below the subordinator order. A fixed Holder split, for
example with exponent two, is uniform when `alpha<=alpha_0<sigma/2`.
Whitening the Gaussian, subtracting the terminal constant and scaling then
give the first and second current-velocity derivative bounds in BOR4.

The mark splits can be checked explicitly. If `|w|<=h^(1/sigma)`, the first
derivative pays `|Delta_w u|^2` and the Hessian pays `|delta_w^2 u|`. If
`|w|>=h^(1/sigma)`, then

\[
 (h|w|)^{1/(1+\sigma)}\le |w|,
\]

so the terminal kinetic modulus gives `|Delta_w u|<=C|w|^alpha` for
the actual shift `(h w,w)`. The integrals from this split are respectively

    C h^(-1+2alpha/sigma),    C h^(-1+alpha/sigma).

The constants stay bounded as alpha tends to zero within the fixed strict
range; their time integrals retain the explicit reciprocal-alpha factors.

On a compact preterminal strip, spatial derivatives and the additive
generator are uniformly bounded, and the free-coordinate mild formula
gives an absolutely continuous time dependence. The almost-everywhere
time equation is valid as a continuous spatial test identity, not merely
outside a phase-Lebesgue null set that might be charged by an actual law.
Equivalently it can first be tested after temporal smoothing and then
passed using the uniform preterminal derivative envelopes. Localization
pays the transport term, and the full-horizon generator and energy bounds
pay the terminal limit. This reconstructs the exact original Dynkin
identity BOR5 for time-measurable a. No derivative of a is used.

## ABR3. The backward recursion is noncircular

At step j the row on all later intervals is already known, so the value
`u_n(t_(j+1),.)` is known. The sign test on `[t_j,t_(j+1))` uses only this
known function, the deterministic earlier marginal laws, and c at t_j.
After choosing the interval row, its deterministic additive evolution
constructs the previous value. Hence there is an actual finite recursion,
not a fixed-point assumption disguised as a definition.

The row is even because every centered receiving second increment and
the coarse indicator are even. The fallback value lambda is admissible
both on zero signs and outside the coarse region.

The weighted control measure

    dt (1 wedge |w|^2) nu(dw)

is finite. Its L1 space is separable, so bounded multipliers admit a
weak-star convergent subsequence. The limit preserves the interval and
evenness constraints. For every fixed t and Fourier pair, the function

\[
 1_{[t,1]}(s)
 {\cos((\eta+(1-s)\xi)\cdot w)-1\over1\wedge|w|^2}
\]

is an admissible integrable test against this finite measure. Thus weak-star
convergence gives exactly the future-noise exponent for the limiting a.
The limiting characteristic function is that of the indicated additive
noise, by the same upper stable bound. This identifies every fixed-t
future law, not only the terminal marginal of some different process.

Uniform upper-row moment/tail bounds give tightness for the whole family.
Coupling increments over the changing lower endpoint, or the small/large
mark split, gives equicontinuity of the future-noise laws. Translation
equicontinuity follows from the fixed terminal modulus. Consequently the
translated expectations converge locally uniformly in phase and time
on compact preterminal sets to the continuation for the limiting row.
For fixed alpha this also follows by a compact net of phase/time points.
No estimate uniform at alpha zero is required.

## ABR4. Strong convergence of the delayed sign statistic

Each actual marginal curve is narrowly continuous, because its path is
cadlag and its jump compensator has no deterministic-time atom. On a
compact time interval the curves are uniformly tight. Joint continuity
and boundedness of c, and the local uniform convergence and boundedness
of u_n, therefore pass all expectations of the receiving increments on
compact mark annuli. The replacement of t by the left grid time and of
u_n(t) by u_n at the right grid time costs a quantity tending uniformly
to zero on such compact preterminal sets.

The remaining coarse indicator converges almost everywhere. Its only
boundary is the sphere `|w|=r_alpha(1-t)`, which has zero mark measure for
each positive remaining age. Dominated convergence on a compact annulus
then gives the needed strong L1 convergence of A_n. One should not claim
uniform convergence of these discontinuous indicators; the stated strong
convergence is the correct one.

For a bounded nonnegative test supported on that compact set,
`(a_n-b)A_n>=0` passes to the limit: the bounded rows pay the L1 error
in A_n, and the remaining product with A is a fixed weak-star test.
Taking b to be each endpoint of the interval proves the sign selection.
Off the coarse region, the left-grid cutoff is no smaller than the
current cutoff, so the approximants already equal lambda there apart
from irrelevant grid boundaries. The limiting off-region assertion also
follows by indicator convergence.

Finally, for fixed alpha and rho,

\[
 \int_0^1r_\alpha(1-t)^{-\sigma}dt
          ={2\over\alpha}\rho^{-\sigma}<\infty.
\]

This and the bounded range of `u-c` pay the full terminal and mark
exhaustion. The construction never uses an unproved uniform-alpha
terminal compactness statement. Its dependence on deterministic law
curves is offline; no actual path is conditioned on its future.

## ABR5. Jordan masses and EMR are both under the original laws

On the disjoint union of the two labeled source spaces, the signed
response is `+delta_w^2(u-c)` on label one and its negative on label zero.
The P and N in BOR10 are exactly the positive and negative masses there.
This convention is necessary when the same phase point can carry
different history-dependent rows.

Inserting each source's own k gives
`B<=Lambda P-lambda N`. If `A=P-N>=0`, the selected reference is Lambda
and the remaining expression is at most `(Lambda-lambda)N`. If A is
negative it is at most `(Lambda-lambda)P`. The zero case has P=N and
allows any selected row value. This proves the stated factor-one-half
generator bound in BOR12.

For a common state row, pushing the signed response to phase space can
reduce its total variation. The inserted k can then be factored through
that push, so the smaller phase-space Jordan version is valid. This
reduction would not be justified for two arbitrary conditional history
rows; BOR correctly retains the disjoint-source version unconditionally.

EMR's original-color entropy and receiving-mass bootstrap do not depend
on the chosen additive row. Its coefficient difference is paid by
`|k_i-a|<=C k_i`; its fine additive-test term uses only the derivative
bound already proved uniformly above. Therefore the displayed rho choice
and the vanishing error at `sigma<1` apply uniformly to BOR's selected
reference. Absolute integrability on the coarse region also permits the
even conversion between first and centered second receiving increments.
The actual continuous finite-variation source remains the one in BOR1.

## ABR6. Two different references still have a uniform common endpoint part

For each deterministic additive row split off the SAME lambda isotropic
kinetic baseline. On an event of fixed positive probability, the baseline
subordinator has positive mass in two separated time intervals and bounded
total mass. The conditional Gaussian covariance then has eigenvalues
between two fixed positive constants. Its density has a uniform positive
lower bound on each fixed compact phase ball.

The residual additive noise has a uniform positive moment of any chosen
order below sigma, or equivalently a uniform upper tail bound. At least
half its mass therefore lies in one fixed phase ball, independent of the
particular deterministic row. The compact initial phases, with their
deterministic free flight, enlarge that ball by only a fixed amount.
Convolution proves that EVERY reference endpoint law in this class
dominates the same positive multiple of Lebesgue measure on a common
unit phase ball. The two rows need not agree with each other.

For the common terminal F, the signs in the overlap comparison are

    Q_0 F=E_0 F-d_0,
    Q_1(1-F)=E_1(1-F)+d_1.

Thus their sum is `e_F+d_1-d_0`, as stated. With separate references the
lower branch chooses the MINIMIZER of aA. The lower ellipticity bound
`B>=lambda P-Lambda N` then gives the upper bound for `-R_0`; the upper
branch retains the maximizing choice. This reconstructs BOR16 without
assuming that its new tests are numerically ordered relative to BOR15's.

## ABR7. Exact result and remaining obligation

BOR pays a genuine backward deterministic selection and moves the
remaining continuation-error Jordan expression entirely into original
occupation. It avoids the original-to-reference occupation transfer
needed by the different forward PCR construction. It also legitimately
permits label-specific deterministic additive tests with uniform endpoint
overlap.

Neither the sign selection nor the endpoint overlap bounds the final
nonnegative Jordan term. The small energy of c is not an energy or
curvature bound for `u-c`. AWO/BCMO do not refute a normalized sharp-family
estimate, but they do forbid replacing this missing step by an unrestricted
absolute-curvature assertion. The audited outcome is the stated exact
sufficient gate, with the full target still unresolved.
