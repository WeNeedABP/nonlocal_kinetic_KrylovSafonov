# Independent audit of the temporal focusing profile theorem

## Candidate and provenance

**CANDIDATE_VERSION:** `temporal_profile_probe.md`, Git blob
`b3f822bbc2b38a37beda157ed6cca444e0ae7c24`.

The reviewer initially read the complete frozen blob
`6ecada880155b26cba3dc1da3f7cb4df1ee6075c`, then received and read the complete
revision above. The only change is the added TP4 paragraph explaining extension
of the essential-source sandwich to every point by continuity. Removing exactly
that addition from the revised bytes reproduces the initial blob hash; this
was checked by computing the Git blob hashes. This verdict concerns the revised
version, including that clarification.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Separate spawned LLM reviewer, not the
proof author. The reviewer read `SUMMARY.md` first, then the entire checkpoint
including the exact full target, and the complete research procedure. The
reviewer then inspected the entire candidate and the exact extremal definitions
in ER1 of `extremal_reduction.md` (blob
`7e2fd2691c69902a83d580e20c1d26a18b3b8de1`). No previous independent verdict on
this candidate was supplied. The candidate itself contains an author-status
header; it was not used as evidence. The wider summary contains status labels
for other project results, but none of those results is needed in this proof.
No formal verification or expert certification is claimed. The reviewer did
not edit the candidate, checkpoint, or summary.

**SCOPE_CHECKED_AND_NOT_CHECKED:** Complete TP1–TP4, for every finite
`d >= 1`, `0 < sigma < 2`, and `0 < lambda <= Lambda`. The profile is bounded
and continuous on the full phase space, locally `C^1` in space and `C^2` in
velocity with the stated compact-continuous derivatives. In the periodic case
it is also `C^1` in logarithmic phase and periodic with a fixed positive period.
The proof actually needs only the upper extremal inequality. No radial,
angular, or base-variable regularity of the extremizing kernel is imposed.
The bounded-source extension is included when the exact ansatz holds through
arbitrarily late focusing scales, including all exterior velocity values used
by the equation.

This audit does **not** establish the main interior Holder target, a uniform
oscillation contraction, rough infinite-rate process existence, support on
arbitrary measurable sets, nonperiodic focusing exclusion, or an extension
outside the candidate's explicit classical profile domain.

**VERDICT: NO_GAP_FOUND.**

**ISSUES:** No material mathematical gap located in the revised frozen proof.
The normalization of the extremal operators is inherited from ER1; it is
consistent with every generator and truncation calculation below.

## TP1–TP2: scaling, confinement, and the maximum fiber

Writing `a = 1 + 1/sigma` and `b = 1/sigma`, differentiation of the exact
ansatz gives a common factor `(-t)^(-1)` in the transport and velocity extremal
terms. In the periodic ansatz, `dq/dt = (-t)^(-1)` adds the positive term
`partial_q U`. These signs agree with TP1 and TP4.

For `Y = X + V`, the drift satisfies `BY = aY`, because `a = b + 1`.
With `q = 1 + |Y|^2 + |V|^2` and `Phi = q^(p/2)`, direct differentiation gives

\[
B\Phi\ge bp\,q^{p/2-1}(q-1)
=bp\Phi-bp\,q^{p/2-1}\ge bp\Phi-bp.
\]

The map `z -> sqrt(1 + |z|^2)` is globally Lipschitz. Raising it to a power
`0 < p < 1` gives the asserted global `p`-Holder bound. Its powered Hessian
is bounded as well. A velocity increment acts by `(Y,V) -> (Y+w,V+w)`;
therefore its absolute second difference is bounded uniformly by
`C min(|w|^2, |w|^p)`. Radial integration yields the finite integrals
`integral_0^1 r^(1-sigma) dr` and `integral_1^infinity r^(p-sigma-1) dr`.
This proves the absolute extremal bound for the unbounded barrier. It does
not require any unavailable global derivatives of `U`.

At the global maximum of `U - eta Phi`, first derivatives agree and
`delta_w^2 U <= eta delta_w^2 Phi` for every `w`. The scalar integrand
`r -> Lambda r_+ - lambda r_-` is increasing and positively homogeneous.
Thus the comparison with `M+ Phi` is valid even where its second difference
is negative. Division by `eta > 0` gives a fixed compact set containing all
maximizers. Compactness and continuity then give actual global attainment as
`eta` decreases to zero.

At a global maximum, every velocity second difference is nonpositive.
If a velocity on that fiber had a smaller value, continuity would produce
an open set of nonzero increments with strictly negative second difference.
The positive lower coefficient `lambda` would make `M+ U < 0`, whereas the
transport derivative is zero. This checks TP2.3. The subsequent proof does
not need to assume any larger maximum set than the single attained maximum.

## TP3: finite-cutoff generator and stopped identity

The selector `a_*` is Borel and even in `w`: the second difference is a
continuous function of the state and increment. For fixed `delta > 0`, the
total proposal intensity is finite. Recursion over the finitely many proposals
on a bounded time interval, with explicit linear flow between them, constructs
the process without a well-posedness theorem for measurable drift or a rough
infinite-rate kernel. A proposed increment has bounded acceptance probability
and is accepted by a Borel rule evaluated at the left-limit state.

By increment evenness, the full operator and the omitted small-jump part use
the normalization

\[
L_*U=\tfrac12\int\delta_w^2U\,a_*\,|w|^{-d-\sigma}\,dw,
\qquad
L_*U-L_\delta U
=\tfrac12\int_{|w|\le\delta}\delta_w^2U\,a_*\,|w|^{-d-\sigma}\,dw.
\]

For a pre-exit state in `B_R` and `delta < 1`, the last integral has absolute
value at most `C_R delta^(2-sigma)`, using a velocity Hessian bound on a
slightly larger compact set. Hence `A_delta U >= -C_R delta^(2-sigma)`.

The finite-jump chain rule up to `T wedge tau_R` gives

\[
\mathbb E U(Z_{T\wedge\tau_R})-U(z_0)
=\mathbb E\int_0^{T\wedge\tau_R}\mathcal A_\delta U(Z_s)\,ds.
\]

This identity is integrable for each fixed cutoff: the drift derivative is
bounded before exit, and the jump differences of `U` are bounded with finite
proposal intensity. Exit overshoots cause no problem because `U` is globally
defined and bounded. No derivative bound is needed at the possibly remote
post-exit location. Since `U(z_0) = M`, TP3.2 follows with the stated sign.

## Most fragile step reconstructed: conditional small-jump support

For the linear drift matrix

\[
D=\begin{pmatrix}aI&I\\0&bI\end{pmatrix},
\qquad B(z)=Dz,
\]

a velocity jump at remaining time `r` has terminal contribution
`(g(r)w,h(r)w)` with
`g(r)=e^(-ar)-e^(-br)` and `h(r)=e^(-br)`. The two-jump block determinant is
the nonzero scalar
`h(r_1)h(r_2)(e^(-r_1)-e^(-r_2))` times the identity in each spatial
coordinate. Thus two jumps reach any terminal phase-space target. The sets of
targets for which either jump is zero are two proper affine subspaces; an open
target ball contains a point outside their union. The jump times and nonzero
marks can consequently be thickened to disjoint time intervals and bounded
mark neighborhoods away from zero while retaining a strict endpoint margin.
All such skeletons lie in a common compact ball.

Fix a small positive threshold `r`, below the distance of those mark
neighborhoods from zero. Let `N_small` and `N_big` be the restrictions of the
proposal measure to `delta < |w| <= r` and `|w| > r`. These are independent
Poisson measures. Conditional on the entire configuration of `N_big`, its
times, marks, and uniform coordinates become fixed data. The state still
depends only on the small proposals up to its current time and the prescribed
large proposals up to that time. The small acceptance integrand is therefore
predictable for the small-driver filtration. Fixing future large proposals
does not reveal future small proposals.

For almost every conditioned large configuration, write

\[
M_t=\int_{(0,t]\times\{\delta<|w|\le r\}\times(0,\Lambda)}
w\,\mathbf1_{\{u\le a_*(Z_{s-},w)\}}\,N_{\rm small}(ds,dw,du).
\]

Its compensator is identically zero, since for every state

\[
\int_{\delta<|w|\le r}w\,a_*(Z_{s-},w)|w|^{-d-\sigma}\,dw=0.
\]

This is an absolutely integrable integral for fixed positive `delta`, so
the cancellation does not require an unproved principal-value operation.
Consequently `M` equals its compensated Poisson integral and is a conditional
square-integrable martingale. Conditional isometry and the vector Doob
inequality give, with `omega_(d-1)` denoting the unit-sphere area,

\[
\mathbb E\left[\sup_{t\le T}|M_t|^2\mid N_{\rm big}\right]
\le \frac{4\Lambda T\omega_{d-1}}{2-\sigma}
\bigl(r^{2-\sigma}-\delta^{2-\sigma}\bigr).
\]

In particular the bound is uniform in the state-dependent acceptance rule,
the conditioned large configuration, and the microscopic cutoff.

On `E_big`, the two prescribed large jumps have `u < lambda/2`, so they
are accepted independently of the small-noise trajectory. There are no other
large proposals. If `S` is the skeleton using these actual two times and marks,
then `Z-S` satisfies

\[
d(Z-S)=-D(Z-S)\,dt+(0,dM_t).
\]

Integration by parts in its exponential convolution gives
`sup_(t<=T) |Z_t-S_t| <= C(D,T) sup_(t<=T) |M_t|`.
Choose `r` sufficiently small that the conditional probability of exceeding
the fixed path tolerance `eta` is at most one half.

For disjoint time/mark boxes of positive intensities `m_1,m_2` with uniform
coordinates in `(0,lambda/2)`, the large-proposal event has probability

\[
p_{\rm big}=e^{-T\mu_r}m_1m_2>0,
\qquad \mu_r=\Lambda\omega_{d-1}r^{-\sigma}/\sigma.
\]

It may be extremely small, but once `r` is fixed it is independent of
`delta < r`. Integrating the conditional success probability over this event
gives `p_0 = p_big/2`. This is precisely why an unconditional subtraction
argument is unnecessary and would not suffice in its place.

The choices occur in the valid order: target and skeleton neighborhoods,
path tolerance and localization radius, threshold `r`, and finally
`delta -> 0`. Hence

\[
0<\gamma p_0\le
\mathbb E[M-U(Z_{T\wedge\tau_R})]
\le C_RT\delta^{2-\sigma}\longrightarrow0,
\]

a contradiction. This completes the maximum propagation argument.

## TP4 and essential bounded-source passage

The phase circle is compact and the same barrier is independent of phase.
At a maximum of `U - eta Phi`, its phase derivative vanishes, so the
confinement argument is unchanged. The enlarged process has deterministic
phase `q_0-t mod P` and the generator claimed in TP4. Its velocity Hessian
bound is uniform in phase on compact phase-space sets. Its accepted small
jumps remain even, so the reconstructed conditional estimate applies without
change. For any lower-value product neighborhood, one can select a positive
time reaching its phase interval and then use the two-jump control in the
remaining coordinates. No probability of landing in a phase interval is
needed because the phase is deterministic.

For completeness, both extremal expressions are continuous in their base
variables. On a compact set of base points, small increments have a uniform
`C |w|^2` bound; bounded annuli admit dominated convergence from continuity of
`U`; and the remaining tail is bounded uniformly by
`C ||U||_infinity R^(-sigma)`. The compact-continuous profile derivatives make
the transport expression continuous as well. Thus an almost-everywhere
extremal sandwich arising from an essential source bound extends throughout
the open physical or rescaled domain before a fixed-point focusing limit is
taken. This avoids selecting an exceptional time slice or profile point.

Multiplication of the physical inequality by `(-t)` gives error at most
`H(-t)`. For a fixed stationary profile point, let `t -> 0-`. For a fixed
periodic phase, take its representatives `q+nP -> infinity`; periodicity
preserves all profile values and derivatives while `(-t)=e^(-q-nP)` tends to
zero. Every fixed finite `(X,V)` eventually lies at an interior physical base
point. The homogeneous upper inequality, and hence constancy, follows.

## Source and hypothesis checks

The load-bearing definitions were checked directly against ER1. All other
ingredients used here are explicit differentiation, elementary finite-rate
Poisson construction and compensation, the square-integrable martingale
maximal inequality, linear ordinary differential equations, compactness, and
dominated convergence. No external kinetic regularity or support theorem is
invoked, and no earlier project audit is a proof dependency.

Strict positive lower ellipticity, global boundedness and continuity of the
profile, whole-space velocity availability, compact classical derivative
control, and periodicity in TP4 are all used at their stated locations. The
support probability and continuity gap may depend on the profile. Therefore
the conclusion remains the stated qualitative exclusion of these exact
focusing mechanisms; the unrestricted quantitative Holder problem is open.
