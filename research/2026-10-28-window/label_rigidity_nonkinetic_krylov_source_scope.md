# Source check: nonkinetic Krylov estimates do not supply the missing trace here

Date: 2026-10-28. Author: `/root/label_rigidity`.
Status: parked source probe; no new estimate claimed.

Motivation: the actual all-order velocity-slab bound gives only a positive
power, not a velocity density. A stronger general velocity occupation
estimate might help the pair-crossing/rank route. Two plausible primary
sources were checked to prevent importing a theorem with a narrower
coefficient class.

* V. P. Kurenok, *On solutions of equations with measurable coefficients
  driven by alpha-stable processes*, DOI 10.1080/17442508.2019.1687704,
  [author-hosted full paper](https://bpb-us-w2.wpmucdn.com/sites.wustl.edu/dist/a/1576/files/2019/12/KurenokStochastics.pdf),
  equations (1), (5), (7), and (9), printed pp. 1--3. The one-dimensional
  equation uses a scalar multiplier of one symmetric stable driving
  process, with order 1<alpha<2. Its generator is a scalar state/time
  coefficient times the fixed stable operator, plus bounded drift. Thus
  its merely measurable coefficients do not mean an arbitrary measurable
  dependence of the jump multiplier on radius. It cannot be applied to
  the unrestricted predictable radial kernels in the saved target.

* Hui Yu, *W^(sigma,epsilon)-estimates for nonlocal elliptic equations*,
  [arXiv:1601.05882v1](https://arxiv.org/pdf/1601.05882), Definition 2.3
  and the accompanying discussion, printed pp. 4--5. The kernel class is
  (2-sigma)<Ay,y>/|y|^(n+sigma+2), with a uniformly elliptic matrix A.
  The quoted Guillen--Schwab ABP estimate therefore concerns a restricted
  angularly homogeneous class, not arbitrary increment-even radial
  dependence. The introduction explicitly distinguishes the general
  nonlocal maximum estimate involving the supremum of the source from
  the stronger source-norm estimate for this restricted class.

These are scope checks of the displayed primary results, not a claim
that no later or different general theorem exists. Neither provides the
unpaid conditional crossing-time absolute continuity or rank Lusin-N
property. The audited PFA fractional estimate and the explicit RTB trace
criterion remain the applicable actual-law statements in this branch.
