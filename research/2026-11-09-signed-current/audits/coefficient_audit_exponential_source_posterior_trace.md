# Independent audit of the exponential source posterior trace

Date: 2026-11-09 UTC. Auditor: `/root/coefficient_potential`.

Frozen source:
`notes/exponential_source_posterior_receiving_trace.md`,
Git blob `1dd8b14c7c326386d61b02519ead8a9cdb0bb2b7` (EBT).

Verdict: **NO_GAP_FOUND in the stated auxiliary full-phase trace theorem**,
using the already audited OPRT/OPS reverse-martingale and future-average
construction. The new killed-cohort filtration and all normalization,
birth, physical-jump and terminal conventions were reconstructed below.
This is not a review of an independent-copy birth-refit estimate; EBT
explicitly leaves that estimate open.

## 1. Future filtration and the three regimes

Conditioning on the selected event `E` is legitimate for the reverse
future-filtration martingale. The conditional law before birth need not
be a Markov law on the single sentinel state. The source correctly
does not claim this: before `S`, the FUTURE path reveals `(S,Z_S)`,
and its remaining conditional distribution uses the common postbirth
family. Therefore `C_t=beta_B(S,Z_S)` on `t<S`.

While alive, the future contains the current physical phase, its common
future under `Q`, and an independent remaining exponential death age.
Memorylessness removes the hidden birth time from the conditional future
law. This yields the posterior `u(t,Z_t)` of the alive measure `M_t`,
with the same physical time retained. The argument would generally fail
for a uniform death age, because the remaining lifetime would reveal
information about the hidden birth time.

After death, the future path is the frozen TRUE record `(D_h,Z_Dh)`.
The posterior is therefore `beta_A` of the complete death record,
including the deterministic cap. A common cemetery point would have
changed this posterior and is not used.

The observable path is cadlag on the disjoint union of prebirth, alive,
and frozen-record sectors. Its current value is recovered by right
limits from the strict future. Thus the same decreasing-filtration
regularization as OPRT applies. Its quadratic variation bound involves
the risk difference `Delta_BA/p` under the normalized selected law.

## 2. Stopping-time trace and incoming values

The prebirth future posterior is not forward adapted. Gating it by
`1_(S<=t)` resolves exactly the needed issue: at deterministic times the
gated alive and dead versions are actual adapted functions, and their
cadlag version remains adapted in the usual right-continuous forward
filtration. Hence at a birth or postbirth stopping time the value of
`C` is forward measurable.

The future-average `u^epsilon` uses the killed common family, with the
death clock observed causally. Conditional on the actual forward
stopping sigma-field after birth, its future is precisely that family;
selection at `S` has introduced no future conditioning. Ordinary-time
equality is substituted only inside a time integral. Since that equality
holds outside one zero `dt` path set, it also holds when integrating over
a random postbirth interval. Bounded cadlag right continuity then gives
the claimed `L^2` convergence to `C_R`.

The true birth is one event. Each physical mark cutoff has finite expected
count. The common finite weighted mixture of occupation, birth and cutoff
receiver measures therefore supports one Borel limit. Taking a countable
cutoff union is sufficient; sigma-finiteness of the full infinite receiver
pushforward is not assumed.

For physical incoming values, the gated left process is predictable.
Its equality with `u(t,Z_(t-))` holds at ordinary alive times, because a
cadlag path has only countably many jumps. Predictable compensation
passes this equality to the finite-rate physical cutoff events. The
birth jump is kept separately; the physical alive compensator only
counts postbirth events. The independent continuous death clock and the
fixed terminal time introduce no simultaneous physical jump with positive
probability.

The dense-partition reverse-martingale energy pays the square of the
birth jump `beta_B-u^tr` and all physical receiving jump squares. Other
information jumps, if present, have nonnegative squares and can be
dropped. This reconstructs EBT11 with no missing event-count factor.

## 3. Native budget and finite-measure normalization

The death record is a Markov image of the true birth record, giving
`R(A)>=R(B)`. The original OPS stopping estimator is a deterministic
function of `(D_h,Z_Dh)` and can be used as a competitor for the selected
death posterior. Multiplying its nonnegative maximal error by `1_E`
can only decrease the error. Thus `R(A)<=4rho(T)` without division by
the selected mass `p`.

Temporary conditioning on `E` divides all risks and energy by `p`;
multiplying the final reverse-martingale inequality by `p` returns EBT11
and EBT12 exactly. The interior death measure is `M_t dt/h`; the remaining
mass is the true capped face. Hence the interior posterior is identical
to the occupation posterior and
`int R(M_t/h)dt<=R(A)` by nonnegativity of the capped risk.

## 4. Genuine source and one-sided fine face

For a genuine independent velocity source `f_G G`, the usual orthogonal
decomposition of the receiving square is

    int M(dz)G(dw)|u^tr(z+w)-u(z)|^2
       =R(MG)-R(M)+int MG|b_(MG)-u^tr|^2.

This is applied to the alive population's own posterior, rather than
substituting the original population posterior on a new prior. The
last term is nonnegative, so EBT11 pays EBT13. Homogeneity under division
by `h` gives EBT14, including its exact inverse-age factor.

The fixed-velocity oblique kernel tends weakly to the vertical source.
For HSA's ordinary first source, its birth measure has no deterministic
time atoms; the original phase also has no fixed-time jumps. At each
fixed native law and `h`, the moving alive measures consequently have
the weak convergence needed for the bounded-continuous-estimator
argument. An optimal bounded Borel decoder can be approximated in its
finite target measure by bounded continuous decoders. This proves only
an upper limit for the Bayes risk, exactly as stated. Risk is bounded
by a fixed multiple of `1/h`, so the averaged reverse-Fatou passage is
legitimate at this fixed `h` before the native limit.

Finally `D+H^sigma D/h=o(h)` for fixed `H` when `sqrt(D)=o(h)`.
No rate in the independent copy floor follows, and none is asserted.

## Retained limit of the result

The canonical trace on the birth measure is uncopied. Passing its
square through a common channel controls a conditional mean fitted on
the BIRTH prior. It does not identify that mean with the posterior
fitted on the observed OCCUPATION prior. The remaining negative
birth-refit square in the observed entropy ledger must keep its proper
prior and sign. EBT is an auxiliary advance at this interface, not a
resolution of the exact kinetic Hölder target.
