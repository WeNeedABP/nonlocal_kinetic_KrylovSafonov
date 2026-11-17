# Independent audit of the birth-anchored Student conditional moments

Date: 2026-11-17 UTC. Auditor: `/root/joint_current`.
Candidate: BAM27 version 1,
`notes/audit_pressure_birth_anchored_student_conditional_moments.md`,
Git blob `411ff2a60d1f636cd59959d7b51bb281222bd43a`.

**Audit result: NO_GAP_FOUND in the written auxiliary theorem and its
stated conditional consequences.** This is a written independent review,
not formal verification or a resolution of the target problem.

## 1. Exact scope checked

The candidate permits an arbitrary finite original birth measure in
`(S,X_S,I)` and retains a genuine independent natural receiver
`eta_D(dv)`. It observes only `PX_t+epsilon Z_m`, except for original
records already explicitly observed. It uses deterministic current times
for each true birth record, or their stated birth-measurable positive
weights. Arbitrary weights depending on future trajectories are excluded.

The strict moment condition is `beta+p<D+2 sigma`, where `beta>m` is
the Student density exponent, not its tail margin. No source spatial
moment is imported into the main theorem.

## 2. Independent reconstruction

For a fixed birth record `a=(s,x,i)`, NML10 gives the uniform full-law
bound `E_a M^(beta+p)<=C`, with
`M=1+sup_(s<=r<=s+H)|V_r|`. The actual kinetic identity gives
`|P(X_t-x)|<=H M`; it does not assert that the projected process has
the lower-dimensional natural generator. Thus both the required mixed
moment and a structural tightness radius for the displacement are uniform
in the birth location and color.

I checked the two elementary comparisons directly. For `epsilon<=1`,

    epsilon^(beta-m) k_1(r)<=k_epsilon(r)
                                  <=epsilon^(-m) k_1(r).

The inequality `1+|r-d|^2<=2(1+|r|^2)(1+|d|^2)`, applied in both
directions, gives the reciprocal Student translation bounds. Combining
the upper comparison with the mixed moment bounds the moment numerator
at each record by `C epsilon^(-m) k_1(y-Px)`. Restricting the denominator
to the event of bounded displacement gives
`c epsilon^(beta-m) k_1(y-Px)`. This event has uniformly positive
probability before any posterior quotient is taken.

The same anchored factor is then integrated against the SAME original
color birth measure. Its integral is finite, strictly positive at every
output, and cancels in the quotient. This establishes the every-output
conditional moment bound `C epsilon^(-beta)`. In particular this step
does not condition the final observation on the hidden birth position.
Replacing the numerator by `M^p` leaves the same proof and strict moment
threshold. Conditional Lyapunov gives the stated lower-order powers
`epsilon^(-q beta/p_*)`.

The argument also handles birth disintegrations and finite positive
birth-measurable weights, because all comparisons precede mixing and
their constants are uniform. A zero-mass color is correctly excluded.

## 3. Native chronology and optional compact gate

I checked the exact NML10 range and product-start interpretation, the
NLA first-source receiver convention, and FPC's first-event product
disintegration and time-fiber mass argument against their full local
sources. The complete receiving tail is unchanged. The initial receiver
is independent of the birth record; no independence of the subsequent
trajectory from that record is asserted.

The optional compact gate uses the event at the ORIGINAL first source.
Continuity of `X` makes the spatial gate a sender restriction independent
of the fresh receiving velocity. A rejected first source is not replaced
by a later source. With the separately stated spatial-tail and per-color
mass hypotheses, the retained mass and product receiver conclusions
follow. This optional cohort is expressly different from the unrestricted
cohort in the main theorem, and the candidate requires that choice to be
used consistently.

## 4. Limits of this audit

The candidate supplies the missing conditional velocity-moment input to
PPC/PCM/PJD/PJF. It does not independently prove their covariance floors,
physical risk ledgers, or native decoder transfer. Those statements retain
their own hypotheses and positive elapsed-time buffers. No future-weighted
cohort, projected Markov identification, or zero-noise coarse face follows
from this audit. The remaining pressure/observation boundary obstruction
is unaffected.

Sources inspected: BAM27 v1 as hashed above; NML v2
`4e3c82f3e99140dcb5623cce6f500514d923e758`; NLA v2
`a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`; FPC
`df7c59b45683c4dee3b570780eceb1469e283adc`. The relevant NML and NLA
sources had already been read completely in this run; their precise
birth/moment sections were reread for this audit, and the complete FPC
source was reread.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
