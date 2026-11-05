# Whole-proof audit of amplitude-averaged vertical injection

Date: 2026-10-26. Reviewer: `/root/fresh_target_attack`.

Candidate read in full: `amplitude_averaged_vertical_injection_20261026.md`,
frozen Git blob `700c1ccc00840737c4e2656852ab6e8de2bd6772`.
Verdict: **NO_GAP_FOUND** for AVI1--6's stated fixed-prior theorem and
specified disclosure correction. No global entropy closure is implied.

## Inputs and provenance

The full FPV source was read and reconstructed, including its joint
single-h scaling, anisotropic covariance bracketing, and random
condition-number moment estimate. The complete GSC source was read,
including the distinction between the nonanticipating disclosure
filtration and conditioning on the entire actual clock. TCG had been
read completely during the GCL investigation and its exact covariance
and leverage definitions were retained here.

The reviewer did not supply the log-amplitude telescope or the
posterior-operator inequality. The reviewer had separately pointed out
the copied-future lower-boundary covariance seam; that earlier
discussion is not a proof of AVI's quantitative estimate.

## Reconstruction

1. For a positive covariance C and vertical Schur complement A,
   `E_v<=C/A` follows exactly from
   `e_v^T C^(-1)e_v=1/A`. Hence
   `C+qE_v<=(1+q/A)C`. Gaussian garbling makes V decreasing in
   covariance order, so the injection loss is bounded ABOVE by the
   full-amplitude loss with factor `1+q/A`; the direction in AVI2.2 is
   correct.

2. Set `g(u)=V(e^u C)`, `d=log(1+y)` and
   `W=log(a_1/a_0)`. For d<=W the two overlapping translated integrals
   cancel, leaving intervals of length d at the ends. Monotonicity
   bounds their difference by `d[g(u_0)-g(u_1+d)]`. For d>=W the
   original interval has length W and the same endpoint bound applies.
   This gives exactly `min(log(1+y),W)`, with its necessary O(y)
   behavior at zero. No pointwise covariance-derivative estimate is
   inserted.

3. Under `q=A_h y`, the mark measure is
   `A_h^(-alpha)y^(-1-alpha)dy`. The single-h JOINT scaling of C_h
   and A_h changes `dh A_h^(-alpha)` to
   `(dh/h)A_1^(-alpha)`. Tonelli applies to the nonnegative loss.
   Reusing one C_1 in this expectation/integration requires only those
   single-h marginal laws; it does not identify the actual covariance
   process across different h values.

4. For fixed C_1 with eigenvalues m,M, bracket its anisotropic
   congruence between `m H_h` and `M H_h`, where
   `H_h=diag(h^(2+1/alpha),h^(1/alpha))`. Enlarging h by
   `[(a_1/a_0)(1+y)M/m]^alpha` dominates the larger amplitude in
   both coordinates. The resulting bounded monotone variance telescope
   has total at most
   `alpha B log[(a_1/a_0)(1+y)M/m]`. The prior and label remain fixed
   while h varies, as required. Near y=0 the remaining integrand is
   bounded by `C y^(-alpha)(1+log(M/m))`; near infinity it is bounded
   by `C y^(-1-alpha)(1+log y+log(M/m))`. Both are integrable.

5. The required random factor has finite expectation. Two separated
   future-clock intervals give lower bounds on m and A_1 by a
   constant times the minimum of two independent stable masses. Their
   negative moments of every order follow by the Laplace integral.
   Also M<=2S_1, with positive moments below alpha. Cauchy--Schwarz
   and a positive exponent less than alpha/2 control the logarithmic
   condition number. This checks the complete use of FPV5, including
   its correlation with A_1^(-alpha).

6. On the latent L2 space, the coarser Gaussian observation is a
   Markov garbling of the finer one. Thus
   `0<=A_C^*A_C-A_D^*A_D<=I`. For the positive contraction T equal
   to this difference, `T^2<=T`; applying it to L proves AVI4.1.
   Constants are annihilated, so its quadratic form is exactly the
   centered variance loss. Extra latent information beyond Z does not
   affect the argument: the observation operator is defined on the
   full latent prior.

7. For the SPECIFIED expression AVI5.1, joint Cauchy--Schwarz gives
   first squared factor at most
   `H log(a_1/a_0) integral nu(dq) E J_q^2`, bounded by
   `H log(a_1/a_0) Gamma_P(f)` through GSC's exact variance
   decomposition. AVI4 and AVI1 bound the second squared factor by
   `C Var_P(f)`. The sign of the operator difference is irrelevant
   after taking the absolute value. The q dependence of J_q does not
   change the fixed prior or reference label used in the second factor.
   This proves AVI5.2. For labels in [0,1], variance is at most 1/4,
   and a second time Cauchy--Schwarz proves AVI5.3. The quadratic
   label-disclosure remainder in this same posterior quadratic
   functional is bounded by `E|A_C J_q|^2<=E J_q^2`, giving the
   stated `C H` times original-energy bound.

## Scope

The amplitude average is part of an auxiliary observation functional;
it does not change the original kernel. The copied future clock is
independent external randomness, so its initial disclosure does not
destroy the actual Poisson compensator. Nevertheless AVI does not
derive all covariance entrance/removal seams, the full colored entropy
evolution, or a reduction of the current interpolated spatial prior to
the fixed physical pre-jump prior. Those remaining obligations are
expressly retained. The theorem therefore pays the exact first-order
expression AVI5.1 and its quadratic remainder, and nothing larger
without a further identity.
