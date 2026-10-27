# Arbitrary signed joint couplings admit a slower uniform SCI truncation

Date: 2026-10-26. Author: `/root/clock_hessian/general_prior_passive`.
Provenance: the author derived the permanent-floor mixing argument; `/root/clock_hessian` independently identified the cross-coordinate truncation issue and proposed the small-mark Cauchy/large-mark Holder split. The author reconstructs and quantifies that split here. Inputs read fully: SWI `503c7a3cbdbb14f8e482ff176c6261210d97cf10`, GSC `06239f1ec8bbbaf13f406406fbb4ba9e8f989dea`, and LPE `ee9ca7e54ea8f694def8322f65bc3a2c68b5f50d`.
Status: proved conditional implementation theorem in every dimension. A global negative cost/coupling is still unproved. The slower rate below must not be replaced by the centered finite-band rate.

## AST1. Cost and arbitrary joint measure

Let d>=1, `0<sigma<2`, `0<beta<min(1,sigma)`, and `m=1+sigma`. Put `rho(Y,W)=|W|+|Y|^(1/m)`. Assume G is continuous, nonnegative, comparable to rho^beta, homogeneous of kinetic degree beta, and C1 in Y and C2 in W away from the joint origin, with continuous derivatives there. Hence on every fixed compact kinetic annulus its first velocity derivatives and velocity Hessian are bounded.

Let Pi be ANY joint Levy measure on pairs `(w_0,w_1)`, allowing null coordinates, whose nonzero-coordinate marginals are the even original densities K_i satisfying

    lambda |w|^(-d-sigma)<=K_i(w)<=Lambda |w|^(-d-sigma).

No joint central symmetry or small-mark rank alignment is assumed. Use the original coordinate compensation. All joint policies below are Borel kernels in their source parameters. The construction concerns the coupled difference test G(Y,W) and leaves Y'=-W unchanged.

## AST2. A global velocity Holder bound for the fixed cost

There is a finite constant C_G such that for all Y,W,a,

    |G(Y,W+a)-G(Y,W)|<=C_G |a|^beta.              (AST1)

To see this, let q=|a|. If rho(Y,W)<=2q, both radii are at most 3q and the upper comparison for G proves the claim. Otherwise every point on the velocity segment has radius at least rho(Y,W)/2. Homogeneity and the bounded normalized-sphere derivative give `|D_W G|<=C rho^(beta-1)` there. Integrating gives `C q rho(Y,W)^(beta-1)<=C' q^beta`, because beta<1. The zero increment case is immediate.

Likewise `|D_W G|<=C rho^(beta-1)` and `||D_W^2G||<=C rho^(beta-2)` away from zero. These are fixed-cost bounds, not regularity claims about the kernel or solution.

## AST3. Coordinate truncation and its exact marginal law

For eta>0 put `T_eta(w)=w 1_(|w|>eta)`. Push Pi forward by `(T_eta,T_eta)` and remove the resulting null-null mass. Denote this finite measure Pi_eta. Its mass is bounded by the sum of the two marginal tails, at most `C Lambda eta^(-sigma)`, and its nonzero-coordinate marginals are EXACTLY

    K_i(w)1_(|w|>eta)dw.                          (AST2)

Add common diagonal additive noise of density `lambda |w|^(-d-sigma)1_(|w|<=eta)`. Both resulting marginals are exactly the original SCI approximants: lambda below eta and K_i above it. The common microscopic noise has zero difference action.

Both complete finite marginal measures in (AST2) are even. Thus their coordinate-truncated first moments vanish and the finite actual action can be implemented by raw jumps. A different difference-jump truncation would require its drift correction; no evenness of the difference measure is inferred.

## AST4. The uniform local error, including cross-coordinate pairs

For eta<=rho/16 the difference of the full and truncated jump actions obeys

    |(J_Pi-J_(Pi_eta))G(Y,W)|
       <=C rho^(beta-sigma)
          [(eta/rho)^(1-sigma/2)+(eta/rho)^beta].                 (AST3)

The constant depends only on d,sigma,Lambda and the fixed cost bounds. In particular it is uniform over ALL admissible joint measures and their source dependence.

By scaling, it suffices to prove this on rho=1 with 0<eta<=1/16. Changing the compensation threshold from one to rho before scaling has zero effect: each change is a finite annular first moment of an even coordinate marginal. Set

    h=w_0-w_1, h_eta=T_eta(w_0)-T_eta(w_1),
    e_i=w_i 1_(|w_i|<=eta), e=e_0-e_1.

The difference integrand is exactly

    G(Y,W+h_eta+e)-G(Y,W+h_eta)-D_WG(Y,W) dot e.                  (AST4)

On A={max(|w_0|,|w_1|)<=1/8}, every intervening velocity argument stays in a fixed annulus around the prestate. The Hessian bound therefore controls (AST4) by

    C(|e_0|+|e_1|)(|w_0|+|w_1|).

Marginal second moments give `integral |e_i|^2 dPi<=C eta^(2-sigma)` and `integral_A |w_j|^2dPi<=C`. Cauchy--Schwarz for each of the four products yields

    integral_A |AST4|dPi<=C eta^(1-sigma/2).        (AST5)

This is the cross-coordinate term that a centered small-jump argument would miss.

On A^c the joint mass is at most C by the marginal tail bound. Since |e|<=2eta, (AST1) bounds the difference of the two G-values by C eta^beta; the prestate derivative term is at most C eta. As beta<1 and eta<=1, their integrated sum is at most C eta^beta. This proves (AST3). The argument requires no derivative of G at a receiving point near the joint origin: the global Holder estimate handles that region.

Both exponents `1-sigma/2` and beta are positive. Thus the error tends to zero uniformly on any positive difference annulus. No faster `eta^(2-sigma)` rate is asserted here for the arbitrary signed class. That faster rate was justified separately for a centrally aligned microscopic exterior plus a finite signed band; the present argument does not prove its failure outside that scope.

## AST5. Reserving a full common stable floor without losing a strict margin

Suppose a Borel full coupling policy Pi has a GLOBAL strict cost bound

    A_Pi G<=-c_* rho^(beta-sigma).                (AST6)

Define the reference coupling R to consist of common diagonal jumps of density `lambda |w|^(-d-sigma)` and independent one-coordinate residual jumps of densities `K_i-lambda |w|^(-d-sigma)`. It has the same two original marginals. On rho=1, the shared part contributes zero, small residual centered differences are bounded by a uniform Hessian times |w|^2, and large residual differences by `C(1+|w|^beta)`. Their stable integrals are finite. Transport is bounded on the normalized compact kinetic sphere as well. Rescaling gives

    A_R G<=C_R rho^(beta-sigma).                  (AST7)

Choose a fixed `0<delta<1` with `delta(c_*+C_R)<=c_*/2`, increasing C_R to be nonnegative if needed, and mix

    Pi_tilde=(1-delta)Pi+delta R.

Both exact marginals are preserved, and linearity INCLUDING the common transport gives

    A_(Pi_tilde)G<=(1-delta)(-c_*)rho^(beta-sigma)
                     +delta C_R rho^(beta-sigma)
                <=-(c_*/2)rho^(beta-sigma).        (AST8)

The mixed joint measure contains a common full stable floor `b=delta lambda>0`. Thus a permanent shared additive component costs only a fixed fraction of an already strict global margin; it is not an independent intensity added to the original marginals.

## AST6. Literal finite process, source interface, and conditional consequence

Apply AST3 to Pi_tilde and add the common lambda microscopic noise. Combine the diagonal b floor above eta with the corresponding part below eta into a FULL common stable component. The remaining common small noise has density `(lambda-b)|w|^(-d-sigma)1_(|w|<=eta)`. All remaining state-dependent pair proposals are finite, with a deterministic rate bound `C eta^(-sigma)`. Pad with null-null marks to one fixed rate.

A Borel finite probability kernel on Euclidean mark space admits a measurable sampling map from independent uniforms. One explicit construction enumerates unit half-open cubes, chooses their index by their cumulative kernel masses, and recursively chooses a dyadic subcube using its conditional masses. The resulting nested cube code determines the sampled point almost surely and gives a Borel map; zero-mass branches can be assigned arbitrarily. Thus the same finite interlacing recursion as SWI constructs the pair for arbitrary Borel base dependence. Its coordinate transition probabilities have the exact original SCI marginals, so its individual path laws remain the original ones.

The full b-stable component permits SWI's last-PROPOSED-event endpoint-density argument. Hence individual occupation absolute continuity, essential-source comparison, and exact exterior exit correction hold. Joint pair densities are neither needed nor asserted.

For every fixed `0<ell<R`, choose eta/ell sufficiently small. AST3 and (AST8) give

    A_eta G<=-(c_*/4)rho^(beta-sigma),
                                            ell<rho<R.           (AST9)

This verifies GSC's implementation hypothesis (GSC3), with a slower uniform error than its sufficient displayed example (GSC4). Therefore a global BOREL policy satisfying (AST6), together with the stated smooth homogeneous cost, would imply GSC's classical target-shaped estimate in that dimension. The order remains: fix ell, then choose the individual eta; no limiting rough pair process is invoked.

This theorem does not construct such a global negative policy. It removes a general signed-coupling implementation obstruction once that policy is known. The numerical/global angular margin and the unrestricted target remain unresolved.
