# Scoped audit: paid minimum-height power normalization

Date: 22 November 2026. Reviewer: `/root/contact_envelope`.

Complete source reviewed:
`../notes/communication_paid_minimum_height_power_normalization.md`,
current **67941506ad59cfb7fd2e9dd5cdd4c475f34f5911**.
Predecessor **495eaea8f3086a97faa65747276f54a6350ebd52** was read in
full; the exact one-sentence clarification was subsequently inspected.

Verdict: **NO_GAP_FOUND** in the fixed-stage normalization and its
actual source/parameter bookkeeping. No bad-headroom localization
or full current closure follows.

## 1. Minimum and variation

At the fixed classical stage, the below-H minimizers remain in one
compact set and the time derivatives are bounded. The minimum is
Lipschitz. At almost every time all minimizing representatives have
the same time derivative m_i'. Spatial gradients vanish there and
every paired velocity increment is nonnegative. Hence
L_q f_i>=a J_i and the exact source gives
m_i'+(a+delta)J_i<=C(t). The first-crossing argument ensures that the
minimum never reaches the exterior plateau under B+A_T<H.

Its nonnegativity and m_i'<=C(t) give the two signs and total variation
in M4. This audit retains the actual finite classical stage; no
unproved smoothness of a limiting minimum is used.

## 2. Posterior and root identities

The normalization is multiplication of each source weight by the
time-only scalar b_i^(-k). The observed density, its backprojected
Euler test and the corresponding joint numerator transform exactly
as in M6. Conditional source and output probabilities are unchanged.
All spatial log scores are unchanged. Unnormalized Euler-weighted
moments scale with E, whereas E-normalized moments do not change.
The current version states that distinction literally.

For fixed c=kp, differentiating Fhat=F/(b_0b_1) gives the plus sign
in M7. Only negative minimum variation is adverse. Since Ehat<=M,
M8 follows with the denominator H-B_T and the numerator
2A_T+m_0(0)+m_1(0). If c varied there would be another term;
the source explicitly excludes that omission.

## 3. Direct original-generator check

Differentiating the true time-dependent quotient yields
A uhat_i=[-A f_i+m_i' uhat_i]/(H-m_i).
This verifies M9, including the sign of m_i'. Applying the convex
power chain retains its complete receiving birth and gives exactly
the two adverse terms in M10.

The colored source Holder step uses p-1/k>=0 because c=kp>=1.
It gives M11 with the actual normalized entropy. The term with
(m_i')_- is exactly relative to Ehat, giving M12. Rooting and adding
the two minimum-variation budgets gives the stated total
[4A_T+m_0(0)+m_1(0)]/(H-B_T), not a smaller unpaid coefficient.

Receiver ratios are unchanged at an active source; their true upper
bound becomes 1/uhat_i because max u_i=b_i. This retains the actual
cap constraint while changing none of the row or dynamics.

## 4. Fine geometry and scope

The active sets remain the same. The exact scalar identity M6 transfers
the existing fine-face inequality with the explicitly retained factor
(b_0b_1)^(-c). Its observation-width exponent is unchanged. This does
not place the Euler source measure near a global maximum: the
competition between observation localization and power concentration
is still a real condition, correctly left unresolved.

The source credits GMT/MTP for the established minimum-envelope
principle. I independently checked its classical form above; I do
not claim a new theorem about minimum envelopes. The additional
same-posterior normalization is the audited interface.

This review was saved as a GitHub blob during the execution outage.
No local-save success or branch/ref mutation is claimed.
