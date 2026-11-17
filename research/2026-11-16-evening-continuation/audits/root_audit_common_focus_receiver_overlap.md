# Root audit of common-focus receiver overlap and signed-input cancellation

Date: 2026-11-16 UTC. Reviewer: /root.
Verdict: **NO_GAP_FOUND in FDC26 v1 under its explicit common-kernel premise.**
This is a scoped written review, not formal verification or a new audit
of the complete inherited focal Holder theorem.

Frozen source:
`notes/fourier_common_focus_receiver_overlap_and_mass_zero_cancellation.md`,
`bc36c97786b66a16947d4f6af01cdcd208b68c9e`.

## 1. The actual projection and its exact premise

For one terminal focus T, Y_t=X_t+(T-t)V_t has differential
(T-t)dV_t, with no transport remainder. At T it equals X_T.
If the original row depends on the base only through Y, changing
marks to z=(T-t)w and using the clock int(T-r)^sigma dr gives
the displayed closed nonkinetic row. The strict-reserve Fourier
examples retain FMP's exact Borel-time, phase-continuous and
even-mark hypotheses under this transformation. Their actual
uniqueness therefore supplies one common projected Markov kernel.
The single zero-clock endpoint adds no interval or extra jump.

For general Borel common-focus rows, the candidate does not infer
uniqueness just from writing a generator. It makes the one common
kernel an explicit paid premise or invokes the stated finite
interlacing construction. This distinction is necessary and is
correctly retained.

## 2. The independent initial receiver gives an exact common channel

With H=T-S and a genuine product start, the projected initial law
is mu*eta_H, where eta_H(y)=H^(-d)eta(y/H). Applying the SAME
projected transition gives the exact terminal law P^*(mu*eta_H).
The equality is valid for arbitrary finite spatial measures and
does not presume a terminal Lebesgue density.

Markov-kernel contraction in the total variation NORM, together
with the W^(1,1) translation bound, proves

    ||K_x-K_x'||_TV
       <=min(2,H^(-1)||grad eta||_1 |x-x'|).

Integrating the difference against a coupling of the two spatial
input probabilities proves FDC5 and its W_1 consequence. Linearity
gives P^*(xi*eta_H) for a signed mass-zero spatial input. This is
a comparison of the complete actual outputs, not an estimate of
two absolute Fourier columns or merely their zero-frequency values.

## 3. Student log gradients imply a common actual lower measure

For eta proportional to (1+|v|^2)^(-A), the norm of its logarithmic
gradient is 2A|v|/(1+|v|^2)<=A. Integration on the translation
segment gives the two pointwise exponential bounds on eta_H.
The positive Markov kernel preserves them. Thus the K_x are
mutually absolutely continuous with each other, with the stated
bounded likelihood ratios, whether or not any K_x has a Lebesgue
density. Also ||grad eta||_1<=A, as asserted.

For inputs supported in one B_R(x0), integrate the lower measure
bound K_x>=exp(-AR/H)K_x0. Each output dominates its original
mass times that SAME probability measure. Their common mass is
at least exp(-AR/H)min(m_0,m_1). No coupling conditioned on a
successful event or color-dependent transition is introduced.

## 4. The concentration example and subsequent evolution have different scopes

Each LPF row has the common terminal focus T=1. The FDC constants
depend on its fixed receiver and H, not on its frequency scale.
LPF's positive Fourier peak calculation also applies at its terminal
time itself; if that marginal has a local L2 density, the same
fixed-cutoff Parseval inequality bounds its norm below by a diverging
power. Consequently large or infinite positive columns are compatible
with the uniform TV difference and common-measure estimates here.
No L2 regularity of the signed difference is inferred.

At a later SBO focal switch the incoming phase law is correlated,
and the previous spatial comparison does not identify the two
full phase states. The independent receiver cannot be silently
reintroduced. Likewise the natural multiplier g(v+w)/g(v)
typically creates separate velocity dependence after projection.
The source expressly leaves both interfaces open.

The inherited FPH/NFH target regimes are credited, rather than
claimed as new. The reviewed new statement is the explicit
product-receiver channel, its signed-input bound and its common
actual reference measure. It supplies neither the unrestricted
native source estimate nor a resolution of the authoritative target.
