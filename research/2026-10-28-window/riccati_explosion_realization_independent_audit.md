# Independent reconstruction of Riccati explosion, continuous upcrossing, and realization

CANDIDATE_VERSION:

- `counterexample_probe_riccati_explosion.md`, Git blob
  `7ef2776cd4e2437d52560c06c643f52a8a181a76`.
- `counterexample_probe_riccati_realization.md`, Git blob
  `2b872c634c275f4dcac7fed354e5b74b925911ab`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: `/root/reset_trace`, a separately running
agent, read both complete written candidates and reconstructed their proofs,
with particular attention to REX8 and RRM5--6. The review was requested by
the parent agent. This is independent written scrutiny, not a formal proof
certificate or external peer review.

SCOPE_CHECKED_AND_NOT_CHECKED: the actual-law explosion theorem for the
stated predictable even stable characteristics; the subunit-order continuous
upcrossing estimate; the bounded-classical Pucci-profile realization by one
global operational-time law; and their bounded $C^2(\mathbb R)$ profile
Liouville corollary. This audit does not verify a general kinetic Hölder
theorem, a common Markov selection, uniqueness for arbitrary Borel kernels,
or profile regularity beyond the explicitly assumed bounded $C^2$ class.

VERDICT: NO_GAP_FOUND in the displayed scope.

## 1. Uniform explosion does not require a Markov selection

The noise maximal estimate follows from a split at a fixed jump size,
conditional compensation, and the stopped square-martingale inequality.
Evenness removes the truncation drift on every finite annulus; no first
moment of the large jumps is needed. The same proof works after removing
the chosen finite even channel.

On the first bounded-noise event, $Y=Z-M$ is nondecreasing. While
$Y\le-2A$, $Y'\ge aY^2/4$, and integration of $(-1/Y)'$ gives the stated
uniform lower bound at time one. The fixed positive marked jump then
raises every surviving start into $Z\ge B/2$. The first-mark compensation
formula under the bounded no-mark likelihood is correct: it uses the
restricted likelihood $e^{qt}1_{\{T>t\}}$, rather than independence of the
future residual motion from the mark clock. On the last bounded-noise
segment the same Riccati comparison now forces positive explosion in
time at most $8/(aB)$.

The product of the three probabilities is the displayed
$(343/1024)(1-e^{-q})$; the smaller chosen $p$ is valid. These estimates are
conditional on the full current history and hence can be repeated in
deterministic blocks without a strong Markov assertion. Since the additive
noise is bounded on compact time intervals and $Z-M$ is nondecreasing,
every finite maximal lifetime is an explosion to $+\infty$.

## 2. The singular barrier has the claimed sign and scale

For $0<\sigma<1$, write $\theta=1-\sigma$ and
$V_R(z)=\min((R-z)_+^\theta,R^\theta)$. In the live interval
$R/4<z<R$, put $y=R-z$. Then $V_R'=-\theta y^{-\sigma}$.
Because $V_R$ is decreasing, only negative jumps contribute positively to
its generator. Concavity bounds their increment by
$\theta y^{-\sigma}u$ for $u\le R$, and the global cap bounds it by
$R^\theta$ for $u>R$. Thus

$$
L_kV_R(z)\le\Lambda(1+1/\sigma)R^{1-\sigma}y^{-\sigma},
\qquad az^2V_R'(z)\le-(a\theta/16)R^2y^{-\sigma}.
$$

The latter dominates for a structural sufficiently large $R$. From a
start in $[R/2,R)$, nonnegativity of the stopped barrier and its initial
bound $V_R\le R^\theta$ give

$$ E\int_0^{\tau_{(R/4,R)}}(R-Z_t)^{-\sigma}dt
        \le C R^{\theta-2}=C R^{-1-\sigma}. $$

The raw small-jump integral is legitimate here precisely because
$\sigma<1$: the small-jump first variation is finite. For each truncated
live interval $(R/4,R-\varepsilon)$, the barrier is $C^2$ in a neighborhood
of all live points. Its exterior corners can be approximated uniformly;
the affected receiving tails are separated from the live compact and
have finite jump intensity. Stopped Dynkin formulas therefore apply
without differentiability at the upper boundary.

## 3. Boundary passage and upper-jump counting

The exit times from $(R/4,R-\varepsilon)$ increase as $\varepsilon\downarrow0$.
The only possible discrepancy from exit of $(R/4,R)$ would be an approach
to $R$ from below followed, at the announced limiting time, by an inward
jump. On that event the approximating stopping times strictly announce
the limit. A jump compensator with density in physical time has no jumps
at such predictable times. This justifies the candidate's passage to
the full interval, including its explicit boundary qualification.

Before exit the intensity of a jump landing at or above $R$ is at most
$(\Lambda/\sigma)(R-Z_{t-})^{-\sigma}$. The stopped compensator identity,
including a possible exit jump, then gives $CR^{-1-\sigma}$ for an upper
exit by a jump. Values at $t$ and $t-$ are interchangeable in the $dt$
occupation integral. Landing exactly at $R$ by a jump has probability
zero because the mark compensator has a Lebesgue density.

For a start below $R/2$, an entrance overshoot directly to $[R,\infty)$
requires a jump of size at least $R/2$. Its expected count up to the
uniformly integrable lifetime is $O(R^{-\sigma})$.
After entrance into $[R/2,R)$, a lower exit through $R/4$ forces an additive
noise displacement at most $-R/4$, because the Riccati drift is nonnegative.
The stopped noise bound with the remaining conditional lifetime controls
that event by $O(R^{-\sigma})$. This use of the random horizon is valid:
both the large-jump count and small-jump quadratic variation are bounded
by their deterministic rates times its conditional expected duration.

On the complement of these two events and the first upper-jump exit,
the first passage of $R$ is continuous. Thus the claimed
$P_z(Z_{\tau_R}\ne R)\le CR^{-\sigma}$ follows, uniformly for $z<R/2$.
No assertion that all sample paths visit every high level is needed.

## 4. Optional stopping supplies a common deterministic comparison value

For the stated actual harmonic realization, $F(Z)$ is a bounded local
martingale before explosion. Its first passage time of $R$ is finite and
strictly before explosion, and localization plus boundedness gives
$F(z)=E_zF(Z_{\tau_R})$. On the continuous-upcrossing event the terminal
value is exactly $F(R)$; on its complement it differs by at most
$2\|F\|_\infty$. Therefore

$$ |F(z)-F(R)|\le2C\|F\|_\infty R^{-\sigma}. $$

For any two fixed starting points the same deterministic $F(R)$ applies,
even though their selected predictable controls may differ. Letting $R$
increase proves constancy without assuming an outflow trace. This step is
stronger than explosion alone and does not use the invalid inference
explicitly rejected in REX7. For $\sigma\ge1$, this barrier argument is not
available, and the candidate correctly retains the outflow limitation.

## 5. The classical profile is realized by one global law

The extreme multipliers in RRM2 attain the centered Pucci extrema.
Their convex interpolation is Borel, even, within the exact ellipticity
interval, and attains $-az^2F'(z)$ pointwise. For bounded $C^2F$, the map
$z\mapsto\delta_wF(z)$ is continuous in $L^1(\nu)$ on compacts: local Taylor
bounds pay small marks, and boundedness pays the tails. Hence mollifying
the multiplier only in its base state gives the locally uniform residual
claimed in RRM3, without discarding receiving tails.

The finite-jump operational approximations have bounded drift
$c(z)b_n(z)$, exact even controls before their small-mark truncation, and a
uniform stable upper bound. Poisson proposals give literal conservative
paths. Compact containment and Aldous estimates follow from the same
noise split and bounded drift. Retaining the compact weak-star control
measure is essential; its barycenter retains exact bounds in the limit.

For compact smooth tests, the controlled generator is jointly continuous
in state and weak-star control and globally bounded. Path convergence at
almost every operational time, the atomless time marginal of every control
measure, and bounded past tests therefore pass the **martingale identities**,
not merely marginal forward equations. The same passage applies to the
compactly supported continuous nonnegative constraint
$\rho_Rc|bF'+L_kF|$. Its approximating integrals tend to zero, so its limiting
integral vanishes. Countably many live compacts and $c>0$ give the exact
harmonic constraint for the predictable barycenter.

Unbounded derivatives of $F$ outside a live compact cause no gap: multiply
by receiving cutoffs, pass their stable tails using boundedness of $F$,
and then localize the Itô identity. No global derivative bound is imported.

## 6. The operational clock controls the physical lifetime

On every finite operational interval, the conservative càdlàg path is
bounded, so $c(Y)=(1+Y^2)^{-1}$ is bounded away from zero. Thus
$T(u)=\int_0^uc(Y_s)ds$ is strictly increasing and has an adapted continuous
inverse before $\zeta=T(\infty)$. The change of variables cancels the
factor $c$ in both drift and jump density, restoring the exact physical
stable constants and preserving the harmonic local martingale.

At a finite physical lifetime, the deterministic upper characteristic bound
makes the compensated small-jump noise converge and gives finitely many
large jumps. This follows by stopping below the announced lifetime and
using its bounded quadratic-variation/count expectations on each finite
physical horizon. Consequently the additive noise has a finite limit.
If the physical state also stayed bounded, the inverse clock
$\int_0^t(1+Z_s^2)ds$ would remain finite, contradicting its divergence as
$t\uparrow\zeta$. Monotonicity of $Z-M$ then forces $Z\to+\infty$.
Extending the noise after this announced lifetime permits application of
REX without changing any pre-explosion event. All compact stopping arguments
refer to this same law; no inconsistent gluing or Borel uniqueness is used.

## Audited conclusion

For $0<\sigma<1$, every bounded $C^2(\mathbb R)$ solution of the exact
Riccati Pucci sandwich in RRM1 is constant, with no monotonicity or endpoint
trace assumption. For $0<\sigma<2$, the same conclusion follows with the
single stated $+\infty$ trace. These exclude the specified one-dimensional
degree-zero stationary-profile constructions. They do not resolve arbitrary
space/time-dependent kinetic solutions in the repository's target.
