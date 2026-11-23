# Independent audit of thin covariance and the retained bad-headroom copy

Date: 22 November 2026. Reviewer: `/root/original_communication`.
Identifier: **TCF35 audit**.

Reviewed the complete TCF35 source `challenge_thin_covariance_stopped_floor_and_headroom_copy.md`, exact **3687f8d7abfa67d32788bf5e15630c91391ec989**, together with complete SNC35 **fb5d5674a96b778e0dcd54c32e63c3d73dc2d692** and EFS35 **f2666506fbfa5da5452349a1b9bd1f551245c013**. NCF/JEM and the reviewer's FHR35 were already fully reconstructed. The reviewer contributed the stage-before-power rooted entrance observation; the Gaussian base-slot reduction and the conditional thin-width interface were derived by the source author.

Verdict: **NO_GAP_FOUND in the stated conditional scope**. The literal bad-headroom square estimate T17 remains unproved.

## Root entrance and stopped floor

For equal atom masses, P>=(K_0K_1)^(1/2) gives exactly the factor 2^(-2p) and the square-root Gaussian affinity in T1. Taking the power 1/(kp) yields T2, including its 2 log(2)/k term. Fixed p and a=k^(-s), s<1, make the coarse-root exponential tend to one even when the classical stage was fixed first. No unrooted lower bound is inferred.

Enlarging the covariance widths to amplitude one is legitimate in the geometric NCF upper estimate, since that proof uses only upper physical width bounds. The retained explicit beta dependence therefore gives the same first-floor logarithmic age bound. Integration stops at the literal E=exp(-L_0k) value. The source is divided by kp after taking the root, and remains 2C/H; fixed-stage approximation errors included in C do not acquire a new k factor.

## Gaussian base-slot reduction

Gaussian log-semiconvexity gives D_L^2 log P>=-L^T Gamma^(-1)L. The integration-by-parts sign in T9 is correct. JEM's same-prior three-slot noise estimate supplies finite integrated first and second score moments; the Gaussian posterior covariance identity also controls the positive Hessian part under the same tilted measure. Compact cutoffs therefore have vanishing boundary terms. No upper pointwise Hessian bound is needed.

Writing a=1-2p, the identity a int R|g_*|^2+p int R g_* dot(g_0+g_1)<=d kappa^2 E and Young's inequality bound the base-score square by a structural kappa^2 E plus the colored-score squares. The entropy Fisher is bounded by these score squares. Conditional Jensen changes each colored score into the actual source/output noise square, and disintegration retains exactly the factor p in u_i^k phi_i mu. This reconstructs T10 on the original common prior.

## Headroom and amplitude exponents

Because delta<1/2, h_i<=k^delta lies within FHR's h_i<=eta_0 sqrt(k) range for large k. Its retained positive coefficient is bounded below by c k^(-delta sigma); it is not replaced by a constant. Its good-source loss is smaller than the EFS loss, while the remaining GNP adverse terms can be restricted to bad sources and bounded by the full nonnegative EFS integrals. This proves T12 with all marks retained.

JEM's absolute exponential noise moment, divided only on the stated entropy floor, gives T14 after choosing A so that its exponential decay beats L_0 k plus k. No conditional Gaussian-tail assumption is used. The good-source square-to-fractional interpolation has coefficient

    a tau^(2/sigma-1) (kappa sqrt(k))^(2-sigma)
       <=C a^(sigma/2) k^(1-sigma/2).

The time powers cancel exactly. With a=k^(-s), absorption requires s>2/sigma-1+2delta, and this has a solution s<1 exactly in the displayed sigma>1 and delta<1-1/sigma range. The physical adverse exponent is 1-(1-s)sigma/2<1. The base score and exponential tail cost only C E/tau.

The remaining S_bad is retained literally over the original bad source set. T17 would make its copy contribution sublinear with the required logarithmic margin and hence close the stopped-floor argument. Neither the entropy floor nor the native unweighted height budget proves T17; the source expressly keeps that distinction. The good physical-height threshold shrinks as k grows at fixed H, so stage-first ordering does not itself resolve this gate.

No repair requested. The note provides a correct conditional interface, not a new unconditional Holder range.
