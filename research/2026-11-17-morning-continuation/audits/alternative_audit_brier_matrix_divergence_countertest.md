# Independent scope audit of BMD27 version 1

Date: 2026-11-17 UTC. Auditor: `/root/alternative_route`.
Target: `notes/joint_current_brier_matrix_divergence_and_score_countertest.md`.
Frozen target blob: `ad21732cb341a66153401a9793230ac64c037db4`.
Outcome: **NO_GAP_FOUND at its auxiliary identity and integrated static scope.**

I read the full target and reconstructed the matrix coefficient-gradient
cancellation, the beta-overlap limit, and the coefficient-linear uniqueness.
I had independently derived the same scalar positive potential during the
general-risk calculation in AHD; this audit checks BMD's actual frozen
matrix statement and its additional integrated countertest.

1. `N_0u^2+N_1(1-u)^2=P U D_rev`, so positivity and the interval
   `[lambda B,Lambda B]` are immediate without changing the prior.
   Common heat of this expression gives the scalar coefficient term
   `4P U Delta' u'` and square coefficient `4D_rev-2A`. Polarization
   gives BMD3 and its ordered-index divergence with the stated factors.

2. Adding half that divergence to the exact physical Brier current
   cancels every derivative of Delta. The remaining terms are precisely
   `-2P U g Delta u' -P(A-2theta)u'^2`. Substituting
   `g=log(b)'-(1-2u)u'/U` changes the square to
   `3A-2D_rev-2theta`, agreeing with BMD6. The distinction between the
   total-density and ambiguity-density scores is essential and correct.

3. The two-Gaussian posterior and the b/B change of variables are exact.
   The extra factor `exp(-logit(u)^2/(2L^2))<=1` gives dominated
   convergence against the integrable Beta(1-h,h) density, including
   its fixed logarithmic moments. The moment identities are
   `E U=h(1-h)/2` and `E(Uu)=h(1-h)(2-h)/6`.
   They give exactly the two limits in BMD8 and the residual in BMD9.

4. At `(a_0,a_1,theta,h)=(1,100,1/8,9/10)`, the bracket is 34.275
   and h(1-h)=0.09, hence the positive limit is 3.08475. Since the
   Gaussian leverage remains one while L increases with fixed coefficient
   bounds, this disproves BMD10 for every finite structural remainder
   constant at this unrestricted-prior scope. It is an integrated test,
   not merely a pointwise jet. No actual positive-age or compact-core
   hypothesis has been claimed.

5. For a coefficient-linear potential `int[N_0F_0(u)+N_1F_1(u)]`, the
   common-heat cross terms force `cF_0'=u` and `cF_1'=-(1-u)` in order
   to cancel the physical coefficient gradients for arbitrary local jets.
   Integration leaves exactly `cM=M_B/2` plus heat-conserved coefficient
   masses. Requiring the pointwise coefficient-linear integrand to vanish
   on the pure-color faces removes those constants. Thus reducing the
   prefactor is not a repair of the same exact cancellation.

The positive potential's SFF fine/label bounds remain valid despite the
failed score completion. Every nonlocal remainder, true covariance face,
and moving label is explicitly kept outside the claimed identity. No
repair is requested, and no unrestricted target conclusion follows from
this audit.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
