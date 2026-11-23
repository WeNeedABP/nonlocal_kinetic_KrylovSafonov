# Audit of the nonbinary sum-Fisher/native-KL diagnostic

Date: 22 November 2026. Reviewer: `/root/proof_challenge`.
Exact source: `../notes/contact_nonbinary_sum_fisher_native_kl_countertest.md`,
Git blob **e41102aea0e5afa3ab342e180449f5b55e4b3ff4** (NFK35).
Verdict: **NO_GAP_FOUND in the stated same-prior single-term scope**.

The two-atom Gaussian density is exactly
`phi(D/2) exp(-y^2/2) cosh(Dy/2)`. Its base posterior is the
logistic theta(Dy), and the weighted posterior has right-atom
probability B theta/r. The displayed relative entropy N5 is
therefore exact, including the negative conditional log-weight
contribution that distinguishes a positive nonbinary field from
an indicator.

Differentiating r gives the D factor in the score. Substituting
t=Dy yields V_D with prefactor D phi(D/2) and J_D with prefactor
phi(D/2)/D. At either endpoint theta=0,1 the conditional KL
vanishes linearly in the minority probability, hence exponentially
in |t|. The score integrand decays as exp(-3|t|/2); the KL
integrand as exp(-|t|/2). Both limiting integrals are finite and
strictly positive. Dominated convergence therefore proves the
ratio proportional to D^2, with no asymptotic sign ambiguity.

Rescaling the source atoms by 1/D changes the Fisher by D^2
and the covariance by D^(-2), leaving Gamma V/J unchanged.
Thus the fixed-box variant is literal. The prescribed positive
atom weights can be realized by smooth u with w=u^k, but no
source or native-law property of that extension is needed or
claimed. The actual level derivative has the positive bulk limit
N8; at least the A term is strictly positive. It must remain in
any proposed corrected estimate.

The source properly limits its conclusion to failure of the
unqualified comparison Gamma V<=C_p J. It neither excludes a
gray/height correction nor constructs a native PDE counterexample.
