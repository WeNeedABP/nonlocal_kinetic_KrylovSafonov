# Independent audit of stopped superposition and discount removal

Date: 27 October 2026.

## Verdict and external input

**No substantive gap found in `work/segregation_superposition.md` within its stated representation scope.** The construction supplies stopped martingale laws; it does not prove uniqueness, a common Markov family, or spatial mixing.

I checked Theorem 1.5, Definition 1.1, and condition (1.18) in the primary text of Röckner–Xie–Zhang, *Superposition principle for non-local Fokker–Planck–Kolmogorov operators*: https://bibos.math.uni-bielefeld.de/preprints/19-10-562.pdf . The theorem permits measurable coefficients and degenerate jump directions. The stationary probability curve used here satisfies its weak-continuity requirement. The ordinary stable jumps, bounded-rate resets to a compact set, and drift of at most linear growth meet its stated weighted growth condition.

## 1. Stationary resurrection and Borel coefficients

The identity $\int H\phi\,d\mu=\beta(\phi)-\zeta(\phi)$, with $\beta=\eta+\xi+q\mu$ of mass one, gives the invariant probability $\pi=(\mu+\beta)/M$ after adding the symmetric flag. Averaging a test over the two flag values makes the ordinary-generator term cancel the reset term exactly.

The coefficient extensions can be chosen to satisfy the external theorem's global growth bound: take the ordinary clock coefficient zero outside the fixed bounded prestate region, apart from bounded initial-state null-set choices. The flag flip has size two, so resets can also be placed entirely in the large-jump part of the truncation convention. No problematic small-jump reset drift is needed.

Time-shift averaging does preserve the autonomous martingale problem. Uniform stable jump bounds, bounded reset rate, and bounded drift where the ordinary clock is active give tightness and exclude fixed deterministic jump times in the limit. The passage of the Borel generator is justified by the **unchanged marginal $\pi$**: bounded continuous approximants to $Gf$ in $L^1(\pi)$ have the same expected integral error for every shifted law and for the limit. Bounded past cylinder factors only multiply that error by their supremum norm. This argument would not work with merely weakly converging, varying marginals; the note does not make that substitution.

## 2. Palm cycles do not require a Markov property

The generator identifies a flag-flip counting process of intensity $b(Y_s)$, with the prescribed reset destination law. Its stationary intensity is $1/M$. On a reset-free interval, the bounded physical-time coordinate gives $\int a\le T$, hence $\int b\ge L-T$. The bounded-intensity survival exponential proves the stated exponential bound for a reset-free interval. Thus the two-sided stationary extension has finite reset cycles almost surely.

The Palm future martingale identities are valid. Enumerate resets in a bounded operational interval, apply optional sampling to the original martingale after each reset, multiply by bounded future-past cylinder tests, and sum. Expected reset count is finite. This transfers the martingale and compensator identities to the Palm law without invoking the strong Markov property.

The stationary cycle formula gives

$$

 E^\circ\int_0^S g(Y_s)\,ds=m(g).

$$

It is a stationary Palm identity, not an independent-cycle renewal theorem. Applying the first-reset compensator then gives the pre-reset endpoint law $m(bg)=\beta(g)$. The destination at the initial reset has law $\zeta$.

## 3. Reset removal and physical time

Subtracting the compensated reset-jump martingale from the $G$-martingale leaves the ordinary $aH$ martingale. At the next reset, the subtraction cancels the artificial jump to $\zeta$ and retains the pre-reset state. Every genuine velocity jump before that reset, including an exit jump, remains.

The physical clock has derivative $a$, is continuous between resets, and is nondecreasing. On a flat interval both ordinary drift and ordinary jump compensator vanish; the ordinary path is constant there. The right-inverse time change can therefore collapse flats. A genuine velocity jump that initiates a terminal flat is retained at its physical-time endpoint by the stated endpoint convention. The standard martingale time-change formula then supplies compensator $H\,dt$.

The expected cycle length equals $M<\infty$, so stopping bounded-test martingales at the next reset is justified by uniform integrability after localization. The occupation identity becomes $m(af)=\mu(f)$, and the endpoint law remains $\beta$. The resulting stopping time is not asserted to be the first exit from the outer domain.

## 4. Removing the constant discount on a strictly interior domain

On $(0,T)\times D_0$, with $D_0\Subset D$, the outer-exit and terminal measures vanish, so $\beta=q\mu$. Thus the ordinary clock rate and reset rate are $1/(1+q)$ and $q/(1+q)$, respectively, almost everywhere for operational occupation. Null-set modifications do not affect the Palm occupation identities. Per unit physical time the interior reset rate is exactly $q$.

The bounded survival exponential, stopped at interior exit and the fixed horizon, is a true martingale. Its change of measure removes the discount killing. Original kinetic martingales do not jump at a flag reset; their martingale parts are orthogonal to the compensated reset counter. Their characteristics therefore remain the original ones under the new measure. The initial law is unchanged because the density martingale starts at one.

Fubini and conditional expectation of the terminal density give the discounted occupation equality with the Palm suboccupation before the first interior exit or killing. The resulting domination by $\mu$ is in the correct direction. Consequently both exact spatial carrier separation and the universal logarithmic subcoupling bound pass to the new laws.

## 5. Scope to retain

The original even kernel is common to the two reconstructed martingale laws. Their occupations are dominated by the two segregated limiting occupations. No common Markov selection or uniqueness conclusion is required for those claims.

Positive occupation mass in an arbitrary small interior box is not itself an irreducibility contradiction. A short horizon and a small speed bound may allow genuine geometric separation of two starts. Any eventual mixing theorem must retain the sufficiently large, viable canonical box and horizon, and the prescribed common initial velocity density. The note correctly permits those constants to be fixed generously at the canonical-reduction stage; they must not be replaced by an arbitrary stopped-law class.

The representation interface is therefore closed in the stated scope. The remaining obstruction is actual spatial segregation under these reconstructed laws, rather than an unidentified hidden-history coefficient in a direct path-space limit.
