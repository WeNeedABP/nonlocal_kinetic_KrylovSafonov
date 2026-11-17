# Independent scope audit of AFI27 version 1

Date: 2026-11-17 UTC. Auditor: `/root/alternative_route`.
Target: `notes/joint_current_gaussian_ambiguity_fisher_interpolation.md`.
Frozen target blob: `33bb6c600413908b6c9309a34a7afc7cbd3fc0ea`.
Outcome: **NO_GAP_FOUND in the stated Gaussian auxiliary scope.**

I reconstructed all identities, the interpolation constant, the sharpness
example, and the retained scalar-current terms. This is an independent
audit of AFI, not a claim that its local refinement closes the native
nonlocal theorem.

1. From `log h_q=q log P_0+q log P_1+(1-2q)log P`, substituting the
   exact mixture log-Hessian gives the two coefficients in AFI2 and
   the negative `(2q-1)U d d^T` correction. The coefficients are
   nonnegative and sum to one for exactly the declared q interval.

2. Cutoff integration by parts gives AFI3 with the displayed factor,
   including arbitrary constant positive-semidefinite K. Integrability
   does not require latent moments: the score of h_q is a bounded
   combination of the two colored Gaussian scores, h_q<=sqrt(P_0P_1),
   and MHD9's conditional Gaussian mixed-moment bound controls all the
   weighted squares on a positive covariance floor. At q=1,
   `b U |d|_K^2=P|grad u|_K^2` verifies AFI4 exactly.

3. Differentiating U^q twice gives
   `-(U^q)''=q U^(q-2)[(1-q)+(4q-2)U]`. Multiplication by
   `P|grad u|_K^2=P U^2|d|_K^2` proves AFI5. The ratio of the
   correction in AFI3 to this heat integrand is maximized at U=1/4
   when q<1 and equals `(2q-1)/(2q)`; at q=1 the ratio is identically
   1/2. Thus AFI6's constant and both endpoints are correct.

4. For balanced atoms at +/-a with unit Gaussian variance, each colored
   log-Hessian is exactly -1. AFI2--3 are equalities and d=2a is
   constant. After dividing the nonzero correction by the nonzero heat
   and sending a to zero, dominated convergence gives the stated sharp
   ratio. At q=1 and a>0 the correction is strictly positive, so the
   standalone bound `G_b<=kappa B` is indeed false.

5. Substitution into LAP18 gives exactly AFI7. Its negative Fisher
   coefficient can change sign at large contrast, and the separate
   coefficient-gradient term remains. The target explicitly retains
   both facts, as well as every nonlocal reduction/source obligation.

No repair is requested. AFI is a useful exact refinement of LAP's score
ledger, with an explicit heat cost and a sharp interpolation constant.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
