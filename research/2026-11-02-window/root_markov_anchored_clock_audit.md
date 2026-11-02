# Root audit of the conditional phase-Markov anchored clock

Date: 2026-11-02. Auditor: /root.
Candidate: current_markov_anchored_clock_revuz_criterion.md,
Git blob b815a99722591aa082cc5daff0a51276dc37580a.
Independent audit: rank_audit_markov_anchored_clock.md,
Git blob ef5a2a308e7f76aa27eb3fb45c8d532946017099.
Verdict: NO_GAP_FOUND under the explicit Borel-right phase-Markov
premise (M). That premise remains unproved for the sharp failure law.

## 1. The clock is an intrinsic unlabelled functional

After taking the expectation over one independent partner path, the
weighted crossing measure on an interval depends only on the first
phase-path segment and its physical time coordinate. The deterministic
partner entrance relation makes these segment definitions consistent.
This verifies additivity before any history label is inserted.

AES/WCP pay local finite mass, continuity and an all-interval version
on the actual entrance paths. At a fixed first path and fixed time,
spatial nonatomicity of the partner makes the averaged atom zero.
Past-segment measurability and future-segment measurability give the
optional and co-predictable versions of this diffuse random measure
on the translated path construction. A bounded Borel state restriction
preserves both properties and its continuity. No assertion that a
history-weighted measure is itself a phase additive functional is used.

## 2. Excessive measure and normalization are exact

For Y=(physical time,X,V), killed at T, the entrance identity gives

 m P_s f = integral_s^T E f(t,X_t,V_t)dt <= m f,
 m(dt,dz)=dt Law(X_t,V_t)(dz).

Integrating translated copies of the actual entrance path over the
global birth time gives the Kuznetsov finite-dimensional distributions.
The characteristic measure of its intrinsic clock is exactly
E integral f(t,X_t,V_t)dA_t: each physical t lies in a global unit
interval for a set of translated birth times of Lebesgue length one.
The comparator integral a(t,X_t,V_t)dt has characteristic measure a m.
All these statements are positive-measure equalities; they do not
claim uniqueness merely from equality of expectations.

## 3. External uniqueness input inspected

The primary author manuscript is Fitzsimmons--Getoor, Homogeneous
Random Measures and Strongly Supermedian Kernels of a Markov Process:
https://mathweb.ucsd.edu/~pfitz/downloads/hrmlaf.pdf
Journal mirror:
https://emis.muni.cz/journals/EJP-ECP/article/download/142/142-298-1-PB.pdf

Root independently retrieved the complete uniqueness clause of
Proposition 3.8(ii) and equation 3.7 from the primary manuscript through
indexed full-text search on 2026-11-02. Direct PDF open requests timed
out; the independent rank audit opened the full primary journal PDF.
The theorem identifies optional co-predictable homogeneous random
measures carried by the process lifetime when their common
characteristic measure is sigma-finite, up to Q_m-indistinguishability.
This is the sole external uniqueness input, used in its Borel-right
setting. No transition density, symmetry or strong dual family is
inserted.

Equality on translated paths transfers to the original entrance law
because failure of equality on the fixed PHYSICAL strip is invariant
under global birth translation. Thus this step does not assume that
the initial distribution avoids every m-exceptional point. The finite
local characteristic measure makes the unbounded density comparator
integrable and its time integral finite almost surely.

## 4. The endpoint factor and tag conditioning

PPA supplies exactly one ordinary velocity endpoint at regular
transverse pressure pairs after removing the singular pressure carrier
and its stated ordinary exceptional sets. Pair symmetry selects half
the ordered-pair clock when the FIRST endpoint is that endpoint. This
is the same half in the definition of Pi, hence its characteristic
measure is p(t,F_t(x))dt Law(X_t,V_t), with no extra factor.

Applying the preceding uniqueness theorem to this state-restricted
clock gives dA_*=p(t,R_t)dt. Only now may one multiply by a history tag
and use ordinary conditioning. This proves the entire conditional
history-tag law at the regular anchored endpoint under (M).

## 5. Scope retained

The result does not identify the second endpoint, does not prove
averaged-tag pressure equals ordinary conditional tag times pressure,
and does not remove singular pressure. A finite-stage Markov law need
not have a Markov sharp limit. Replacing an adapted row by its phase
conditional average does not, without a separate theorem, produce a
Borel-right family with the required whole-graph law. The saved
PMS/ROR/MRP scope check remains in force. Even a successful realization
would still leave the singular and nonlinear signed-current obligations.
The unrestricted classical Holder target remains UNRESOLVED.
