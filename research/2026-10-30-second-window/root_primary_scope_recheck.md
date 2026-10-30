# Primary-source scope recheck during the active window

Date: 2026-10-30, approximately 21:03 UTC. Reviewer: `/root`.

Public retrieval recovered during this part of the run. Targeted searches
for kinetic nonlocal nondivergence estimates with measurable kernels
were followed by direct reads of the official primary sources below.
This is a scope check, not a claim of an exhaustive literature search.

- Zimo Hao and Xicheng Zhang, *Harnack estimates for nondivergence
  kinetic equations*, [arXiv:2609.15534](https://arxiv.org/abs/2609.15534).
  The official submission history displayed only v1, dated 14 September
  2026. Its stated operator has local second derivatives in velocity,
  uniformly elliptic measurable diffusion, and bounded lower-order
  coefficients. It does not state the present stable-jump theorem. The
  full local heat-rectangle reconstruction already saved in
  `age_hao_zhang_primary_rectangle_reconstruction.md` remains the relevant
  checked input; the actual clock and spatial-trace interfaces must still
  be supplied here.
- Yuzhe Zhu, *Stationary kinetic Krylov-Safonov estimates in space
  dimension one*, [arXiv:2608.31158v1](https://arxiv.org/html/2608.31158v1).
  The full short HTML proof was read. Its theorem concerns the stationary
  local equation v partial_x f=a partial_vv f in one space dimension.
  Away from zero velocity it uses ordinary parabolic estimates; near
  zero it propagates positivity by an explicit time-lifted barrier. This
  does not supply a time-dependent all-dimensional nonlocal estimate.

The inference used in this run is limited: neither of these two checked
statements closes the repository's unrestricted target. No conclusion
that an applicable theorem cannot exist elsewhere is drawn from the
search results.
