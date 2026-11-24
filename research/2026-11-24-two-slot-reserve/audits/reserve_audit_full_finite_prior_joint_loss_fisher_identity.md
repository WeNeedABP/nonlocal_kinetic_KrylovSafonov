# Independent audit of the full finite-prior Fisher identity

Date: 24 November 2026 UTC.
Auditor: /root/two_slot_reserve.
Identifier: AFLI38.

## Exact source and decision

Reviewed FLI38 version 1,
notes/root_full_finite_prior_joint_loss_fisher_identity.md,
exact Git blob 3362ad4e91d028ac7be7b992b7ab5979be2dfb5a.

Decision: **NO_GAP_FOUND in the exact finite-prior matrix identity and its stated consequences.**

I read the complete frozen candidate. I independently reconstructed the output-stationarity and cutoff proof before receiving these exact bytes, then checked its signs, constants, integrability and scope against the written version. The underlying complete WCM/GEM/GCB sources were also read. In particular GCB version 1, exact 26251e18163364817e3f8b8973278a0a7368cd71, has my separate audit de5150f25792ed5b1090cc74eb0768cc5917e47e.

The improvement over GCB is valid: the exact centered joint-loss matrix identity holds for arbitrary finite tagged priors at a fixed positive covariance. It does not require bounded supports, source-position moments or differentiation in a covariance neighborhood.

## 1. Local differentiation is justified

For each nonempty tag, its actual optimized colored mass is positive. Thus P and A_i are positive smooth functions, with positive minima on every compact output set. Every derivative of a Gaussian is a polynomial times a Gaussian and is bounded as a function of its source position uniformly on such an output compact.

The source weights s_i^m and (1-s_i)^2 are bounded. Consequently all local source differentiations in H, the stationarity equations and their derivatives are legitimate against an arbitrary finite prior. No global bound on the inverse colored ratio is needed.

The actual joint loss is nonnegative for each source/output pair by Young's inequality and the scalar quadratic minimum. Hence H>=0 and integral H=Z. These are the two facts that control the cutoff boundary term.

## 2. Output stationarity produces the correct Fisher correction

For the frozen source decision,

    ell_(i,f_j)
      =c[2(1-p)f_j
         +p(2-m)1_(i=j)s_i^m f_j^(1-m)].

The relation p(2-m)=-2(1-p), together with A_j=P f_j^m, makes its Gaussian source average exactly zero. The averaged output Hessian is diagonal with coefficient

    c[2(1-p)P+p(2-m)(1-m)A_j f_j^(-m)]
      =2cm(1-p)P.

Differentiating H once therefore leaves only the Gaussian derivative. Differentiating the stationarity identity once cancels the mixed derivative in the second derivative of H with a negative quadratic form in the output gradient. The exact resulting correction is

    2cm(1-p)P (partial_e f_j)^2
      =c p(1-p)P R_j^p (partial_e log R_j)^2.

This verifies F4 including its minus sign and every factor. The source optimizer is not differentiated; its only role is to supply the actual positive loss and its finite Gaussian-noise moment. The output decision is the actual one for this same optimum.

## 3. The cutoff passage retains every output tail

Take a smooth radial cutoff equal to one on B_R and zero outside B_(2R), with nonincreasing radial profile. Its values increase to one as R grows. Compactly supported distributional integration by parts gives F5 with the displayed minus sign.

The boundary term satisfies

    |integral H partial_ee chi_R|
      <=C |e|^2 Z/R^2 ->0,

using only H>=0 and its total mass. There is no unaccounted source-space boundary term.

For the other term,

    |partial_ee K| ell_i
      <=||Gamma^(-1/2)e||^2 K ell_i (|xi|^2+1).

GEM's finite W2 and Z give absolute joint integrability. Dominated convergence is therefore valid for the signed Gaussian term. Monotone convergence applies to the nonnegative cutoff Fisher integral and proves its full finiteness at the same time.

The limiting directional identity is exactly

    integral F_e
      =e^T Gamma^(-1/2)(M_ell-ZI)Gamma^(-1/2)e.

Polarization yields F1. The right-hand side is positive semidefinite because it equals the full Fisher matrix, not merely because the original loss was nonnegative.

## 4. Consequences and scope

The physical-map contraction in F6 is correct: a positive semidefinite matrix contracted against Gamma^(-1/2)LL^T Gamma^(-1/2) is bounded by kappa^2 times its trace W2-nZ. GEM's entropy moment bound then supplies the stated gap-relative Fisher bound with no additive pM.

At zero gap, the nonnegative loss measure vanishes and W2=0; the identity correctly gives zero Fisher. Empty tags may simply be omitted throughout.

The candidate appropriately keeps two distinct issues separate. Its fixed-covariance identity holds for every finite prior. A covariance-path chain rule on a genuine history still requires its own regularity or inherited actual-law theorem. FLI asserts no new such theorem.

Likewise, the physical stable current contains adapted canonical receiver sources and the original source constraints. The Gaussian identity does not estimate that finite-mark adaptation, any stopped death measure, or the native fine endpoint. No regularity-target resolution follows from this audit.

No correction is requested.
