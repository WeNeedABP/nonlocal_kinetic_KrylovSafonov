# Independent audit of the variable-reference stability counterexample

## CANDIDATE_VERSION

Complete VRS1–VRS7 in `variable_reference_stability.md`, frozen Git blob
`7b1691cdb0d66a297c0daef5c15e742d4bc11ea3`.

The initial review packet was blob
`9b70d1ff37230f8400b2bd6d6423d351d33eb2f2`, containing VS1–VS6. The author
then supplied blob `534eb97c1dcdb5bfd12b87e3aaedb3a906a7246a`, which renamed
the labels VRS and added VRS7. The reviewer read that complete revision and
included the strengthening in this audit. The final revision explicitly
adds separated old-shell assumptions to VRS3. Reversing that one paragraph
change reproduces blob `534eb97c1dcdb5bfd12b87e3aaedb3a906a7246a`; this
was verified by computing the Git blob hash. The verdict below concerns
the complete final version, including VRS7.

## REVIEW_MODE_AND_ACTUAL_PROVENANCE

Separate spawned LLM reviewer, not the candidate author. The reviewer
performed summary-first recovery, reread the exact target and active
checkpoint, and verified the research procedure unchanged at
`64805277286a091ae28f0cbea6b485e5fb8ce8d3`; it had previously been read
in full. The reviewer read the complete candidate, IM1's complete
construction/core/two-scale proof, N8a's finite-time argument, and CC4.1's
exact quantifiers. A separate child reviewer reconstructed VRS3–VRS4 and
then VRS7. That child inherited the present task context; this is not
claimed to be a pristine blinded review. Author status and prior project
audit labels were visible but were not used as mathematical evidence.

The main reviewer independently checked the microscopic moments, shell
admissibility, conditioning and time limits, finite frequency choices,
bounded-perturbation cutoff passage, and real-space endpoint cost. The
reviewer requested one hypothesis clarification and did not edit the
candidate. This is written LLM scrutiny, not formal verification or
expert certification.

## SCOPE_CHECKED_AND_NOT_CHECKED

For each fixed `d=1`, `0<sigma<2`, `0<lambda<Lambda`, and
`0<gamma<min(1,sigma)`, the construction gives actual pairs in the fixed
ellipticity interval, smooth in base velocity and Borel/even in increments,
with a common positive constant-`lambda` small-jump cutoff for each pair.
Their coefficient sup-distance tends to zero, while their time-one
kinetic endpoint laws from the same point have a fixed positive lower
bound in the stated fractional transport cost. VRS7 additionally permits
pointwise nonnegative perturbations and a varying old reference with two
increment cells before cutoff repair and three afterward.

The conclusion excludes a stability modulus uniform over that reference
family. It does not assert discontinuity at one fixed reference with
constants depending on its full coefficient profile. It does not refute
starting-point Holder regularity, the target estimate, or every possible
contrast-continuation mechanism. The construction is in dimension one;
no other-dimensional extension is certified here.

## VERDICT

**NO_GAP_FOUND** in complete VRS1–VRS7 at the final frozen version.

## ISSUES

The first VRS3 wording only said to fix finitely many old frequencies.
Arbitrary repeated or overlapping shells would not automatically preserve
nonnegativity of the displayed generator. The actual construction always
uses separated old shells. At the reviewer's request, the final statement
now explicitly requires positive integers with `n_1>2` and
`n_(i+1)>2n_i`, or the empty list. This repairs the standalone lemma's
hypothesis without changing the construction or its conclusion.

No other material gap was located. In particular, the coarse gate is never
differentiated, no stationary initialization is assumed, and the many
frequencies are chosen through finite successive limits rather than a
simultaneous independent-phase assertion.

## Microscopic invariant laws and the amplified gate

For each single-shell microscopic operator, there is an additive stable
small-jump process interlaced with finitely many state-dependent proposals
above a fixed threshold. Its coefficient is smooth in the state. This
constructs a Feller process on the compact circle and yields invariant
probabilities by time averaging.

For increments in `[2pi,4pi)`, the coefficient is the constant `a`.
Their periodized kernel contains a fixed positive constant density in
the destination, giving a state-independent uniform reset component.
Coupling that component makes invariant probabilities unique. The
stable convolution generator has trigonometric polynomials as a core
by Fejer approximation in its graph norm; bounded shell perturbations
preserve this core. Thus annihilation on those polynomials identifies
the invariant probability. The Fourier recursion with bounded shell
multipliers and finitely many frequency shifts successively gains powers
of Fourier decay, so the asserted smooth invariant densities also follow.
These facts apply to both signs and to `M_eta` in VRS7.

For `M_+`, stationarity of `cos y` gives

\[
-ac_\sigma\int\cos y\,d\pi_+
=\eta q(1)\int\cos^2y\,d\pi_+.
\]

Stationarity of `cos(2y)` bounds its mean in absolute value by
`eta q(2)/(ac_sigma 2^sigma)`. Hence the displayed positive mean of
`psi=-cos` is at least `eta q(1)/(4ac_sigma)` for sufficiently small eta.
Translation by pi conjugates the two microscopic generators and reverses
this mean. Under independent product measures, Chebyshev gives exactly
the bounds in VRS2.4; `N>=64/m_eta^2` is more than enough for a gate
expectation difference of `3/4`.

For VRS7, the added constant shell term changes the frequency-one
diagonal to `ac_sigma+eta q(1)`. Direct stationarity gives

\[
m_\eta=
\frac{\eta q(1)}{2(ac_\sigma+\eta q(1))}
\left(1+\int\cos(2y)\,d\pi_\eta\right),
\]

and the second-mode bound has denominator
`ac_sigma 2^sigma+eta q(2)`, as written. Thus `m_eta>=c eta>0` for small
eta. The Haar mean of `psi` is zero. With the new gate threshold, the
Haar failure estimate is `16/(N m_eta^2)` and the biased-law failure
estimate is `4/(N m_eta^2)`. At `N>=128/m_eta^2`, their difference is at
least `1-20/128>3/4`. The constants and signs of both versions check.

## MOST_FRAGILE_STEP_RECONSTRUCTED

### Low modes, conditional fast law, and point-mass initialization

Fix the old list, eta, and the smooth coarse gate `A(v,y)`. For every fixed
integer `k`, the full generator applied to `e^(ikv)` is bounded uniformly
in the new frequency `n`. The newest shell contributes at most
`eta C_sigma k^2 n^(sigma-2)`, or twice this in VRS7. The old-shell
rates are fixed, and the coarse term is bounded by
`kappa ||L_M e^(ikv)||_infinity`. Therefore each Fourier moment is
uniformly Lipschitz in physical time, including at time zero.

Compactness of the circle and diagonal Arzela–Ascoli extraction give
weak convergence uniformly in time against every continuous fixed test,
after taking a subsequence. Its initial law is still exactly the prescribed
`mu_0`, including when `mu_0=delta_0`. This argument does not start from
an invariant law or discard an initial interval.

Lift the spacetime measures to `(t,v,nv mod 2pi)`. Every lift has the
same time marginal `dt`, so every weak limit has that marginal and has
no time-endpoint atom. Test the original equation against
`zeta(t)e^(i(k+ell n)v)` and divide by `n^sigma`. The fixed old-shell
operators and the coarse operator vanish after this division. Indeed,
even on these high-frequency tests,

\[
\|A(v,nv)L_M e^{i(k+\ell n)v}\|_\infty
\le 2\int_{3\le|w|<4}\nu(dw),
\]

independently of n. Its rapidly varying coefficient is not differentiated.
The compactly supported temporal derivative term also vanishes. The
remaining multipliers converge to

\[
|k+\ell n|^\sigma/n^\sigma\longrightarrow|\ell|^\sigma,
\qquad q_n(k+\ell n)/n^\sigma\longrightarrow q(\ell).
\]

For the signed version the limiting identities are

\[
\int\zeta(t)e^{ikv}
\left[ac_\sigma|\ell|^\sigma e^{i\ell y}
 +e\eta q(\ell)\cos y\,e^{i\ell y}\right]
\,d\widetilde M=0.
\]

Disintegrate the limit relative to its `(t,v)` marginal `dt mu_t(dv)`.
The products of time tests and Fourier tests in v determine finite signed
measures on this base. Using countably many such tests and every integer
ell shows that almost every conditional y-probability annihilates the
microscopic generator on all trigonometric polynomials. The core and
uniqueness argument above forces that probability to be `pi_e`.
Thus the lifted limit is `dt mu_t(dv) pi_e(dy)`.

In VRS7, the old side has only `aL_0` in this high-frequency limit, giving
Haar measure. On the new side, the constant part of the newest shell adds
`eta q(ell)` to the diagonal, while the cosine part produces the neighboring
Fourier modes. These are precisely the identities for `M_eta`, so the
same reasoning gives its invariant law. All earlier shells remain fixed
bounded-rate terms during this step.

Now pass to the original integral equation for a fixed Fourier mode.
The newest-shell contribution vanishes, and the gate term is averaged
against the identified fast law. An integral up to any specified time
is permitted: its indicator discontinuities lie on slices of zero
limiting measure because the time marginal is dt. Alternatively, they
can be approximated by continuous time cutoffs with uniformly small
error. The limiting slow curve solves the averaged forward equation
with the original initial trace.

For clarity, forward uniqueness here needs no regularity theorem for a
rough limiting kernel. Write the averaged generator as `aL_0+B`, with
fixed bounded `B` on continuous functions. Testing against the free
backward convolution semigroup first for Fourier polynomials gives
the variation-of-constants identity. Uniform approximation extends it
to all continuous tests. The total variation distance between two
solutions is then bounded by `||B||` times its time integral, and
Gronwall gives uniqueness. Thus every subsequence has the same limit,
and terminal-time moments converge. No convergence of the terminal
fast phase itself is asserted or needed.

### Finite nested choices, rather than a simultaneous phase limit

Fix eta and its finite integer N. For each of the two laws, let `rho_i`
denote its microscopic invariant law: `pi_+` and `pi_-`, or Haar and
`pi_eta`. Define the partially averaged gates

\[
A_j^i(y_1,\ldots,y_j)
=\int\Phi_N(y_1,\ldots,y_N)
  \prod_{r=j+1}^N\rho_i(dy_r),\qquad 0\le j\le N.
\]

These gates remain smooth and take values in `[0,1]`. Let `G_j^i` be
the generator with the first j microscopic terms and coarse gate
`A_j^i(n_1v,...,n_jv)`; on the old side of VRS7 those microscopic
terms are absent. Then `G_0^i=aL_0+kappa p_i L_M`. For earlier
frequencies fixed, the reconstructed averaging lemma gives convergence
of the time-one cosine expectation of `G_j^i` to that of `G_(j-1)^i`
as `n_j` tends to infinity.

Choose `n_1>2`, then `n_2>2n_1`, and so forth, so that the difference
at step j is at most `D_*/(8N)` for each of the two laws. There are
only two convergence requirements at each step, so a common frequency
can satisfy both. Telescoping gives a total error at most `D_*/8`
for each law. At step N the partially averaged gate is the original
common gate. This produces actual finite frequencies without a
simultaneous limit or a quantitative homogenization rate.

## Fixed interval, macroscopic separation, and cutoff repair

The separated microscopic shells do not overlap one another or the
coarse shell. Since `a=lambda+2kappa`, `eta<kappa` in the signed version
and `2eta<kappa` in VRS7 give every stated pointwise ellipticity bound.
The common coarse gate cancels in the coefficient difference. Hence
the signed pair differs by at most `2eta`, and the VRS7 difference
lies pointwise in `[0,2eta]`, regardless of N or the frequencies.

For an additive effective law from zero, the time-one cosine expectation
is `exp(-ac_sigma-kappa p_i q_M)`. The mean value theorem and
`p_1-p_0>=3/4`, with both probabilities in `[0,1]`, give

\[
D_*=(3/4)\kappa q_M e^{-ac_\sigma-\kappa q_M}>0.
\]

This constant depends on the fixed interval and sigma, not on eta or N.
The two finite-frequency errors cost at most `D_*/4`, leaving
`3D_*/4` before the final cutoff repair.

After these finite choices, all microscopic perturbation operators
and the gate form one fixed bounded operator `B_i`. Replacing the
common coefficient a by lambda only for `|w|<delta<1/n_N` leaves
`B_i` unchanged. The new translation-invariant base generator is
`A_delta=lambda L_(|w|<delta)+a L_(|w|>=delta)`. For a Fourier mode,
the difference from `aL_0` is bounded by
`C k^2 delta^(2-sigma)`. Its convolution semigroups therefore converge
uniformly on bounded time intervals on Fourier polynomials, and then
strongly on all continuous functions by contraction and uniform
approximation.

For the bounded perturbation series, every term converges strongly,
by repeated integration and strong convergence on compact subsets
of the continuous-function space. The norm bound
`T^m ||B_i||^m/m!` controls its tail uniformly in delta. Thus the
perturbed semigroups also converge. The norm `||B_i||` may be enormous
and depend on the already fixed list; no uniform bound in that list
is needed because delta is chosen only afterward. One common delta
can make each final cosine error at most `D_*/8`. The remaining gap
is at least `D_*/2`, as claimed.

## Real kinetic realization and the Wasserstein lower bound

The final real-velocity coefficients are periodic and equal lambda
below a positive cutoff. They give a literal additive small-jump Levy
process interlaced with finitely many dominating proposals on bounded
time intervals. This retains infinitely many additive small jumps;
the phrase finite-proposal construction does not claim finite total
activity. Projection modulo `2pi` solves the circle generator, so
the cosine expectation gap is unchanged on real velocities.

Evenness and the uniform upper bound imply a tail estimate for the
velocity path maximum from zero. Split at jump size R: the probability
of a larger jump is at most `C Lambda T R^(-sigma)`, while the accepted
smaller jumps have zero compensated drift and quadratic variation at
most `C Lambda T R^(2-sigma)`. Doob's inequality gives a bound of the
same order for their path maximum exceeding R. Hence path moments of
every positive order below sigma are finite. With
`X_t=integral_0^t V_s ds`, the corresponding integrated-velocity
moments are finite as well. This supplies a finite-cost independent
endpoint coupling for the cost in VRS1.

For every pair of real velocities and every admissible gamma,

\[
|\cos v-\cos v'|\le\min(2,|v-v'|)
\le2|v-v'|^\gamma\le2c((x,v),(x',v')).
\]

The expectation gap of at least `D_*/2` therefore yields a cost of
at least `D_*/4` for every endpoint coupling. Choosing any sequence
of sufficiently small eta decreasing to zero, and completing all
finite choices separately for each eta, proves the asserted sequence
with one fixed positive lower bound.

## SOURCE_AND_HYPOTHESIS_CHECKS

The load-bearing project sources were inspected at these hashes:

- `invariant_measure_probe.md`:
  `f22ffbe3a23fadbd6957aa7de4a4d280f2e1c676`; IM1 construction,
  invariant uniqueness/core, and two-scale proof read directly.
- `source_checks.md`:
  `0431ed1fe2049231618fa32c3eb9c891c7ec61e6`; N8a read directly and
  its initial-law and gate extensions reconstructed above.
- `contrast_continuation_probe.md`:
  `393a2de6914f87830610b21b7fc65e60430d9547`; CC4.1's uniformity
  and allowed signed perturbations checked against the conclusion.
- `finite_partition_holder.md`:
  `53df0f3e5eb3f80d3f826ce9323b18d2f68463dc`; FP1's exact statement
  inspected for the final contextual reference-family claim. Its
  full Holder proof is not re-audited here and is not needed for
  the constructed endpoint separation itself.

VRS7's old kernel has exactly the coarse shell and its complement
before repair. After repair the additional small ball is a third
symmetric increment cell. All geometry is independent of the base
point, and the smooth gate is bounded in the prescribed interval.
Thus it falls within the inspected fixed-cell-count statement. The
reference changes with eta; this is allowed when refuting an estimate
uniform over the whole reference family. It does not refute an
estimate for one specified reference with profile-dependent constants.

No external theorem beyond the elementary process, Fourier, compactness,
and bounded-semigroup facts reconstructed here is load-bearing. No
unproved full-target regularity, infinite-shell existence, or uniform
mixing rate is used. The resulting contradiction is to CC4.1's
cutoff-uniform operator-stability premise, including the nonnegative
perturbation variant. The full kinetic Holder target remains unresolved.


## Root addendum: VRS8 small-noise strengthening

REVIEWED_VERSION: variable_reference_stability.md, blob88f7f8ba2e73634805bc5db12243e4e862e49b84. This addendum covers only VRS8; the prior separate-worker VRS1–VRS7 review above is unchanged. Root read and reconstructed VRS8 on2026-10-24, using the already checked VRS7 finite nested choices. Root had discussed the perturbation obstruction with the author; this is a disclosed shared-discussion check, not a fresh blinded review.

VERDICT: NO_GAP_FOUND for VRS8's precise uniform-over-varying-references claim. The finite nested frequency choices allow an arbitrary lower bound for the first frequency, while preserving the terminal separation. Shell separation n_(j+1)>2n_j makes the second-moment series geometric with ratio2^(sigma-2)<1. The common small-jump repair cancels exactly in the coefficient difference. Evenness removes the linear Taylor term, giving the displayed half-second-derivative bound. The additional accepted finite-channel jump sum has zero compensated drift and predictable square bracket bounded by the same uniform second-moment integral; Doob's inequality yields the factor4T. For sigma<1 the first absolute-moment series has ratio2^(sigma-1)<1 and bounds the expected total variation.

The reference channel in the new process is evaluated at the new state. It is therefore essential, and correct, that VRS8 does not identify the full process difference with the added martingale. Neither the generator convergence on C2 tests nor the vanishing added-noise variation proves a same-kernel starting-point counterexample. No extension of the conclusion to a single fixed reference is claimed.
