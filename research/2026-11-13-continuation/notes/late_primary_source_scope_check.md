# Late primary-source scope check for the current native reductions

Checked by /root on 2026-11-13, approximately 16:40--16:45 UTC.
Status: source-scope check only; no external theorem is imported as a solution.

1. Zimo Hao and Xicheng Zhang, *Harnack estimates for nondivergence kinetic equations*, arXiv:2609.15534v1:
   https://arxiv.org/html/2609.15534v1
   The introduction and Theorem 1.1 concern a LOCAL second-order velocity diffusion with bounded Borel measurable uniformly elliptic matrices and strong solutions. The displayed operator uses a:D_v^2. This is not the target's arbitrary increment-even stable jump kernel. The paper's proof has not been certified here, and no stable analogue of its kinetic Krylov estimate is assumed.

2. Amelie Loher, Connor Mooney and Clement Mouhot, *Doblin--Fourier cancellation and kinetic Aleksandrov estimates*, arXiv:2610.03083v2:
   https://arxiv.org/html/2610.03083v2
   The checked statement concerns local second-order kinetic equations. Its principal Fourier application has position-independent coefficients; the position-dependent application is autonomous and one-dimensional. These conclusions do not supply the full nonlocal target or the unpaid current for arbitrary measurable dependence on (t,x,v,w). Earlier repository Fourier analyses remain preserved.

3. Lukas Niebel, *A new proof of the transfer of regularity for kinetic equations*, arXiv:2605.13582v1:
   https://arxiv.org/html/2605.13582v1
   The introduction describes transfer estimates in Lebesgue/Sobolev-based spaces using velocity regularity and a kinetic transport bound in a specified negative velocity norm. HWT's signed pairing against fixed tests under the actual possibly singular occupation measure is not that hypothesis. No uniform occupation density or Lebesgue Sobolev bound for the projected field has been obtained, so no transfer theorem is invoked.

A separate check of general nonkinetic stable Krylov estimates returned the same narrower coefficient families already documented in
../2026-10-28-window/label_rigidity_nonkinetic_krylov_source_scope.md
(blob fbbedb74e0146fdeebee7b23a32ac3fbe49c9b0f).
The scalar stable-multiplier results are not arbitrary radial-kernel results. The inherited RLO construction,
../2026-11-03-evening/comm_real_line_nonkinetic_occupation_obstruction.md
(blob 26b7c0f7d7e7a2b22dad4939a4993b34905bcac7),
was reread in full: its real-line and buffered ballistic-coordinate singular-occupation statement explicitly prevents that generic shortcut. It does not assert a target counterexample or an actual X-time singularity.

The one-dimensional static spatial excursion/coarea probe was also checked against the existing OST source, blob c5797a8b33d7d6c8c57eddc1f406e256dc3e7277, by /root/current_bound. That bound is already established there. Its time-alignment cost, rather than a new proof of the static estimate, is the relevant issue for HWT.

This search is not an assertion that no other applicable theorem exists. It records the exact sources checked and why none closes the present native covariance or intermediate-age obligation.
