# Independent audit of the spatial color continuity current

Date: 2026-10-26. Reviewer: `/root/fresh_target_attack`.

Candidate read in full: `spatial_color_continuity_current_20261026.md`,
frozen Git blob `0d690f820e8066b6467035ce38207542d83a888a`.
Verdict: **NO_GAP_FOUND**, with the scope and chain-rule qualifications
stated in the candidate. This is an auxiliary identity and partial
current bound, not a proof of spatial mixing or of the target theorem.

## Inputs and provenance

The reviewer previously read and audited the full revised OCS source,
`original_color_spatial_smoothing_20261026.md`, blob
`ca2f405f463a79a1a3baffe4ecb7025e8e4f5184`, together with its LCO,
LFD/SOR, and RV dependencies. OCS was reread during this audit. The
complete SIC source had also been read. SCC1--5 were checked afresh.

The reviewer had suggested studying the pure spatial observation and
had independently written its continuity-current identity in working
notes before seeing this candidate. Consequently this is an independent
whole-proof check, but not a wholly independent discovery of SCC1--2.
The intrinsic/mean-velocity decomposition and its quantitative estimate
were not supplied by this reviewer.

## Checks

1. **Continuity sign and posterior differentiation.** For the backward
   dynamics `dX=-V dr`, testing against a compactly supported smooth
   function gives `eta_r=partial_x j` and `xi_r=partial_x k`. Vertical
   jumps do not contribute. Differentiating `integral q^2/p` gives
   `integral 2 beta partial_x k_l-beta^2 partial_x j_l`, hence precisely
   SCC2.1 with its minus sign. With bounded velocities, the Gaussian
   derivatives and finite mass give the required integrable time and
   space bounds. The first derivatives of the perspective are bounded
   on `0<=q<=p`; spatial cutoffs are therefore legitimate. The more
   general integrable case is explicitly conditional on the stated
   chain-rule hypotheses.

2. **Disintegration without density assumptions.** At each original
   position, `E[LV|X]=c+a beta`. Conditioning this equality through the
   Gaussian channel yields
   `k_l-beta_l j_l=g_l*(c eta)+p Cov(a,beta|Y)`.
   Original position measures may be singular. Conditional
   Cauchy--Schwarz gives `c^2<=R^2 Var(L|X)` because `|V|<=R`.

3. **Gaussian score estimate.** Let `S=(X-Y)/l^2`. The derivative of the
   posterior is `beta_l'=Cov(L,S|Y)`. Thus
   `|beta_l'|^2<=Var(L|Y) E[S^2|Y]<=E[S^2|Y]/4`.
   Integrating against `p` gives at most `eta(1)/(4l^2)`, since the
   unconditional score is `-G/l`. No bound on a pointwise posterior
   spatial variance, and no moment assumption on the original `X`,
   is used. Conditional Jensen gives
   `integral (g_l*(c eta))^2/p<=integral c^2 d eta`.
   The factor two in SCC2.1 then gives exactly
   `(R/l) sqrt(E_x)`. These estimates remain valid for the alive
   subprobability, whose mass is at most one.

4. **Original energy budget and scale.** OCS4 predicts the binary label
   on alive samples using the full receiving-ball average of the actual
   solution. Integrating its risk over the fixed interval gives
   `integral_I E_x<=C delta`. Time Cauchy--Schwarz therefore gives
   `C R sqrt(H delta)/l`. Dividing by the OCS lower-bound scale `l`
   gives `C delta^(1/2-2a)` for `l=delta^a`, which tends to zero exactly
   for the stated range `a<1/4`. This controls only the intrinsic term.

5. **Own-exit and cemetery bookkeeping.** Removal of alive mass adds
   `beta_l^2 g_l*e-2 beta_l g_l*e_L`. The label-1 cemetery second
   moment increases by `e_L(1)`, while the label-0 cemetery contributes
   zero. Their sum is
   `beta_l^2 g_l*(e-e_L)+(1-beta_l)^2 g_l*e_L`, which is nonnegative
   and bounded by total exit mass. The candidate correctly limits this
   displayed differential formula to a chain-rule setting and treats
   exit atoms using a finite perspective increment or regularization.
   Monotonicity at an atom also follows directly from information:
   revealing the exited label and retaining the alive observation is a
   refinement of the pre-removal experiment; the latter can be
   reconstructed by sampling the exiting observation conditionally on
   its revealed label. No smallness of exit mass follows from the
   solution gap, and none is asserted.

6. **Residual term and side information.** SCC5.1 is exactly the second
   term in the decomposition, and remains unpaid. For SCC5.2, condition
   first on `(Y,V)` to write the covariance as
   `Cov(E[L|Y,V],V|Y)` and apply Cauchy--Schwarz with
   `Var(V|Y)<=R^2`. This is an exact finite conditional-expectation
   inequality. The text does not identify the remaining rough kernel
   with an information-decreasing reset, and does not claim that
   vertical seam invariance establishes spatial observability.

## Scope

The positive conclusion is a seam-free pure-spatial continuity identity
and an `O(sqrt(delta)/l)` integrated bound for its intrinsic
color--velocity covariance. The spatial mean-velocity/color covariance
and local exit contributions remain explicit. In particular, SCC does
not supply an upper bound on OCS's spatial smoothing loss or the actual
unsmoothed overlap required by RV6.
