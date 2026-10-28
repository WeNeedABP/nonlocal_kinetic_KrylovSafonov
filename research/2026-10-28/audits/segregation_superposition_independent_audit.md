# Independent audit: stationary resurrection and stopped kinetic superposition

27 October 2026. ## Scope, provenance, and verdict

I independently reconstructed `work/segregation_superposition.md`, Sections 1--7, after the same-law mixing worker wrote it. The reviewed version has SHA-256 `1b5b43be1924afce774b7b77d7ffce36e8273d26933dd909e8c6d8a8c4637017`. I had previously audited its common weak-forward-equation input, but did not author the resurrection, Palm-cycle, or interior-unkilling construction.

I also opened the primary paper of Röckner, Xie, and Zhang, *Superposition principle for non-local Fokker--Planck--Kolmogorov operators*, specifically Definitions 1.1 and 1.3, condition (1.18), and Theorem 1.5:

https://bibos.math.uni-bielefeld.de/preprints/19-10-562.pdf

**Verdict: no substantive gap found, conditional on that published superposition theorem and on the exact nonnegative common forward identity stated in the candidate.** The construction does supply stopped martingale representations and genuine first-exit laws on strictly interior domains. It does not give uniqueness, a common Markov family, strong Feller regularity, or the missing no-segregation theorem.

The proofs below record the potentially fragile interfaces rather than merely restating the assertions. This remains a mathematical review by a separate LLM worker, not formal verification or external peer review.

## 1. The occupation identity and stationary measure

The mass test is legitimate. Choose smooth cutoffs equal to one on the bounded prestate support, with their velocity cutoff tending to infinity. Their transport derivative vanishes on the prestates, and the collision contribution is `O(R^(-sigma))`. Tightness of the finite endpoint measures permits their cutoff limits. Thus

$$

 \beta=\eta+\xi+q\mu\ge0,\qquad\beta(1)=1,
 \qquad\int H\phi\,d\mu=\beta(\phi)-\zeta(\phi).

$$

With `m=mu+beta`, the Radon--Nikodym weights `a=dmu/dm`, `b=dbeta/dm` satisfy `a+b=1` almost everywhere. They can be chosen Borel, in `[0,1]`, and with `a=0` outside the bounded prestate support; changing their values on an `m`-null set affects none of the stationary identities. Initial states that are `m`-null may be assigned convenient values within the same bounds.

For a test on the two flags, averaging over the signs makes the ordinary contribution equal to `beta(bar f)-zeta(bar f)`, and the reset contribution its negative. Hence `pi=(m/M) tensor fair_flag` annihilates `G` exactly. No invariance or Markov property was assumed to prove this stationary forward equation.

The spatial exit support is bounded in the canonical input. If the construction is read as an abstract theorem using only (2.2), this fact also follows from (2.2): tests supported at spatial points outside the closure of the prestate box have zero generator contribution, and positivity forces the exit measure to vanish there. This observation supplies the bounded spatial support used in the later compact-containment argument.

## 2. Applicability of the nonlocal superposition theorem

The RXZ theorem allows a Borel drift and a state-dependent Lévy measure, including degenerate jumps supported in only some coordinates. A constant probability-valued curve is weakly continuous. Its stationarity identity is exactly the required weak equation.

For the ordinary velocity channel, the small-jump second moment is uniformly bounded by `C Lambda`, and the logarithmic large-jump moment is finite for every `sigma>0`. The physical drift has linear growth globally and is bounded wherever the ordinary clock runs. It can be made zero outside the bounded prestate support by the Borel choice of `a`.

The reset rate is at most one. A reset displacement has magnitude at most a fixed constant plus a fixed multiple of the current Euclidean state magnitude, so its logarithmic moment divided by the RXZ growth scale is uniformly bounded. On the actual flag set its flag increment has magnitude two, and hence is outside RXZ's small truncation radius; more generally, any bounded-rate truncation correction is bounded. A measurable extension away from the two flag values can be chosen with the same growth bounds.

Thus condition (1.18) holds. RXZ supplies a càdlàg martingale law with marginal `pi` at every operational time. It does not supply stationarity of the entire path law; the separate averaging argument is necessary and is correctly included.

## 3. Stationary path law and the Borel-generator limit

Every deterministic time shift of the RXZ law solves the same autonomous martingale problem. This follows from the original martingale identities under the shifted filtration, without a Markov property. Averaging those shifts preserves both the martingale identities and the one-time marginal `pi`.

The tightness estimates are sufficient. The reset count has rate at most one, regardless of the reset's possible size. Ordinary jumps exceeding a fixed `epsilon` have bounded rate `C Lambda epsilon^(-sigma)`. The centered smaller jumps have bracket rate at most `C Lambda epsilon^(2-sigma)`. Ordinary drift is bounded on its active support. These give uniform stopping-time increment estimates.

Compact containment follows from the tight initial marginal, bounded reset destinations, bounded physical-time and position coordinates, and the large-jump tail. An ordinary velocity jump to magnitude greater than `R` starts at a bounded active prestate, so it requires a jump of magnitude at least `R-C`. If a path is in the unbounded exit-velocity support, the ordinary rate is zero there almost everywhere in operational time; it can wait and reset but cannot accumulate additional ordinary motion there. Càdlàg paths and the closed marginal support make these statements pathwise outside null sets.

The same uniform increment estimates exclude jumps at fixed deterministic times in weak limits. One may alternatively first identify constant marginal `pi` at almost every time from time-integrated convergence and then use right continuity to identify it at every time.

For each compact smooth test, `Gf` is bounded Borel. Its approximation by bounded continuous functions in `L^1(pi)` is the essential closure step. Every approximating path law has exactly the marginal `pi`, so its expected time-integrated error on an interval of length `L` is exactly `L ||Gf-g||_(L^1(pi))`. The limiting law has the same marginal and obeys the same error estimate. Bounded past cylinder factors only multiply this error by their supremum norm. Continuous approximants pass through Skorokhod convergence, first at continuity times of the coordinate evaluations; the martingale identities then extend by the usual monotone-class and right-continuity arguments.

Thus the Borel generator genuinely passes to the limit. This step would fail for an arbitrary sequence having only weakly convergent marginals, but that is not the situation here.

The Cesàro shift difference is at most `2h ||F||/N`. Passing it first for bounded continuous cylinders and then extending establishes stationarity. A two-sided stationary extension is available from the stationary finite-dimensional distributions and retains càdlàg paths locally.

## 4. Reset characteristics, recurrence, and Palm sampling

The martingale problem identifies the semimartingale jump characteristics. Resets are precisely the jumps that flip the flag, so they form a simple finite-intensity marked point process with compensator

$$

 b(Y_s)\,ds\,\zeta(dy')

$$

for the new physical state, together with the opposite flag. Ordinary jumps do not flip the flag. This distinction prevents ambiguity even if a reset happens to leave the other coordinates unchanged.

The stationary reset intensity is `pi(b)=beta(1)/M=1/M`.

On a reset-free operational interval of length `L`, the physical clock increases by `integral a ds` and remains in `[0,T]`. Since `a+b=1` along almost every occupied time,

$$

 \int b(Y_s)ds\ge L-T.

$$

The claimed survival bound is valid even though `b(Y_s)` is adapted and state dependent. The stopped process

$$

 e^{\int_0^L b(Y_s)ds}\,1_{\{\text{no reset by }L\}}

$$

has expectation one, by the counting-process compensator; boundedness of `b` on a finite interval makes the local martingale a true martingale. On the no-reset event the exponential is at least `e^(L-T)`. This proves the stated bound `P(no reset) <= exp(T-L)`. No false conditional-Poisson formula is needed.

In particular, the stationary point process has finite gaps and infinitely many resets in both time directions. It has no accumulation of resets in a bounded interval because its intensity is bounded.

The Palm law in (4.4) is normalized correctly by `ell=1/M`. Its post-reset initial state has distribution `zeta`, using the marked compensator. The cycle formula

$$

 \pi(g)=\ell E^\circ\int_0^Sg(Y_s)ds

$$

follows by assigning each operational time to its preceding reset and applying the stationary Campbell identity. It does not require independent cycles, a renewal property, ergodicity, or a strong Markov family.

Post-reset martingale identities remain true under the Palm law. For each enumerated reset time, optional sampling shifts the original identities past that stopping time; the event that the reset is in `(0,1]` is measurable at that reset time. Summing is integrable because the expected number of such resets is finite. This justifies using the next-reset compensator under the Palm law.

Consequently

$$

 E^\circ\int_0^Sg(Y_s)ds=m(g),\qquad
 E^\circ f(Y_{S-})=E^\circ\int_0^Sb(Y_s)f(Y_s)ds=\beta(f).

$$

The mass and endpoint normalization are exact.

## 5. Physical time change, including the zero-clock set

During a Palm cycle the physical-time coordinate is continuous, starts at zero, and has derivative `a`. A flat clock interval has zero ordinary drift and zero ordinary jump compensator. There is also no reset before the next-reset time. Therefore the ordinary phase coordinates are constant on each such interval. The inverse clock can collapse these intervals without changing the phase path.

This covers endpoint holding as well. If an ordinary exit jump lands in a state with `a=0`, the clock may stay flat until the artificial reset. Assigning the pre-reset endpoint retains that original exit jump at the terminal physical time. It does not include the artificial reset back to `zeta`.

Subtracting the compensated reset-jump martingale from the full `G`-martingale and stopping at the next reset leaves the ordinary `aH`-martingale, with its value at the pre-reset state. The inverse clock converts `a ds` to physical `dt`, hence converts its compensator to `H dt`. Standard stopped time-change arguments apply to these bounded-test martingales; localizations handle any endpoint velocity overshoot.

The resulting path is càdlàg through its assigned terminal value. The exact change-of-variables identity gives occupation `m(af)=mu(f)`, and the pre-reset endpoint has law `beta`. Thus Theorem 5.1 is justified as a randomized stopped superposition result.

It is appropriate that the candidate does not identify this stopping time globally with first exit from `D`: limiting live mass on the outer boundary can obstruct that identification.

## 6. Interior removal of discount killing

On `(0,T) x D_0`, with `D_0` compactly contained in `D`, terminal and outer-exit measures vanish. Therefore `beta=q mu` there, and the Radon--Nikodym weights equal

$$

 a=(1+q)^{-1},\qquad b=q(1+q)^{-1}

$$

at almost every operational occupied time before the first interior exit. Consequently, the reset intensity per unit physical time is exactly `q` there.

The survival likelihood

$$

 M_t=e^{q(t\wedge\tau_0)}
 1_{\{\text{no interior discount killing before }t\wedge\tau_0\}}

$$

is the correct bounded martingale on the finite horizon. A terminal reset at physical time `T` is kept separate from interior discount killing. As usual one can define `tau_0` on the frozen stopped path when discount killing occurs first; the indicator is already zero afterwards.

Changing measure by `M_T` removes the interior killing. It preserves the initial law because `E[M_T | F_0]=1`. The original kinetic martingales have no jump at the artificial discount-killing time after the reset jump has been removed. Their quadratic covariation with the killing martingale is therefore zero. The likelihood is continuous at an ordinary first-exit jump. Thus the original kinetic characteristics are unchanged under the measure change up to `T wedge tau_0`.

For nonnegative `f`, conditional expectation of `M_T` at physical time `t` gives

$$

 E_Q\int_0^{T\wedge\tau_0}e^{-qt}f(t,Z_t)dt
 =E_{P^\circ}\int_0^{T\wedge\tau_0\wedge\kappa}f(t,Z_t)dt
 \le\mu(f).

$$

This verifies both the exact discount and the claimed domination. It is not merely a comparison of total masses.

The lower mass bound uses only a genuine pre-exit velocity margin and the stable upper bound. Splitting jumps at a fixed fraction of that margin gives the stated maximal estimate, including for `sigma<=1` because evenness cancels finite-annulus drift and only the small-jump second moment is used. A sufficiently short deterministic interval keeps the spatial displacement inside the initial interior margin with positive probability. This proves strictly positive discounted occupation without a uniqueness theorem.

The two reconstructed laws have the same Borel state-only kernel and preserve the two canonical initial laws. They need not belong to one common Markov selection. Their projected interior occupations inherit the exact disjoint carriers by domination.

## 7. Final scope

This construction removes a real stochastic-representation gap: the singularly separated forward measures can be used to produce actual stopped kinetic martingale laws, and, on an interior domain, ordinary first-exit laws with the original discount and common state-only kernel.

It does not prove that those two laws overlap, nor that the common martingale problem is unique. A statement requiring a common strong Markov family would still need an additional argument. The decisive no-segregation theorem remains a separate unresolved mathematical assertion.
