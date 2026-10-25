# Arbitrary inverse-area powers for the simultaneous tail-map coupling

Date: 2026-10-25. Author: `/root/direct_regularization`. Status: complete auxiliary candidate, self-checked; separate review requested. This uses the explicit finite-cutoff simultaneous-jump construction TTC. It is a different joint law from MPA's single-coordinate jumps and does not assert projected occupation.

## TPA1. Inputs and notation

Use d=1, 0<sigma<2, and TTC's odd tail maps T_i with fixed derivative bounds 0<ell<=T_i'<=L. Their Gaussian mixture has clock intensity c_sigma q^(-1-sigma/2)dq, with the finite cutoff q>=a>0. Every event simultaneously updates all N velocities by T_i(sqrt(q)G_i), with independent Gaussian marks and maps frozen at the pre-event state. The maps may depend on the whole pre-event configuration.

For one frozen nonconstant centered position vector X, set

    A=|X|^2>0,
    Q_X=I-(1/N)11^T-X X^T/A,
    Delta=A|Q_X V|^2,
    R_epsilon=(epsilon^2+Delta)^(1/2),
    Y_beta=R_epsilon^(-beta), beta>0.

Q_X is an orthogonal projection of rank N-2. The identity for Delta agrees exactly with MPA's A B-C^2. The area and its epsilon regularization remain invariant under physical free transport, so T Y_beta=0.

## TPA2. Heat interpolation controls every inverse power

During one frozen clock event of size q, TTC's independent heat-martingale interpolation M_i(s), 0<=s<=1, has diffusion coefficients satisfying

    ell sqrt(q)<=a_i(s)<=L sqrt(q).

Put D=diag(a_i^2). At every interpolation state, differentiation of Y_beta gives

    (1/2)tr(D D_V^2 Y_beta)
       <=-(beta/2) q A kappa_beta R_epsilon^(-beta-2),
    kappa_beta=ell^2(N-2)-(beta+2)L^2.               (TPA2.1)

Indeed the negative Hessian term has trace at least A ell^2 q(N-2), while the positive rank-one term is at most (beta+2)L^2 q A Delta/R_epsilon^2. No singular one-coordinate line estimate is used.

Choose N so that

    ell^2(N-2)>=2(beta+2)L^2.                       (TPA2.2)

Every individual scale-q averaged jump then decreases Y_beta. Also the martingale square identity and tr(Q_X D)<=N L^2 q give

    E R_epsilon(V+M(s))^2
                      <=R_epsilon(V)^2+A N L^2 q s.

Integrating TPA2.1 and applying Jensen to the negative power yields

    E Y_beta(V+M(1))-Y_beta(V)
      <=-(beta kappa_beta/2)q A
                   [R_epsilon(V)^2+A N L^2 q]^(-(beta+2)/2). (TPA2.3)

The maps and X are held fixed through this artificial interpolation. Physical positions do not move during the simultaneous jump; physical free flight occurs only between events.

## TPA3. Stable-clock integration and its cutoff condition

If

    R_epsilon^2/(A N)>=a,

retain the q annulus [R_epsilon^2/(A N),2 R_epsilon^2/(A N)] in the stable-clock integral. Every other q contributes nonpositively by TPA2.1. Substitution into TPA2.3 gives

    L_joint^a Y_beta
      <=-c_beta N^(sigma/2) A^(sigma/2)
                                R_epsilon^(-beta-sigma). (TPA3.1)

Here c_beta>0 depends on beta,sigma,ell,L but not on a,epsilon,N or the configuration, subject to TPA2.2 and N>=4. The factors follow directly from kappa_beta>=ell^2(N-2)/2, the annular q^{1-sigma/2} integral, and (1+2L^2)^(-(beta+2)/2).

In particular TPA3.1 is uniform on A<=b^2 whenever

    epsilon^2>=N a b^2.                             (TPA3.2)

At A=0, Delta is zero and remains zero through a velocity jump, so the generator is zero there; the weighted right side is also defined as zero. The theorem at A>0 does not assert a nonzero source at collapsed positions.

## TPA4. Actual finite-cutoff inverse-area estimate

Run TTC's actual finite-a process and fix 0<d_0<b. Stop at the first exit of A_t from (d_0^2,b^2), with cemetery value zero for positive tests. Start from any joint law supported in that open span region. Set epsilon^2=N a b^2. Then for every t>0,

    E[1_(t<tau)(N a b^2+Delta_t)^(-beta/2)]
                       <=C_beta d_0^(-beta)t^(-beta/sigma). (TPA4.1)

This holds for every beta>0 after choosing N as in TPA2.2. The expectation is unnormalized. Constants can depend on the fixed structural N, but not on the cutoff or initial area.

For finite a and epsilon>0 the test is bounded, the event rate is finite, and its between-event transport derivative is zero. Killing on the continuous spatial-span exit only decreases it. TPA3.1 therefore gives the scalar distributional inequality

    y'<=-c_beta N^(sigma/2)d_0^sigma y^(1+sigma/beta),

by Jensen on the surviving subprobability law. Its scalar comparison proves TPA4.1, exactly as in MPA3; downward killing jumps cause no difficulty.

The regularization N a b^2 must be retained at finite a. Its removal would contradict the positive no-jump probability for an initially collinear configuration. No infinite-activity rough-state construction or limit is asserted by this theorem.

## Exact relationship to other results

MPA's p<1 restriction is intrinsic to its integrable negative-part estimate for independent single-coordinate jumps. TPA instead uses a simultaneous full-rank Gaussian interpolation in the N-2 residual directions, and therefore permits arbitrary beta. There is no contradiction between the two theorems.

If TTC's additional own-state assumptions hold, the paths are conditionally iid given the common clock, so TTC6's Jensen direction for marginal cluster probabilities remains available for this construction. However the inverse-area estimate above still has a spatial-span weight and does not bound all particles' spatial cluster probability at the density scaling. Removing that gap remains necessary for projected occupation or the target Holder theorem.

## TPA5. Actual linear-baseline approximants remove the regularization loss

Apply the actual LTB process from `linear_tail_baseline_bridge_20261025b.md`. At q<a its linear tail map has derivative b in [ell,L], and at q>=a its original map has the same derivative bounds. Thus TPA2 is valid at every q>0. Retaining the complete annulus in TPA3 proves, for every epsilon>0 with no relation to a,

    Ltilde_joint^a R_epsilon^(-beta)
       <=-c_beta N^(sigma/2) A^(sigma/2)
                                      R_epsilon^(-beta-sigma). (TPA5.1)

Fix the same open span interval (d_0^2,b_0^2) and kill on its first exit. The proof of TPA4 now applies at every epsilon>0. Bounded tests have integrable small-clock second differences because sigma<2; localization in velocity and the monotone nonnegative storage argument justify the actual LTB Dynkin calculation. Killing decreases the positive test, and physical transport leaves it constant before exit. Consequently monotone convergence epsilon->0 gives

    E[1_(t<tau) Delta_t^(-beta/2)]
                         <=C_beta d_0^(-beta)t^(-beta/sigma), (TPA5.2)

uniformly in the LTB approximation parameter a and the initial joint law supported in the open span interval. Infinite values at Delta=0 are interpreted in the nonnegative extended sense; the estimate implies their surviving probability is zero at each positive time. This is a statement about the explicitly constructed baseline approximants. It does not require a limiting rough-state process, and still requires d_0>0.

