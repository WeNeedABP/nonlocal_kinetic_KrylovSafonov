# Independent audit of the focus-aligned coupling

## CANDIDATE_VERSION

- Complete FC1–FC5 in `focusing_coupling_probe.md`, frozen blob
  `d23a8fa861a6001693c303b3f300c2a46d23c454`.
- Complete SCP1–SCP6 in `scalar_coupling_probe.md`, frozen blob
  `45292c4a2feb92d0188446803beb88193493c48b`.

The initial focusing candidate was blob
`034c35cf02b98cd6c510b24e10a876db246922cc`. At the reviewer's request,
the author made the moment ranges in FC1 explicitly positive:
`0<p<gamma/sigma` and `0<q<gamma`. Reversing just those additions
reproduces the initial blob hash, as verified computationally. The
scalar dependency did not change.

## REVIEW_MODE_AND_ACTUAL_PROVENANCE

Separate spawned LLM reviewer, not an author of either proof. The reviewer
read both complete candidates and reconstructed the joint jump measure,
construction, stopping argument, dimension extension, and kinetic estimates.
A separate child reviewer also read and reconstructed complete SCP1–SCP6.
That worker inherited the current task context; a blinded review is not
claimed. The candidate's author/reconstruction status labels were visible
but were not used as evidence. The precise N10 formula was additionally
read to check inclusion of that family.

This review follows the previously read exact project target and research
procedure. It is written LLM scrutiny, not formal verification or expert
certification. The reviewer did not edit either mathematical source.

## SCOPE_CHECKED_AND_NOT_CHECKED

SCP1–SCP6 are checked for a scalar one-dimensional stable-like evolution
with an actual deterministic additive component and a nonnegative
state-dependent remainder supported away from zero. The latter cutoff is
positive for each process, although all estimates are independent of it.
The allowed deterministic additive density may exceed the stable lower
baseline and depend on time and increment.

FC1–FC5 are checked in every finite dimension, at every fixed positive
ellipticity contrast, for the stated closed focusing kernels
`k(t,x,v,w)=b(t,x+(T-t)v,(T-t)w)` with the same finite-remainder
hypothesis. The conclusion is a fractional-distance contraction at the
one prescribed focus time, for `T=A r^sigma` and structural sufficiently
large A. Identical initial phase-space states can simply be coupled
synchronously.

No rough infinite-remainder construction is inferred. No all-horizon
SK1 statement, restartable full kinetic contraction, local exit/source
comparison, or Holder theorem is certified. The two focusing coordinates
meeting is not the same as the full kinetic states meeting.

## VERDICT

**NO_GAP_FOUND** in the complete revised FC1–FC5 and frozen SCP1–SCP6.

## ISSUES

The original FC1 wording omitted positivity in its moment-order
quantifiers. Negative orders would not have the stated zero-start
interpretation. The author corrected this precision issue; all orders
actually used in FC2–FC3 were already strictly positive. No remaining
material mathematical gap was located.

## MOST_FRAGILE_STEP_RECONSTRUCTED: actual reset/doubling coupling

At a nonzero vector difference `a=y_1-y_2`, put

\[
q_a(w)=\frac\lambda2\min\{\nu(w),\nu(w+a)\},
\qquad m_a=q_a+q_{-a}.
\]

Each q is finite: near either potential singularity the other density
in the minimum is bounded, and the common tail is integrable. Also
`m_a<=lambda nu`, and reflection interchanges the two q densities,
so m is even. For branches `(w,w+a)` and `(w,w-a)`, the first marginal
removed from the synchronous density is m. In the second marginal,

\[
q_a(u-a)=q_{-a}(u),\qquad
q_{-a}(u+a)=q_a(u),
\]

so the removed density is again m. The synchronous remainder plus
the two branches therefore gives **exactly** `lambda nu` in each
coordinate. Each aggregate removed marginal is even, which makes
its truncated small-jump first moment zero. Writing the finite
branches without compensation consequently introduces no drift
correction in either coordinate. Individual branches need not be even;
it is their sum in each marginal that matters.

The difference after the first branch is
`a+w-(w+a)=0`; after the second it is `2a`. These are exact atoms of
the difference transition, although the marginal increments have
densities. In dimension one, splitting at `w=-a/2` gives
`R(a)=2^sigma lambda |a|^(-sigma)/sigma`. In general dimension,
rotation and scaling give FC5.1 with a finite strictly positive
structural constant. The normalization agrees with the one-dimensional
formula.

For the residuals, synchronize `min(r_1,r_2)` and assign the two positive
parts to the individual coordinates. All three are even. The residual
difference generator is exactly

\[
\frac12\int\Delta_w^2\psi(a)|r_1(w)-r_2(w)|\,dw.
\]

In particular the intensity bound is `(Lambda-lambda)nu`, not twice
that quantity. This verifies every marginal rate and the reset/doubling
factor in the Lyapunov generator.

### Nonanticipative construction and absence of accumulation

The joint law can be built using marked baseline proposals, with branch
probabilities depending on the current difference, or by interlacing
the finite off-diagonal branches with the symmetric synchronous Levy
measure `lambda nu-m_a`. Between changes of the difference, a is
constant. The optional deterministic additive density beyond
`lambda nu` is also synchronous and never changes a.

Two independent residual proposal envelopes of density
`(Lambda-lambda)nu 1_(|w|>=delta)` suffice: the first is allocated to
the common residual and coordinate-one remainder, whose sum is r_1;
the second supplies the coordinate-two remainder. Their counts on
each compact time interval are finite almost surely. All selections
depend only on the current pair, current time, and current mark.
There is no conditioning on a future meeting or future state.

Between successive residual proposals, every failed baseline meeting
doubles a, multiplying the total off-diagonal rate by `2^(-sigma)`.
The rate is therefore bounded by its finite initial value during that
interval. A successful event absorbs the difference at zero. Thus
only finitely many difference events occur on each compact interval.
Common infinite-activity jumps are genuine synchronous Levy jumps
and do not alter this argument. Finite concatenations of these
nonexplosive paths also give nonexplosive coordinates.

Consequently a nonzero difference cannot approach zero through an
unaddressed finite-time accumulation. This conclusion uses the actual
finite residual cutoff. It would not follow from the generator
calculation alone for an arbitrary infinite-activity residual.

The coordinate compensators and truncated drifts coincide with the
specified scalar operator. Identification with the original marginal
law is legitimate: a fixed additive Levy evolution plus a bounded-rate
Borel jump perturbation has the explicit proposal construction and
its unique bounded-perturbation/Duhamel evolution. Continuity of the
residual coefficient is unnecessary. After meeting, the same scalar
kernel at the same state permits fully synchronous continuation.

## Small-power drift in one and all dimensions

In dimension one, concavity makes the centered difference of
`|a|^gamma` nonpositive for `|w|<=|a|`. On the complementary region,
scale to `a=1` and use

\[
(\Delta_w^2|1|^\gamma)_+
\le 2\gamma(2|w|)^\gamma\log(2|w|).
\]

The radial integral gives exactly
`4 gamma 2^gamma [log(2)/(sigma-gamma)+1/(sigma-gamma)^2]`.
For `gamma<=min(sigma/2,1/2)`, SCP3.1's displayed constant bounds
this expression. The baseline contribution is at most
`-B_sigma lambda |a|^(gamma-sigma)`, and the chosen gamma makes
the residual contribution at most half of this magnitude. This
checks SCP3.2 and its explicit kappa.

For higher dimensions the small-increment region is not discarded by
one-dimensional concavity. FC5 instead correctly uses
`||D^2|z|^gamma|| <= C_d gamma |a|^(gamma-2)` on the segment when
`|w|<=|a|/2`. Integrating its quadratic remainder gives
`C gamma |a|^(gamma-sigma)`. On the complement, the bound

\[
(\Delta_w^2|a|^\gamma)_+
\le2\gamma|a|^\gamma(1+|w|/|a|)^{\gamma_0}
       \log(1+|w|/|a|)
\]

has a finite radial integral because `gamma_0<sigma`. This proves
FC5.2 uniformly for positive gamma up to gamma_0. The baseline
factor `2^gamma-2` remains bounded strictly below zero as gamma
decreases to zero, whereas the residual bound is proportional to
gamma. A positive structural gamma therefore works at every fixed
contrast in every dimension. The exponent is allowed to deteriorate
with the contrast.

## Stopping, coalescence tail, and maximal moments

On an annulus away from zero, the difference jump rates are bounded.
For a fixed residual cutoff, the residual jump cost has finite
gamma moment because `gamma<sigma`. The stopped Dynkin formula
for the nonnegative cost is therefore valid, including an exact
landing at its nonsmooth absorbing point zero. Exit overshoots have
finite expected cost; they are kept in the identity and later
discarded as nonnegative terms, never bounded by the exit radius.

The annular stops increase to meeting or infinity. On each compact
time interval, the finite number of difference events established
above gives a strictly positive minimum nonzero distance along the
path before any actual meeting, and a finite maximum. Thus no
boundary behavior is missing from the localization limit. Fatou
for the terminal cost and monotone convergence for the nonnegative
drift integral yield SCP5.1. The conditional version makes the
absorbed cost a nonnegative supermartingale.

Its maximal inequality gives
`P(sup |A|>=r)<=min(1,|a_0|^gamma/r^gamma)`. Stopping also at
`tau_r=inf{|A|>=r}`, the negative exponent `gamma-sigma` implies

\[
\mathbb E(t\wedge\tau\wedge\tau_r)
\le\kappa^{-1}|a_0|^\gamma r^{\sigma-\gamma}.
\]

Splitting the event of no meeting according to whether tau_r has
occurred and choosing `r=(kappa t)^(1/sigma)` gives the stated
meeting tail. Integrating the maximum tail gives
`gamma |a_0|^q/(gamma-q)` for `0<q<gamma`. These derivations are
unchanged for vector differences when the Euclidean norm is used.

## The shared deterministic clock and exact kinetic marginal laws

For `Y=X+(T-t)V`, the transport terms cancel. Setting `z=(T-t)w`
in the velocity jump integral gives the scalar/vector Y intensity

\[
(T-t)^\sigma b(t,Y,z)|z|^{-d-\sigma}\,dz.
\]

The factor `(T-t)^sigma` is deterministic and common to both copies.
The operational clock `Theta(t)=integral_0^t(T-s)^sigma ds` is
therefore shared; no state-dependent or different per-copy clock is
introduced. The finite Y remainder is supported on `|z|>=delta_0`.
In physical velocity it is supported on
`|w|>=delta_0/(T-t)>=delta_0/T`, so the actual kinetic construction
also retains a uniform positive remainder cutoff over this horizon.

Before time `T/2`, lift a Y jump z to a velocity jump `z/(T-t)`.
The transformed marginal intensity is exactly
`b(t,Y,(T-t)w)|w|^(-d-sigma)dw`. Changes in the symmetric
compensation radius have zero drift by evenness. Recovering V by
this deterministic stochastic integral and setting `X=Y-(T-t)V`
gives `dX=V dt`. The inverse factor is bounded on the interval
where this lift is used.

If the Y copies meet there, their physical velocity jump kernels
are equal at every subsequent common physical time. Synchronous
physical increments then preserve `Delta Y=0`. This avoids any
singular division by `T-t` near the terminal time. If meeting fails,
independent valid future marginal constructions may instead be used
from time `T/2`. All switches are at stopping times or a deterministic
time and use fresh admissible noises. Both kinetic marginal laws
are retained.

On `[0,T/2]`, `Theta(t)>=(T/2)^sigma t`. The scalar meeting tail
therefore becomes FC1.3. Integrating that tail proves
`E(tau wedge T/2)^p <= C_p(|D_0|/T)^(sigma p)` for the clarified
positive range `p<gamma/sigma`. The maximum estimate applies to
the stopped path and gives the other part of FC1.4. No coefficient
mixing rate or continuity bound enters these estimates.

## Hidden terminal velocity and terminal cost scales

Since `dD=(T-t)d(Delta V)` before the early meeting, integration by
parts gives

\[
\Delta V_t=\Delta V_0+
 \frac{D_t}{T-t}-\frac{D_0}{T}
 -\int_0^t\frac{D_s}{(T-s)^2}\,ds.
\]

At meeting `D_tau=0`; afterward the velocity difference is constant.
Using `D_0=Delta x_0+T Delta v_0` gives exactly FC2.1. The terminal
spatial difference is zero, because equal Y is preserved to the
focus, or directly because the remaining deterministic transport
cancels `Delta X_tau=-(T-tau)Delta V_tau`. The terminal velocity
difference need not vanish and is correctly retained.

For `beta=gamma/[2(1+sigma)]`, Holder exponents
`(1+sigma)/sigma` and `1+sigma` require the strictly admissible
moments `gamma/(2sigma)` and `gamma/2`. Their product gives

\[
\mathbb E[((\tau\wedge T/2)M_D)^\beta]
\le C(|D_0|/T)^{\sigma\beta}|D_0|^\beta.
\]

The integral in FC2.1 is bounded in magnitude by `4 tau M_D/T^2`.
Subadditivity yields FC2.3, including its denominator power
`T^((2+sigma)beta)`.

For `T=A r^sigma`, `A>=1`, one has
`|D_0|<=(1+A)r^(1+sigma)`. Substitution makes each successful-event
term at most `C A^(-beta) r^beta`; the exponents of r cancel to
exactly beta. The failure probability is at most
`C A^(-gamma/sigma)`.

For completeness, the marginal maximal noise estimate uses only
the stable upper intensity and evenness, not an additive-noise
representation of the full state-dependent marginal. A large-jump
split and the compensated-small-jump second moment give
`P(sup|V_t-V_0|>R)<=min(1,C Lambda T R^(-sigma))`, hence moments
of orders below sigma. Integrated-position noise has kinetic scale
`T^(1/sigma)`. The deterministic spatial separation is at most
`(1+A)r^(1+sigma)`, whose kinetic root is bounded by
`C A^(1/sigma)r`. Triangle and subadditive-power inequalities thus
give FC3.3 under any endpoint coupling with the correct marginals.

Holder on the failure event then contributes

\[
C A^{\beta/\sigma}
 A^{-(\gamma/\sigma)(1-\beta/\gamma)}r^\beta
=C A^{(2\beta-\gamma)/\sigma}r^\beta
=C A^{-2\beta}r^\beta.
\]

This checks FC3.4 and hence FC3.5. A sufficiently large structural
A makes the sum of the successful and failed contributions at most
one half. No independence of the failure event from the endpoint
noise is used.

## SOURCE_AND_HYPOTHESIS_CHECKS

The entire scalar dependency was reconstructed, including its
deterministic-additive-component extension. The N10 formula was
inspected in `source_checks.md`, blob
`0431ed1fe2049231618fa32c3eb9c891c7ec61e6`. Its finite shells admit
a base-independent minimum coefficient: on each shell subtract
the cosine amplitude from its constant baseline, and outside the
shells retain that baseline, including the fixed structural time
rescaling. The resulting nonnegative remainder vanishes below the
smallest shell. Thus the stated finite N10 family satisfies the
actual construction hypothesis.

No uninspected external coupling theorem is load-bearing. The
higher-dimensional adaptation was checked rather than inferred
from the one-dimensional concavity argument. All constants may
depend on dimension, sigma, and the fixed ellipticity interval,
but not on the finite shell count, frequencies, or remainder cutoff.

The prescribed focus is essential. For a general kinetic kernel,
equal Y does not make future coefficients equal because hidden
velocity dependence remains. Even within this family, restarting
at an arbitrary later block with a different endpoint does not
change the kernel's original focus. The present contraction cannot
therefore be iterated as an all-horizon SK1 estimate. This remains
a positive, qualitative-to-quantitative test of the closed focusing
family, with no full-target Holder conclusion.
