# Independent audit of the joint-loss covariance and relative Fisher bound

Date: 24 November 2026 UTC.
Auditor: /root/two_slot_reserve.
Identifier: AGCB38.

## 1. Exact reviewed source and decision

Candidate:

- GCB38 version 1,
  notes/transfer_joint_loss_covariance_and_gap_relative_fisher.md,
  exact Git blob 26251e18163364817e3f8b8973278a0a7368cd71.

Decision: **NO_GAP_FOUND in all declared identities and inequalities.**

The exact covariance matrix identity is proved on compact tagged supports and positive parameter bands. The uniform Fisher inequality extends to arbitrary finite tagged priors by compact truncation. The candidate correctly distinguishes these scopes and does not infer unqualified covariance differentiation for a heavy-tailed prior.

The main result is a genuine strengthening of GEM38: the actual one-hot output Fisher is bounded by

    C_n kappa^2 Z log[e(k+2)M/Z]

with no additive pM term. This is not yet a lower bound for the full stable receiving current or a closure of the stopped/native proof.

I read the complete GCB candidate and the complete WCM source, exact 907571e07a7901c9c772233e6f7481659d82c686. GEM38, exact 89dda5e0947580561628fca950defa862ca0d020, and PKD38, exact 9f06ff6f2bf7212fd538c4f03fc50f2335a59066, were independently derived in this work and their complete formulas were reread for this audit. Their separate audits remain part of the source chain.

## 2. Positivity and the joint formulation

At a source of immutable tag i, the integrand

    ell_i=c[(1-p)sum_j f_j^2
             +p s_i^m f_i^(2-m)+k(1-s_i)^2]-1

is nonnegative for every trial s,f. Indeed Young's inequality bounds the two matching terms below by s_i^2, and

    min_s c[s^2+k(1-s)^2]=1.

The unused output terms are nonnegative. Integrating this expression against the original tagged Gaussian channel and minimizing jointly is exactly Q_car-M. The observation ignores the tag, while the target remains one-hot on the tag. No physical source population or objective has been changed.

At the actual joint optimum the source decision is s_i=t0 b_i, the output decision is f_i=R_(o,i)^(p/2), and the nonnegative loss has total mass Z. Thus GEM's entropy comparison applies to the same loss-weighted Gaussian noise measure used by GCB. The quantities M_ell and W2 in C3 have the stated meaning; their finiteness is not inferred from small functional value alone.

## 3. Covariance derivative and exact coefficient

For an arbitrary symmetric covariance variation B, direct differentiation of the Gaussian density gives

    D_Gamma K[B]
      =K/2 {xi^T Gamma^(-1/2) B Gamma^(-1/2) xi
                                      -tr(Gamma^(-1)B)}.

The baseline M and the source fidelity contribution have no explicit covariance derivative. The first variations of the actual source and output optimizers vanish. Consequently the centered moment in C5 is exactly M_ell-ZI, including the subtraction of ZI.

The compact positive-band justification is adequate. The source and output optima have positive colored masses; their ratios of compactly supported Gaussian convolutions are bounded above and below by constants times exp(+/-C|y|). On a smaller parameter neighborhood these constants are uniform. Frozen and nearby optimal joint losses and Gaussian derivative factors therefore have an integrable Gaussian times linear-exponential-polynomial envelope. This supports both sides of the variational envelope comparison, not only the upper derivative obtained from an old trial.

I independently checked the Fisher coefficient by a direct integration-by-parts calculation. Write L_i(y) for the bracketed joint loss at frozen s_i. After two y derivatives, summing over the source measure, the coefficient of the Hessian of each f_j is

    2c(1-p)[P f_j-A_j f_j^(1-m)] = 0,

because the actual output stationarity equation is f_j^m=A_j/P. The coefficient of grad f_j tensor grad f_j is

    cP[2(1-p)+p(2-m)(1-m)]
      =2cm(1-p)P.

Since grad f_j=(p/2)f_j grad log R_(o,j) and m=2/p, this becomes exactly

    c p(1-p) P R_(o,j)^p
                    grad log R_(o,j) tensor grad log R_(o,j).

Thus comparison of the joint Gaussian derivative with the ordinary optimized-power derivative gives precisely

    M_ell-ZI=I_Gamma,

with the c, p and (1-p) factors in C6. There is no extra factor of two and no second source-minimization copy.

Positive semidefiniteness follows from this optimized Fisher identity. It would not follow just from positivity of an arbitrary loss. In particular W2>=nZ is a valid additional conclusion at the actual optimum.

## 4. Fisher and copy estimates, including signs

For a physical map L, contraction of the positive semidefinite matrix I_Gamma yields

    V_car(L)
      <= ||Gamma^(-1/2)L||_op^2 tr(I_Gamma)
      = kappa^2(W2-nZ).

GEM's bound on W2 and its exact entropy-to-gap estimate give C8. A safe constant 90+2n is indeed sufficient: the logarithms in C4 are bounded by the final logarithm, and that logarithm is at least one. No independent mass term appears.

For general symmetric B, contracting a positive semidefinite matrix gives the two eigenvalue bounds in C9, even if B is indefinite. C10 follows by taking its operator norm. For decreasing covariance, the definition

    D_t=Gamma^(-1/2)(-Gamma')Gamma^(-1/2)>=0

therefore gives the literal positive copy as tr(D_t I_Gamma)/2. The candidate retains the actual covariance contraction rate. In particular a bound involving 1/(T-t) and log(M/Z) is not declared a small constant relative-current estimate.

The zero-gap convention is consistent. On compact supports, nonnegative ell has integral zero only when its loss measure vanishes, and C7 then gives zero Fisher. The displayed bound extends continuously at zero.

## 5. Truncation to an arbitrary finite tagged prior

The inequality extension is valid without assuming physical source moments.

For the tagged restrictions nu_i^R, nonnegativity of ell for every trial pair gives Z_R<=Z. Conversely, take the compact problem's actual output optimizer and use its canonical source at every inserted phase. WCM's insertion estimate applies globally:

    0<=h_i=Phi_i-1<=6k-1.

This is not an average over the old compact source alone. The canonical equation makes pC_i+k(1-s_i)^2<=k at every inserted phase, and the observed powers are bounded. Its integral over the deleted tagged mass supplies a valid full-problem trial. Therefore

    0<=Z-Z_R<=(6k-1)(M-M_R).

No derivative along a changing-mass path is needed.

The compact source optima are tight as relaxed graphs because s_i<=t0 and their phase marginals are bounded above by the original finite measures. The usual conditional Jensen reduction and strict source convexity identify every limiting optimal graph with the unique actual source optimum. The objective passes to this limit: the colored Gaussian output is bounded by a constant times the base output, and the latter is uniformly tight. Positive nonempty tags have positive limiting optimized colored masses at fixed p,k.

It follows that base and colored Gaussian convolutions and their first derivatives converge locally uniformly. On compact output sets the nonempty ratios and score integrands therefore converge to their actual full-prior values. Fatou passes the compact Fisher upper bound to the original finite prior; the right side converges by the proved value continuity. Exhausting the output space gives C14.

This proves the inequality. It does not require equality of the noise moments under truncation, nor does it license differentiation of an arbitrary heavy-tailed covariance neighborhood. The candidate states precisely that distinction.

## 6. Variable power and covariance bookkeeping

The isotropic variation B=Gamma in C5 gives

    D_Gamma Z[Gamma]=(W2-nZ)/2.

When Gamma=p Sigma, its derivative splits into p Sigma' and p' Sigma. The second contribution is consequently

    p' (W2-nZ)/(2p).

It is unfavorable when p'<0. Combining this with PKD's fixed-covariance power derivative and the exact k derivative gives every term in C17 with the stated signs and normalizations.

For the p Sigma' term, Gamma^(-1/2)(p Sigma')Gamma^(-1/2) equals Sigma^(-1/2)Sigma'Sigma^(-1/2), so the matrix contraction in C17 is also correct. The source conditional entropy and centered noise moment are not identified with one another; no unsupported sign of their difference is used.

## 7. Research scope after audit

The candidate establishes an actual output Fisher/copy bound relative to the one-hot Moreau gap, including all Gaussian output tails. This removes a concrete additive-mass obstruction from the earlier CDF/GEM estimate.

The canonical source at a physical receiver still adapts to the receiver. Neither the centered covariance identity nor the old-source Gaussian loss moment alone proves a full stable current lower bound under the selected rough row. The original native material/current terms, true stopped death measure, fine-age arithmetic and any parameter schedule remain separate. The authoritative kinetic problem is unresolved.

No correction to GCB38 version 1 is requested.
