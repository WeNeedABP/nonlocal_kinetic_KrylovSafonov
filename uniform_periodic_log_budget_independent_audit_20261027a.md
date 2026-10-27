# Independent reconstruction of the uniform-prior logarithmic passive budget

Date: 2026-10-27. Reviewer: /root/near_local_audit.
Candidate: uniform_periodic_logarithmic_passive_budget_20261027a.md,
frozen hash 0d08e9ffa64c863b78fb876172272f80c0609961.

Verdict: NO_GAP_FOUND in UPL1--7 within the exact Haar spatial prior,
constant initial velocity, and stated canonical directional-map class.
I read the complete proof and the complete exact SCM source,
stable_kinetic_covariance_inverse_moments_20261026b.md,
7f24f574abc657cc00cd179d038bf82a651df40f. HCB and PIP were derived
and checked by this reviewer before this independent UPL review.

## Load-bearing calculations reconstructed

1. With Y uniform on the torus and V=0, the Gaussian Schur statistic
   S=O_x+M O_v has uniform spatial density and is independent of the
   velocity observation noise. Its posterior color is exactly
   m=P_(aB)F. The posterior error is therefore
   E_B=V-||P_(aB)(F-mean F)||_2^2. The constant observation density
   is essential; it has not been inferred for a general actual law.

2. The scalar bi-Lipschitz change of variables gives the Gaussian
   density envelope with lower derivative ell and upper size L.
   Conditional Cauchy--Schwarz yields
   ||c_j||_2<=g_q(j)sqrt(E_B). Evenness in j turns the original
   factor 2 c_j Delta m into c_j delta^2 m, retaining exact small-jump
   second-order cancellation. The negative square term and this
   centered covariance term give UPL2.5 after the FULL q integral
   of the Gaussian envelope and the angular polar identity.

3. SCM's marginal kinetic scaling gives B_h=h^(2gamma)B and
   M_h=hM, gamma=1+1/sigma. Setting u=h^(2gamma),
   (sigma+1)/(2gamma)=sigma/2, so
   h^sigma dh=(2gamma)^(-1)u^(sigma/2-1)du exactly.
   Parseval then pays the first-difference quadratic term by
   C kappa^sigma V.

4. For an r_n-dyadic Fourier block, the centered difference multiplier
   is bounded by C min(kappa^2 2^(2j)|w|^2,1). Stable integration
   yields C kappa^sigma 2^(sigma j), with Gaussian damping
   exp(-c u 2^(2j)). Squaring and integrating against u^(sigma-1)
   produces the summable convolution kernel
   C[2^(j+k)/(2^(2j)+2^(2k))]^sigma.
   The additional b_0 u factor is harmless because every occupied
   nonconstant block has 2^(2j)>=b_0/4. This verifies the full
   weighted square-function estimate UPL4.2.

5. Cauchy--Schwarz has the exact complementary weight
   E_G(u)/[u(1+b_0u)]. Its Fourier scalar integral is at most
   C[1+log(r_n^2/b_0)], giving the logarithmic Fourier norm plus
   V log condition number. The Holder alternative uses the Gaussian
   increment identity for E_G and integrates
   min(1,A s^beta)/s on (0,1), with the stated inverse-beta factor
   BEFORE taking its square root.

6. The matrix identity
   M^T B^(-1)M=A^(-1)-C_vv^(-1)<=A^(-1)
   gives kappa^sigma<=a^(-sigma/2)||C^(-1)||^(sigma/2).
   Also B<=C_xx and B^(-1) is the upper-left block of C^(-1).
   SCM's finite robust-frame proof supplies every inverse moment;
   its stable trace bound supplies all logarithmic positive moments.
   Cauchy--Schwarz therefore pays the mixed covariance factors
   without assuming their independence or a finite first trace moment.

Finite Fourier truncations, the block estimate, Fatou and Tonelli
justify the stated full-quadrant absolute integrability whenever the
right side is finite. No current or horizon band is silently discarded.

## Scope

UPL is a positive prior-uniform-within-Haar benchmark:
the complete absolute budget is bounded by
C[V+sqrt(V L_log(F))]. A Holder color has inverse-square-root
exponent cost in this restricted prior class. This improves HCB's
general-prior inverse-exponent cost under a real additional prior
assumption.

PIP does not contradict it: PIP's rare-prior likelihood amplification
is absent under exact Haar spatial observation. Nor does UPL contradict
the periodic frozen obstructions, whose logarithmic color complexity
increases. Preservation or controlled replacement of the evolving
physical prior by Haar remains unproved, and no CSO overlap or target
resolution is inferred.
