# Audit: natural ground state, constant reset, and native transfer

Date: 2026-11-10 UTC. Reviewer: `/root/transport_alternative`.

CANDIDATE_VERSION: `notes/natural_ground_state_constant_reset_and_native_transfer.md`,
Git blob `3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-agent written reconstruction of
the complete frozen GSR note. The reviewer read NRR, RPT and its audit,
DCA, and the full OPRT proof and matching audit. I did not author GSR or
its ground-state construction. I previously reconstructed CFR and authored
the parallel even-gain color-defect extension; its elementary conditional
variance calculation is related to GSR15--18. This is written mathematical
scrutiny, not formal verification or external expert certification.

VERDICT: **NO_GAP_FOUND in the stated auxiliary change-of-law theorem.**

## Scope checked and not checked

Checked: the bounded natural ground-state potential; the finite-prefix
martingale and common transformed family; the exact transformed jump kernel
and compensated drift; the constant reset; product-birth cancellation in
the whole-path likelihood; native observable domination; the transformed
law's OWN posterior trace and jump energy; its moments, unweighted spatial
fidelity, conservative colored continuity system; and the count-independent
comparison of time-retaining spatial source records.

Not checked here: existence of the imported original common Hunt family,
the full target-to-native reduction, a new kinetic Hölder theorem for the
transformed class, a spatial overlap lower bound, or the remaining fine-copy
transport estimate. The original law and the transformed law are distinct.

## 1. Martingale and exact generator

For `h=kappa`, the inherited full-tail estimate is the absolute centered
bound `int q |delta_w^2 h| nu(dw)<=C h`. It implies the stated bounded
potential `V=L_q h/h`. The kinetic transport annihilates h because h
depends only on velocity. The extended Dynkin identity for this bounded
smooth h can be obtained by stopping the given martingale problem on
compact phase sets and approximating h by compactly supported smooth
functions. The full tail and bounded derivatives permit the localized
limit. The jump product rule then shows that

    h(V_(s+c))/h(V_s) exp(-int_0^c V(s+r,Z_(s+r))dr)

is a local martingale. For each fixed initial state it is bounded on a
finite horizon by `||h||_infinity exp(C H)/h(V_s)`, so it is a true
martingale of mean one. Positivity of h is essential here and holds
globally. There is no asserted lower bound uniform in initial velocity.

The multiplicative likelihood gives Chapman--Kolmogorov and the same
strong Markov continuation after stopping times. Its generator is exactly
`h^(-1) A(h f)-V f`. Expanding the compensated jump representation gives
the kernel `q h(v+w)/h(v) nu(dw)` and the small-mark drift in GSR5. The
drift integral is absolutely bounded by `C int_(|w|<=1)|w|^2 nu(dw)`.
The logarithmic derivative of h controls the small-mark ratio uniformly.

For large marks, original increment evenness is used BEFORE transforming:
pairing `w,-w` converts the receiving sum into `delta_w^2 h+2h`.
The full absolute centered bound therefore gives a uniform large-mark
rate. This proves the finite expected counts required later at every
cutoff. It does not recover global stable comparability or evenness of
the transformed kernel.

## 2. Constant source and likelihood after a product birth

The transformed marked gain is

    h(v)^(-1) J(h f)(x,v)=int r(y)h(y)f(x,y)dy=a_* R_* f(x).

The original mark assignment can be retained under the density change;
the new compensator has this displayed gain. Thus its rate is constant
and its receiving law is the fixed `r_*`. The conditional survival
function solves `S'(h)=-a_* S(h)`, proving the exponential waiting law.
This gives no independence of the later state-dependent residual path
from those reset records, and the source does not assert such independence.

At birth, the density multiplier is `h(V_s)/a_0` because the original
velocity receiver is the common product factor r0. Multiplication by the
path martingale cancels its initial denominator h(V_s), leaving GSR10
exactly. The normalization a0 is independent of the tag, birth position,
and observed birth time; their masses are therefore preserved. The
endpoint numerator h(V_(s+c)) is bounded, yielding a deterministic bound
on the ENTIRE finite-prefix likelihood, not merely on each one-time
marginal. This proves GSR11 for arbitrary nonnegative measurable path
functionals, including the original true-exit record and actual marked
jump sums. It adds no event-count factor.

The assertion concerns the same observable on the reweighted paths.
It does not identify the new posterior with the old one or transplant
the original PDE to the new generator.

## 3. Reconstructing the own-posterior trace extension

Testing the transformed Bayes risk with the old cohort decoder is a
legitimate upper bound, since that decoder is just a bounded measurable
candidate estimator on the new law. GSR10 then proves GSR12.

For the new common family, the reverse conditional-expectation identity
behind OPRT remains valid, independently of evenness or lower bounds.
Its deterministic-partition squared increments telescope into the risk
increase. The physical right-limit construction supplies a cadlag
posterior version, and the sum of its physical jump squares is bounded
by that increase.

I checked every occurrence of OPRT's bounded stable density assumption.
For OPRT14--16 it is used to make the cutoff jump count integrable and
the receiving measure finite. For OPRT19--20 its bounded cutoff rate
transfers a `dt dP`-null incoming trace discrepancy to actual jumps by
predictable compensation. GSR6--7 supply precisely these properties.
The deterministic future-average construction, strong Markov step,
weighted finite mixture of receiving measures, and monotone removal of
the cutoff then go through with the new kernel. No separate bound on
the whole infinite receiving measure is needed. Continuous posterior
variation was already retained in OPRT.

This proves GSR13 with the new posterior and its new receiving version.
The upper bound `4 B_H D` uses the transformed terminal risk, not an
unjustified evaluation of the old receiving version on the new law.
The stated strict future buffer is preserved.

## 4. Moments, spatial fidelity, and flux

The moment estimate follows directly from the endpoint likelihood:
`|v|^p h(v)` is bounded for every `p<=d+sigma`. It is evaluated before
averaging under the original law. Thus the endpoint exponent is valid
and no moment of the original phase distribution was inserted. As
`d+sigma>1`, this supplies an absolutely integrable velocity flux in
every allowed stable regime.

For the constant reset, conditioning the incoming own-posterior on the
spatial coordinate yields beta. The actual receiving square splits
orthogonally into `a_* int |b^kappa-beta|^2 dM^kappa` and a second
nonnegative receiving-refit square. Combining this with total variance
and GSR12--13 proves GSR16, including its linear dependence on D.

Spatial tests are annihilated by the transformed jump and compensated
drift operators, so their generator remains exactly `v.grad_x`.
Consequently the unweighted spatial equation has no reaction. The
colored flux identity uses the same source velocity and the same
spatial posterior. Hölder with `p=min(2,d+sigma)` and `p'>=2` gives
GSR18 from the native conditional variance and the stated moment bound.
No derivative or renormalization of beta is used.

## 5. Source-record comparison and the retained cap

Starting an original leg from eta and the new leg from
`eta^kappa=eta h/a_eta`, the exact path density before its next reset
is `h(V_(t+h)) exp(-int V)/a_eta`. Multiplying its inverse by the
original next-source rate h(V_(t+h)) cancels that endpoint factor.
The original spatial next-source density therefore becomes

    a_eta E^kappa[exp(int V); S>t+h, X_(t+h) in dy],

whereas the transformed next-source density is

    a_* P^kappa(S>t+h, X_(t+h) in dy).

The bounded potential gives exactly GSR19 in both directions, as
inequalities of spatial measures. At every subsequent natural reset,
eta=r and a_eta=a_*. Thus only the first ratio `a_0/a_*` remains
under composition, and the exponential factors depend on the sum of
ages, not on the number of legs. This verifies GSR20.

The comparison does not identify the final original velocity receiver
r with r_*. The true terminal no-reset phase record is separately
retained under the whole-path likelihood; no two-sided uniform inverse
likelihood for that terminal phase is asserted.

## Conclusion of the review

GSR provides a legitimate, quantitatively related new native law with
a constant reset, a moment above one, and an unweighted conservative
spatial near-bit ledger. The remaining residual dynamics can still
depend arbitrarily on time and phase. The common rough spatial transport
and a source-chain communication bound remain open; constant waiting
rate alone is not spatial minorization. No material gap was found in
the claims actually made by the frozen source.
