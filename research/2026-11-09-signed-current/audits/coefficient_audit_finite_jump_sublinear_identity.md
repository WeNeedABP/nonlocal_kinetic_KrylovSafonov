# Audit of the same-mark sublinear overlap identity

Date: 2026-11-09 UTC. Reviewer: /root/coefficient_potential.

Reviewed source:
`notes/finite_jump_sublinear_overlap_linear_label_identity.md` (FJL),
Git blob `7b4cfd3d0219ede91650e08e6b8a9e1a28367142`.

Verdict: **NO_GAP_FOUND in the stated same-mark auxiliary identity,
global sign, and retained weighted correction.** This is a written
mathematical review, not formal verification or a target resolution.

## Reconstruction

1. I differentiated the monomial directly. With
   \(x_i=P_i'/P_i\), \(r=\prod x_i^{a_i}\), and
   \(c=\sum a_iq_i\), the weighted gradient remainder is
   \(R[\sum a_iq_i r/x_i+\sum a_i(q_i-c)x_i-(2-p)c]\).
   The constant and linear terms in FJL6 cancel exactly. Under
   \(p\Lambda<\lambda\), both coefficient families multiplying
   \(H(s)=e^s-1-s\) are nonnegative. The coercive coefficient in
   FJL7 is therefore valid for arbitrary positive ratios, not just
   ratios near one.
2. The ordinary overlap remainder equals
   \(R[1-p+\sum a_ix_i-r]\). Subtracting it from
   \(R\sum a_i(x_i-1-\log x_i)\) leaves
   \(R[e^{\sum a_i\log x_i}-1-\sum a_i\log x_i]\ge0\).
   This verifies the direction and constant of FJL9.
3. For \(J_e f=(f_++f_--2f)/2\), I reconstructed
   \(L_\eta'=J_{\rm phys}+\int N_iR_{ij}J_eP_j\).
   Self-adjointness gives
   \(J_{\rm phys}=\int N_iJ_e(R_i(P))\). Their difference is
   exactly one half of the sum over both receiving signs, as in
   FJL12. Likewise \(E_\eta'\) is one half of the sum of the
   concavity remainders because \(\int J_eR=0\). There is no
   missing factor two in FJL14.
4. With a fixed output weight, moving \(J_e\) onto \(\omega R_i\)
   yields
   \(J_e(\omega R_i)=\omega J_eR_i+
   \frac12\sum_\pm(\omega_\pm-\omega)R_{i,\pm}\).
   This is precisely FJL15. Its second line has no general sign;
   a local bounded logarithmic derivative of the weight does not
   by itself control the full stable tail.

## Scope checks

The source explicitly requires legal integrals before using
self-adjointness and differentiation. The full-space sublinear
overlap need not be integrable without its own tail hypotheses.
The pointwise logarithmic sign is independent of that issue.

The physical mark label is retained at the source. The derivative in
FJL12 is the SAME auxiliary mark acting on both colored populations
and their coefficient labels. Summing different labels against an
infinite stable mark measure does not construct a bounded common
potential. The stated factorized-row exception is valid because one
fixed label then serves all marks; it is a proper-class auxiliary
statement, not a target assumption. Kinetic transport and a full
common-flow alignment remain open.

## Provenance

The reviewer independently derived the pointwise logarithmic rewrite
in parallel with the source author and communicated it before this
review. This is disclosed: it is not an independent discovery audit
of that portion. The same-mark derivative factors, full weighted
correction, integrability scope, and mark-label distinction were
checked from the frozen source above.
