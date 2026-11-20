# The actual Stein increment current can be charged to remaining binary risk

Date: 2026-11-19. Author: `/root/regularisation_challenge`.

Status: auxiliary current estimate and exact single-bridge entropy ledger. The physical-lag sum and its spatial trace are not closed.

## B1. Precise antecedents

This combines two complete inherited estimates, rather than claiming their ingredients anew. ICE, `research/2026-10-30-second-window/clock_centered_increment_entropy_current.md`, blob `8559feb0e9ae4eb2651b2b6d3c0988cb68d5887a`, gives a sub-Gaussian bound on the component posterior mean of the ACTUAL current bridge increment. FPL, `research/2026-10-28-window/full_posterior_shannon_logarithmic_sharpening.md`, blob `4ae5439b1002d838a3bdda3de6b1d0026a988dc0`, gives the binary conditional covariance estimate with a linear-risk logarithm. Both were read completely and their relevant inequalities reconstructed.

WIC `f42941a059ff41fe78c6843cff2ccc7011efd449` and BCI `f92d8b20a945a33c87ddd6bd81293af7c472a5c7`, in the second-window directory, were also read completely. BCI subtracts information already visible in the observed position. It still charges H_pre-H_X+N. The formulation below instead concerns an immutable binary label and charges its CURRENT remaining risk under the complete observation, while retaining ICE's small-fraction gain. It is not an assertion for an arbitrary terminal Doob weight without its extra current.

## B2. Actual mixture on one Stein bridge

Fix a common clock mark q>0 and its permitted conditioning data. Let pi(dj) be a finite mixture of ACTUAL incoming histories of total mass M. Each history contains an immutable bit I(j) in {0,1}, an incoming phase point z_j, and its actual bounded even Gaussian tilt. At fraction s in (0,1], write the centered current increment as W_(j,s), with normalized density

    f_j(w/sqrt(Q_j s)) g_(Q_j s)(w),
    0<a_*<=f_j<=b_*<infinity,  c_*q<=Q_j<=C_*q.       (B1)

All histories and the bit remain fixed while the same bridge fraction varies. The one-time dilation law and the actual Stein bridge are the inherited SDK/actual-dilation construction; no independent future row is chosen.

For a fixed linear map L:R^d -> R^D and a positive Gaussian covariance S, observe

    O=z_j+L W_(j,s)+G_S.

Let p_i be its two bit densities, p=p_0+p_1, beta=p_1/p, and

    r=beta(1-beta),   R=int p r,   0<=R<=M/4,
    D_i=p_i E[W|O,I=i],  D=D_0+D_1,
    K=D_1-beta D.                                    (B2)

These currents contain only the CURRENT increment W. They do not contain incoming velocity or independent observation noise.

Set ell=||L^T S^(-1)L||. ICE4, applied to each history and then mixed, proves that

    F(j,O)=E[W|j,O],
    int exp(|F|^2/(C zeta)) dP(j,O)<=C_d M,
    zeta=q s min(1,q s ell).                          (B3)

Here P is the actual joint history/observation measure. The constants are uniform in incoming history, its phase shift, and its bit. The same proof works for a general deterministic L: the sufficient Gaussian statistic has precision L^T S^(-1)L. The zero map gives F=0 and K=0; a singular precision can be treated by its range or a positive regularization.

## B3. Remaining-risk covariance bound

The exact binary algebra is

    K=p r(m_1-m_0),  m_i=E[F|O,I=i].                  (B4)

Consequently

    int |K|^2/(p r) <= C zeta R log(eM/R).           (B5)

The right side is defined as zero when R=0. There is no constant mass debit in B5.

Here is a direct proof, also giving a short form of the inherited FPL estimate. Put

    A=1_(I=1)(1-beta(O))+1_(I=0) beta(O).

Then 0<=A<=1, int A=2R, and conditional Jensen in the two bit classes gives

    int p r|m_1-m_0|^2 <=2 int A|F|^2.              (B6)

For any nonnegative weight A<=1 with mass theta, the exponential moment in B3 implies

    int A|F|^2 <=C zeta theta log(C M/theta).         (B7)

Indeed normalize the underlying measure to a probability and use Jensen/relative entropy for the density A divided by its mean; its entropy is at most log(M/theta). B6–B7 prove B5. The proof retains the actual risk R, including a rare bit's mass; no conditional rare-cohort renormalization is made.

The analogous unweighted-current estimate is

    int |K|^2/p <=C zeta R_2 log(eM/R_2),
    R_2=int p r^2.                                  (B8)

Use the weight A r instead; its mass is 2R_2. One must not replace R_2 by R^2/M without a separate hypothesis: the inequality in that direction is false.

## B4. Exact decreasing-variance Shannon ledger

Now use one fraction family with

    S(s)=S_*+theta q(1-s) L L^T,
    S_*>0, theta>0.

Define the bounded convex binary entropy and directional Fisher quantity

    Cbin(s)=int p[beta log beta+(1-beta)log(1-beta)],
    F_L(s)=int p|L^T grad beta|^2/[beta(1-beta)].      (B9)

Thus -M log2<=Cbin<=0. The actual dilation marginal and the decreasing Gaussian observation give

    partial_s p_i=-(1/(2s))div(LD_i)
                         -(theta q/2)D^2:(L L^T p_i). (B10)

The Gaussian term is ANTI-HEAT. Quotient differentiation gives exactly

    Cbin'(s)=(1/(2s))int K dot L^T grad beta/r
                                +(theta q/2)F_L(s). (B11)

The positive Fisher sign is essential. Applying Young and B5 yields

    (theta q/4)F_L(s)
       <=Cbin'(s)+(C/theta) k(s) R(s)log(eM/R(s)),
    k(s)=min(1,q s ell(s))/s.                         (B12)

For the Brier risk, B10 similarly gives

    R'(s)=-(1/s)int K dot L^T grad beta
                          -theta q int p|L^T grad beta|^2,

and hence

    (theta q/2)int p|L^T grad beta|^2
       <=-R'(s)+(C/theta)k(s)R_2(s)log(eM/R_2(s)).    (B13)

All displayed identities can first be used on compact fraction intervals with positive density and entropy regularization. B3, the nonnegative Fisher terms, and bounded binary entropy provide the usual limiting formulation with the actual endpoint traces. No sign-definite entropy endpoint is discarded.

Writing ell_*=||L^T S_*^(-1)L||, Woodbury gives

    ell(s)=ell_*/[1+theta q(1-s)ell_*].

The inherited ICE/TEE calculation therefore pays all fractions:

    int_0^1 k(s)ds <=C_theta min(1,q ell_*).          (B14)

If R(s)<=R_*<=M/4 over this SAME bridge, monotonicity of x log(eM/x) yields

    (theta q/4)int_0^1 F_L(s)ds
       <=Cbin(1)-Cbin(0)
          +C_theta min(1,q ell_*) R_*log(eM/R_*).    (B15)

Alternatively B12 itself retains the exact variable risk and is stronger. This replaces ICE's H_history+mass charge by a remaining-risk charge in the immutable-bit setting; it does not remove the true anti-heat entropy edge.

## B5. What still prevents a global closure

For the projected spatial observation, L=r_physical I and S_* is the retained future spatial covariance. The bridge conditional laws, current clocks, and risks in B12 all belong to the SAME existing law. They cannot be assigned fresh priors when physical time or lag varies.

The stable q integral of min(1,q ell_*) has order ell_*^alpha, alpha=sigma/2. At the natural future-position clock scale its expectation has order 1/r_physical. Thus a direct bound using only R_*(r) leaves the critical integral

    int_0^R [R_*(r)log(eM/R_*(r))]/r dr.              (B16)

This can be strictly better than the earlier inverse-age mass charge, but no adequate rate or signed chronology payment for B16 is proved here. Mere convergence R_*(r)->0 does not imply its finiteness. The auxiliary Gaussian risk dissipation also does not automatically identify a physical clock current.

For ICE's general predictable weights B_j<=A_j/h, one may introduce a history-dependent Bernoulli bit with probability h B_j/A_j. Its intrinsic coin uncertainty can remain positive even after complete history observation. Such an augmentation does not turn B16 into the remaining uncertainty of a deterministic native colour. For a genuine immutable initial colour, the bit is already a function of its incoming history and B2–B15 apply directly.

Terminal Doob weights have the additional WIC current; their entropy correction must still be paid by its actual chronology theorem. The present note does not suppress it. The exact target remains unresolved.
