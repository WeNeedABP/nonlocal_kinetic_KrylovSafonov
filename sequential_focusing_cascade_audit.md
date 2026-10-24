# Independent audit of the sequential focusing cascade

## CANDIDATE_VERSION

Complete SFC1–SFC5 in `sequential_focusing_cascade.md`, frozen Git blob
`cba41bb72c4f2bfd346ec8b9dc3972ec08f6b58f`. The workspace hash was verified
before and during review. No mathematical source was edited.

## REVIEW_MODE_AND_ACTUAL_PROVENANCE

The principal reviewer is the separate `/root/profile_reviewer` worker,
not the author of this candidate. It read the complete frozen file and
reconstructed SFC1–SFC5, including the load-bearing scalar/focusing
coupling, OU support and Lyapunov interfaces. It had previously audited
the scalar and focusing coupling dependencies and several related
restricted results. Prior project labels and author/root messages were
visible; a fresh-context or blinded review is not claimed.

Two additional reviews were coordinated without creating duplicate
reports. The child `/root/profile_reviewer/potential_static_check`
independently reconstructed SFC1–SFC4 and reported NO_GAP_FOUND; SFC5
was outside its assigned scope. The separate sibling
`/root/theorem_interface` read the complete candidate and complete FC
dependency, independently reconstructed SFC4–SFC5 and reported
NO_GAP_FOUND in that extension. That worker disclosed prior mechanism
and repository context. These are additional written LLM checks, not
formal verification or external expert certification.

## SCOPE_CHECKED_AND_NOT_CHECKED

SFC1–SFC3 concern the explicitly prescribed sequence of forward kinetic
closed-focus pieces, in every dimension and at every fixed ellipticity
contrast. Their lengths are T_j=T_0 theta^j for fixed 0<theta<1. A single
physical cutoff delta>0 is enforced by the stated phase cutoff
`b_j=lambda` for `|z|<=delta T_j`. The conclusion is a cutoff-uniform
terminal total-variation modulus at the finite accumulation time,
from arbitrary deterministic phase-space starts.

SFC4 transfers that statement to the specified stable OU profile drift
when the whole cascade duration is at most one. SFC5 gives the stated
linear compact-set oscillation bound for bounded globally classical
one-periodic profiles with essential generator defect at most e, for an
actual periodic realizing kernel containing that OU cascade in every
phase interval [1/2,3/4), with the same physical cutoff throughout.

Constants are allowed to depend on the fixed schedule ratio theta, as
the explicit normalization already shows. They are uniform in delta,
the number and scales of microscopic shells, and the allowed choices of
the closed-focus coefficients. SFC3 uses the displayed normalization by
T_0; SFC5 also allows its displayed compact-set dependence.

No local Holder theorem with an arbitrary bounded source follows from
SFC3 alone. No result for arbitrary switching schedules, coefficients
reading an additional independent focal coordinate, unrestricted
extremal-profile inequalities, or the full kinetic target is certified.

## VERDICT

**NO_GAP_FOUND** in the complete frozen SFC1–SFC5, with the restrictions
above.

## ISSUES

No material mathematical gap located. The fixed-theta dependence is
essential and should not be read as a bound uniform as theta approaches
one or zero; theta was fixed in the statement, and its factor appears
explicitly in SFC2.2. This is a scope clarification, not a missing step.

The actual-process construction uses Borel coefficient realizations.
If “measurable” is taken with completed Lebesgue sigma fields, one can
first take Borel representatives, symmetrize, clip and impose the stated
cutoff on each countable piece. Away from the countably many focus/end
times the phase/increment changes preserve joint null sets. The same
last-proposed-jump absolute-continuity argument used in SFC5 then shows
these repairs are invisible to occupation and preserve the essential
defect. No extra coefficient regularity is needed.

## MOST_FRAGILE_STEP_RECONSTRUCTED

### 1. The one physical cutoff survives the infinite schedule

On the j-th forward piece the phase increment is `(T_j-t)w`, with
absolute size at most T_j|w|. Therefore SFC1.2 makes the physical
coefficient exactly lambda whenever |w|<=delta. The residual on every
piece is nonnegative and bounded by
`(Lambda-lambda)1_(|w|>delta)nu(dw)`. Its one proposal rate is finite on
the entire finite interval [0,T_*], not merely finite separately on
each piece. Countably many deterministic coefficient switches do not
increase that proposal rate.

Consequently each marginal is one globally constructed additive stable
kinetic process with accepted finite residual proposals. It has a
cadlag velocity and continuous position through T_*. Both noises have
no jump at that deterministic time. This supplies the actual endpoint
law needed later, rather than assuming a rough-kernel limit.

For each fixed piece the phase cutoff is the positive number delta T_j,
so the finite-remainder hypothesis of FC1 is also satisfied. The
decreasing phase cutoffs cause no loss of uniformity because the FC
estimate is cutoff independent, while the global physical cutoff stays
fixed.

### 2. Normalization and the conditional success recursion are exact

For `r<=T^(1/sigma)`, set A=T/r^sigma>=1 in FC3.5. Since
`A^(-2beta)<=A^(-beta)`, that estimate gives

    E r_next^beta <= C T^(-beta) r^((1+sigma)beta).

It already includes failure of the early scalar meeting. With
`u_j=r_j/T_j^(1/sigma)` and `T_(j+1)=theta T_j`, division by
`T_(j+1)^(beta/sigma)` cancels all T_j powers and gives exactly

    E[u_(j+1)^beta | F_(t_j)]
        <= C theta^(-beta/sigma) u_j^((1+sigma)beta).

On histories outside u_j<=1 an arbitrary valid continuation suffices.
All coupling choices depend on the past and current pair, and each
conditional marginal is its original transition law.

Take `kappa=1+sigma/2` and `epsilon_j=u_0^(kappa^j)`. On G_j,
conditional Markov inequality at threshold epsilon_j^kappa gives

    P(G_j minus G_(j+1))
        <= C theta^(-beta/sigma)
               epsilon_j^((1+sigma-kappa)beta).

Thus the exponent is exactly delta_*=sigma beta/2. The inequality
`kappa^j>=1+j(kappa-1)` bounds the sum by the stated geometric series.
For a sufficiently small threshold depending on the fixed structural
parameters and theta, its denominator is bounded away from zero and
the total failure probability is at most C u_0^delta_*. Independence
between successive successful blocks is neither true nor used.

### 3. Infinite concatenation gives an actual equal endpoint

The explicit FC coupling is Borel in its starting pair, time and
coefficient. Its successive conditional path kernels therefore define
consistent pair laws on all finite lists of intervals, and hence a pair
on [0,T_*). Each marginal on every finite prefix is the restriction of
the single global process from SFC1. These restrictions identify the
entire marginal law on [0,T_*), not merely its one-time marginals.

Existence of the left limit at T_* is a measurable path property with
probability one under that global marginal law. Intersecting the two
probability-one events supplies both limits on the joint space. The
absence of a deterministic-time jump identifies each limit with its
actual transition law at T_*.

On the event that all G_j hold,
`r_j<=T_j^(1/sigma)u_0^(kappa^j)` tends to zero. Since both marginal
limits exist, their velocity and position limits are exactly equal.
This is stronger than convergence in a weak distance without a common
endpoint. After equality, common continuation is admissible.

With the convention `TV=sup_A|mu(A)-nu(A)|`, the coupling inequality has
no extra factor two: it bounds TV by the probability of unequal
endpoints. The small-distance estimate follows from the success
probability. For larger normalized distances use TV<=1 and enlarge C;
for zero distance use synchronous paths from the outset.

### 4. The OU transfer retains the hidden velocity and failure cost

Put a=(1+sigma)/sigma, b=1/sigma, so a-b=1. For the coefficients in
SFC4, `A'=aA` and `C'=A+bC`. In the product
`Y=A X+C V` with drift `dX=-(aX+V)dt`, `dV=-bVdt+dJ`, all deterministic
terms cancel and `dY=C dJ`. At the focus A=1,C=0, so Y_T=X_T.

For q=T-t in [0,1],

    C = -exp(-b q)(1-exp(-q)),

which is negative and has magnitude between c_sigma q and q. Also
exp(-a)<=A<=1. Hence the first-half scalar clock has the same T powers
as FC1, and the phase cutoff delta T still implies the one physical
cutoff delta throughout every OU piece.

For the scalar difference D, set f(t)=exp(bt)/C(t). Direct
differentiation gives `f'=-exp(bt)A/C^2`. Integration by parts yields

    exp(bt)Delta V_t
      = Delta v_0 + f(t)D_t - D_0/C(0)
          + integral_0^t exp(bs)A(s)D_s/C(s)^2 ds.

At meeting D_tau=0, and
`D_0=A(0)Delta x_0+C(0)Delta v_0` cancels the initial velocity term.
Afterwards the physical noise increments can be synchronous because
the closed Y values, hence entire kernels, agree. This gives exactly
SFC4.4, including its positive integral sign, and Delta X_T=0.

On the first half the integral is bounded by
`C T^(-2) tau sup|D|`, and the deterministic term by
`C|Delta x_0|/T`. The same strict moment orders used in FC2 are
available, so its Holder estimate transfers.

The failure-event bound does not assume independence on failure. For
T<=1, integration by parts bounds the centered velocity OU convolution
by `C_sigma sup|J|` and the centered position convolution by
`C_sigma T sup|J|`. Stable upper-bound maximal moments of orders below
sigma therefore give scales T^(1/sigma) and T^(1+1/sigma).
Deterministic pair differences satisfy the same bounds as in FC3.
Holder's inequality with the meeting-failure probability gives the
same unconditional one-block estimate. SFC2–SFC3 consequently apply
to the OU cascade when its total duration is at most one.

### 5. The periodic defect can legitimately be integrated

Choose once `0<p<q<min(1,sigma)` and
`Phi=(1+|X+V|^2+|V|^2)^(p/2)`. In these coordinates B is diagonal,
so `B Phi>=bp Phi-bp`. Centered jump differences are bounded by
`C min(|w|^2,|w|^p)`, yielding a uniform bound for the collision
operator of Phi. Therefore `A_theta Phi<=C_0-c_0 Phi`, and the same
estimate with q supplies the higher moment needed for localization.

Both `+U-ePhi` and `-U-ePhi` attain global maxima on the phase circle
times full phase space. The essential defect implies the two extremal
inequalities. Their expressions are continuous: use local Hessian
bounds at small increments, continuity on annuli, and the bounded tail
of U. They therefore extend to every point. At a contact point the
phase derivative vanishes, the transport gradient is e times that of
Phi, and the appropriate upper extremal of U is at most e times that
of Phi. Hence `-e<=e(C_0-c_0 Phi)` and both contact states lie in one
fixed compact set, independent of U, e and its derivative bounds.

The actual finite residual proposal process avoids spacetime null sets
in occupation. Conditional on its complete proposal configuration,
the last proposed time strictly precedes a positive observation time.
The remaining additive OU endpoint noise is independent of the past.
Its characteristic exponent is a positive multiple of
`integral |g(r)xi+exp(-br)eta|^sigma dr`. The two scalar functions are
linearly independent on every positive interval. Thus this continuous
homogeneous function is strictly positive on the frequency unit sphere
and its characteristic function is integrable. Convolution and
conditioning give full endpoint AC, then Tonelli gives occupation AC.
Using the last accepted time instead would not justify independence;
the candidate correctly uses the last proposed time.

It follows that the actual Dynkin integral sees the essential defect
bound. For either globally maximized W, the expected loss over a
duration at most two is at most Ce: indeed
`-G W <= e+e A_theta Phi <= (1+C_0)e` along the actual occupation.
Stopping first in compact sets justifies the formula for local
classical derivatives. The q-moment gives uniform integrability of the
p-growth penalty at overshoots, while U is bounded, allowing removal
of those stops. Every terminal W loss from its maximizing contact is
also nonnegative pathwise.

### 6. Equal terminal phases and states turn two losses into oscillation

The two maximizing contact phases may differ. Run each marginal to the
next phase 1/4, a duration at most one. Periodicity ensures their future
coefficient fields agree after this alignment, even if they have used
different elapsed durations. The Lyapunov estimate bounds each
expected Phi there. A sufficiently large fixed compact K_1 makes the
probability that both endpoints are in K_1 at least one half, by a union
bound on the two tails.

The OU two-jump control matrix over the following duration 1/4 is
invertible. For compact starts, targets in one fixed small open ball
can be reached with bounded marks and positive margins. Large proposals
with marks below lambda/2 guarantee the intended jumps; conditioning
on the full large configuration and controlling the even small noise
gives a fixed p_s>0, independent of delta. This concerns an open ball,
not an arbitrary measurable receiving set. Independent steering of the
two marginals gives probability at least p_s^2, conditional on K_1.

Choose the ball small enough that every pair of its points has
normalized kinetic distance below SFC3's small threshold for
`T_0=(1-theta)/4`. The scheduled OU cascade then coalesces their full
states at phase 3/4 with probability at least one half. The resulting
joint event has probability at least p_s^2/4. Each full path still has
its genuine marginal law, and each duration is less than two; no
joint-filtration Dynkin formula for the asynchronously started pair
is needed.

At the common phase and state, the terminal U values cancel. The sum
of the two nonnegative global-max losses is exactly

    d_0-ePhi(z_+)-ePhi(z_-)+2ePhi(Z_terminal)
        >= d_0-Ce.

If the right side is negative, compact-contact comparison already
gives the desired bound. Otherwise its fixed positive event
probability and the two expected-loss estimates yield d_0<=Ce.
Finally `d_0>=osc_([0,1]xK)U-2e sup_K Phi` proves SFC5.2. No
derivative bound on U or preserved terminal label is assumed.

## SOURCE_AND_HYPOTHESIS_CHECKS

The following workspace hashes were verified. Only the named scopes
are used.

| Source | Blob | Load-bearing scope |
| --- | --- | --- |
| `scalar_coupling_probe.md` | `45292c4a2feb92d0188446803beb88193493c48b` | SCP1–SCP6 actual finite-residual coupling and moment estimates |
| `focusing_coupling_probe.md` | `d23a8fa861a6001693c303b3f300c2a46d23c454` | Complete FC1–FC5, especially unconditional FC3.5 and all-dimensional extension |
| `temporal_profile_probe.md` | `b3f822bbc2b38a37beda157ed6cca444e0ae7c24` | TP2 coercive barrier and TP3 two-jump OU control/support construction |
| `evolving_profile_probe.md` | `b17369df0bf529857f873a6aa6822b0b2318f08a` | EP1 explicit OU control matrix and conditional small-noise estimate |
| `stationary_crossing_gap.md` | `fc8c32f0e09710a61a838c2486fe350408dd276f` | SCG2 Lyapunov/higher-moment bounds and SCG5 compact-contact loss method; no one-dimensional crossing input is used |

The complete new argument has no circular use of the target estimate.
It iterates FC only where the actual coefficient is explicitly refocused
at the next prescribed endpoint. The single physical cutoff makes the
accumulation-time endpoint an actual marginal fact. SFC5 uses that
terminal coalescence only after fixed-probability open-ball steering,
and its periodic structure is an additional coefficient hypothesis.
