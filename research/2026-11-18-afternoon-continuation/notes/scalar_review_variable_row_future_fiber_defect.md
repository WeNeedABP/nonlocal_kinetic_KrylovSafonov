# SC-VFD30-A1 — Audit of the genuine variable-row future oscillation inequality

Date: 2026-11-18. Auditor: /root/repository_identity.

**Verdict: NO_GAP_FOUND in the stated periodic-calibration lemma.**

Audited VFD30: \`26f033fc8d3178b38bb2fcd1688f08d901b9ba91\`, \`forecast_variable_row_periodic_future_fiber_defect.md\`.

## 1. Genuine finite channel and normalization

On the mark cube \(B_t=[-\epsilon/(2t),\epsilon/(2t)]^d\), every mark has length at most \(R_t=\sqrt d\,\epsilon/(2t)\). Therefore
\[
 j_t(w)=\lambda R_t^{-d-\sigma}1_{B_t}(w)
 \le q(t,b,v,w)|w|^{-d-\sigma}.
\]
It is an even finite density, including at the origin. Its total rate is exactly
\[
 \lambda R_t^{-d-\sigma}(\epsilon/t)^d
 =\lambda\,2^{d+\sigma}d^{-(d+\sigma)/2}(t/\epsilon)^\sigma.
\]
No infinite-activity component is replaced by this channel; the remaining nonnegative kernel is retained until its favorable extremum sign is used.

Because \(j_t\) is even, its paired generator equals its ordinary finite receiving integral. Uniform marks in the cube make \(b-tw\) uniform on one full spatial period. The resulting velocity is correlated with that position, but the deterministic fiber bounds
\(\eta(b')\le Y(b',v')\le\eta(b')+\delta\)
make independence unnecessary.

## 2. Extrema and actual generator signs

At a global maximum all genuine receiving increments are nonpositive, so the full generator is at most the finite-channel generator. At a global minimum they are nonnegative, so the reverse inequality holds. These signs include every large mark and the original small-mark component.

The stated classical assumptions justify the stable integral at the extrema. In the free-coordinate formulation, the relevant small-mark direction is \((-tw,w)\); if one starts from the original classical kinetic field, this direction keeps the original position fixed and uses its \(C^2_v\) regularity. No separate absolute first-increment estimate away from extrema is claimed.

At almost every differentiability time of the attained maximum and minimum, their derivatives agree with the time derivative of an active extremizer. Applying the backward equation therefore gives exactly
\[
 O'\ge a(O-\delta)-2E.
\]
For an essential source representative, the stated continuous-extremal repair is sufficient: first pass the upper/lower extremal operator inequalities from almost every phase to every phase, then use the universal extremum bounds. The proof need not assume the original measurable row equation holds at a particular exceptional maximizer.

## 3. Integrated inequalities

Multiplication by \(e^{-S}\), \(S' = a\), gives the displayed future estimate without a missing endpoint. Since
\[
 \int_0^t e^{-S(s)}a(s)\,ds=1-e^{-S(t)},
\]
the near-unit oscillation assumptions yield the stated lower bound on the weighted fiber oscillation.

For the clipped deficit, write
\[
 1-\min(\delta,1)=(1-\delta)+(\delta-1)_+.
\]
The first term costs at most \(2\eta+2\int e^{-S}E\), and the second at most \(\eta\int e^{-S}a\le\eta\). This proves the precise \(3\eta\) coefficient.

If \(\delta\le\delta_0<1\), the sharper inequality has
\[
 (1-\delta_0)(1-e^{-S})\le2\eta+2\int e^{-S}E.
\]
For zero source and \(2\eta/(1-\delta_0)\le1/2\), the elementary bound
\(-\log(1-x)\le2x\) gives \(S\le4\eta/(1-\delta_0)\), and the displayed lifetime follows from the exact \(S(t)\).

## 4. Scope

This is a genuine future restriction for a solution on the whole stated periodic interval. It is not a consequence of an instantaneous prescribed material jet. The uncontrolled term is the supremum of velocity-fiber oscillation; an actual occupation average cannot replace it without a new argument. The note correctly retains that gap and makes no unrestricted Hölder or counterexample claim.
