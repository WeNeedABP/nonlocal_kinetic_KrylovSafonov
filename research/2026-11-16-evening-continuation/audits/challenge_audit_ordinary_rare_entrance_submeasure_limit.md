# Independent audit of the genuine ordinary rare-entrance submeasure

Date: 2026-11-17 UTC. Auditor: /root/challenge_geometry.
Candidate: HVE26 version 1, exact blob
b2c463536e2c4fe906ec761c9166c6babe292dff.
Intended candidate path:
notes/native_ordinary_rare_entrance_submeasure_limit.md.

Verdict: **NO_GAP_FOUND** in the stated actual marked-submeasure
weak limit and its high-survival branch. The finite-D optimized
affine-risk and ordinary damping conclusions are correctly NOT
inferred from this weak limit.

I read the complete frozen HVE text and the complete HVL26
dependency. I independently checked the stopped-core mechanism
of HVL while its author was deriving it; root supplies its separate
formal audit. This audit reconstructs HVE's additional count,
compensation, normalization and pushforward steps rather than
assuming the desired ordinary entrance law.

## 1. The selected count is globally rare under the actual law

The additional uniform mark only selects actual jumps. It does
not affect the subsequent process or its parent distribution.
On the compact velocity support of chi, the receiving variable
Du lies uniformly far away for u in the fixed nonzero annulus K.
The receiving density, including the D^d Jacobian, has order

    D^(d-2(d+sigma))=D^(-(d+2sigma)).

The ground denominator is uniformly bounded below on that parent
support. Therefore the accepted predictable intensity is bounded
by C D^(-P_*) under EVERY history. Outside the support it is zero.
This global predictable bound is stronger than a first-moment
statement conditioned on an initially chosen parent.

For v in that compact set and u in K,

    D^(P_*) D^d [g(Du)/g(v)]|Du-v|^(-d-sigma)
        -> [c_g/g(v)]|u|^(-2(d+sigma))

uniformly. The common bound on K is integrable. This verifies HVE1--2,
including the stable normalization and exponent.

## 2. Multiple counting is paid without independence

For the selected counting process N, the compensator identity gives

    E N<=C D^(-P_*).

Pathwise, N(N-1)=2 int N_(s-) dN_s. Compensation and the GLOBAL
intensity bound then imply

    E[N(N-1)]
       <=2 C D^(-P_*) int E N_(s-) ds
       <=C D^(-2P_*).

No independence of successive accepted events or of the parent
history is used. Since (N-1)_+<=N(N-1)/2, the counted terminal
measure E[N F] and the true event submeasure E[1_(N>=1)F] differ
by at most C||F||_infinity D^(-2P_*). This holds also for signed
bounded F, by taking its absolute value in the error bound.

After the auxiliary marks are integrated out, the event measure
is still a positive submeasure of the unchanged actual path law:
its conditional weight on each actual trajectory lies in [0,1].
The proof does not identify a counted measure of unbounded
multiplicity with a subprobability without paying this difference.

## 3. Exact compensation retains the actual parent and continuation

For the terminal phase test Phi(X_t/D,V_t/D), project the terminal
functional onto the receiving state at each selected jump and
use the actual Markov continuation. The marked compensation
formula gives exactly HVE5.

The pre-jump parent remains mu_s; it is not replaced by a fresh
eta receiver or a stationary law. The inner process starts from
(X_s,Du) and runs with the SAME complete natural generator.
It retains all later marks, including a return to the core.
At the deterministic compensator time, using V_s instead of
V_(s-) is harmless because a jump at that deterministic time
has zero probability; the predictable formulation is the
pre-jump one.

HVL applies uniformly for the compact nonzero u, compact actual
parent x and remaining ages in [t-b,t-a]. The scaled initial
position x/D tends to zero. Its limiting first-return clock has
no atom at any such terminal age, so terminal velocity
evaluation is legitimate under the path convergence. The same
uniform stopped-core estimates give uniformity on this compact
age interval; no zero-age limit is taken.

Combining that continuation limit with the uniform kernel scaling
and dominated convergence proves the counted limit. Multiplying
the HVE4 error by D^(P_*) makes it vanish, so the SAME limit holds
for the genuine event submeasure.

The coefficient

    A_chi(s)=E[chi(X_s,V_s)/g(V_s)]

belongs to the actual ordinary parent. It is bounded because
chi has compact state support and g is positive there.
The age dependence inside the receiver/clock expectation remains
inside the time integral. The more explicit nested expression
in the note removes any possible notational ambiguity.

## 4. Positive mass and the one-dimensional high branch

A nontrivial initial probability admits a compact continuous
chi with positive initial expectation. For this fixed smooth
actual process, stochastic continuity and bounded continuity of
chi/g preserve a positive expectation on some sufficiently short
positive time interval. Choosing [a,b] inside it gives a positive
integral of A_chi. A genuine annulus K has positive volume, so
the limiting rare-event mass is strictly positive and finite.

If the terminal test is supported away from zero in velocity,
the returned branch contributes zero. The remaining survival
probability is e^(-kappa_infty(t-s)), yielding HVE9 exactly.

In one dimension, x=(t-s)u with u!=0 has Jacobian |u| in the
time-to-position change of variables. Multiplication of the
receiver density |u|^(-2m) by 1/|u| gives

    c_g |u|^(-2m-1)
        A_chi(t-x/u)e^(-kappa_infty x/u)

on the stated domain. This is a density of the LIMIT measure.
The formula handles either sign of u through the absolute
Jacobian and the requirement x/u>0.

## 5. Exact scope and relation to the separate finite-D route

The note correctly stops at weak convergence of a rare actual
submeasure. An optimized conditional predictor can vary with
both D and the unscaled observation, so its risk cannot be
bounded below merely by passing an infimum through HVE7.
No finite-D density lower bound, posterior domination or
ordinary affine-damping estimate is claimed.

The separately written OAF26 candidate uses an explicit original
one-jump change of variables to obtain a finite-D phase minorant
in d=1. That is a different stronger local input for its particular
functional calibration; it is not silently supplied by HVE's
general-dimensional weak entrance theorem. This audit does not
use OAF as a premise.

The original law, full natural receiving tails, actual parent
chronology, selected-mark error and fixed future horizon are
preserved. There is no nondegenerate two-color communication
claim or Holder counterexample.

Final verdict: NO_GAP_FOUND in HVE26 v1 at the displayed weak
actual-submeasure scope. No correction is requested.

Storage: unattached GitHub blob during local execution-server failure.
Parent owns publication. Fixed deadline: 2026-11-17 05:39:07 UTC.
